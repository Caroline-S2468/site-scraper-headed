#!/usr/bin/env python3
"""
核心抓取器：使用 Playwright 有头浏览器抓取网页内容
"""

import time
import hashlib
from pathlib import Path
from typing import Dict, List, Optional
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright, Page, Browser
from bs4 import BeautifulSoup
from markdownify import markdownify as md

from ..utils.logger import get_logger

logger = get_logger(__name__)


class SiteScraper:
    """网站抓取器"""
    
    def __init__(self, output_dir: Path, output_format: str = "markdown", wait_time: int = 3):
        self.output_dir = Path(output_dir)
        self.output_format = output_format
        self.wait_time = wait_time
        self.browser: Optional[Browser] = None
        
    def _init_browser(self):
        """初始化有头浏览器"""
        if self.browser:
            return
            
        playwright = sync_playwright().start()
        
        # 有头模式配置
        self.browser = playwright.chromium.launch(
            headless=False,  # 有头模式！能看到浏览器窗口
            slow_mo=500,     # 每个操作慢500ms，更像真人
            args=[
                '--disable-blink-features=AutomationControlled',  # 禁用自动化检测
                '--no-sandbox',
                '--disable-dev-shm-usage',
            ]
        )
        
        logger.info("浏览器已启动（有头模式）")
    
    def _smart_content_extract(self, page: Page) -> Dict:
        """智能提取页面主要内容"""
        
        # 获取页面HTML
        html = page.content()
        soup = BeautifulSoup(html, 'lxml')
        
        # 移除干扰元素
        for tag in soup.find_all(['script', 'style', 'nav', 'footer', 'header', 'aside', 'advertisement']):
            tag.decompose()
        
        # 尝试多种策略定位主要内容
        content = None
        title = page.title()
        
        # 策略1：找 article 标签
        article = soup.find('article')
        if article:
            content = article
            logger.debug("使用 <article> 标签提取内容")
        
        # 策略2：找 main 标签
        if not content:
            main = soup.find('main')
            if main:
                content = main
                logger.debug("使用 <main> 标签提取内容")
        
        # 策略3：找最大文本块
        if not content:
            content = self._find_largest_text_block(soup)
            logger.debug("使用最大文本块策略")
        
        # 策略4：回退到 body
        if not content:
            content = soup.find('body') or soup
            logger.debug("回退到 body 标签")
        
        return {
            "title": title,
            "html": str(content),
            "text": content.get_text(separator='\n', strip=True),
            "url": page.url
        }
    
    def _find_largest_text_block(self, soup: BeautifulSoup) -> BeautifulSoup:
        """找到包含最多文本的元素"""
        max_text_length = 0
        best_element = None
        
        # 常见的容器标签
        for tag in soup.find_all(['div', 'section', 'article', 'main']):
            text_length = len(tag.get_text(strip=True))
            if text_length > max_text_length:
                max_text_length = text_length
                best_element = tag
        
        return best_element or soup
    
    def _save_content(self, content: Dict) -> Path:
        """保存内容到文件"""
        
        # 生成文件名
        url_hash = hashlib.md5(content["url"].encode()).hexdigest()[:8]
        safe_title = "".join(c for c in content["title"] if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_title = safe_title[:50]  # 限制长度
        filename = f"{safe_title}_{url_hash}"
        
        if self.output_format == "markdown":
            output_path = self.output_dir / f"{filename}.md"
            markdown_content = md(content["html"], heading_style="ATX")
            
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(f"# {content['title']}\n\n")
                f.write(f"来源: {content['url']}\n\n")
                f.write("---\n\n")
                f.write(markdown_content)
        
        elif self.output_format == "html":
            output_path = self.output_dir / f"{filename}.html"
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(content["html"])
        
        elif self.output_format == "screenshot":
            output_path = self.output_dir / f"{filename}.png"
            # 截图在 scrape_single 中处理
        
        else:
            raise ValueError(f"不支持的格式: {self.output_format}")
        
        return output_path
    
    def scrape_single(self, url: str) -> Dict:
        """抓取单个页面"""
        
        try:
            self._init_browser()
            
            page = self.browser.new_page(
                viewport={"width": 1280, "height": 800}
            )
            
            # 设置更真实的 User-Agent
            page.set_extra_http_headers({
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            })
            
            logger.info(f"正在访问: {url}")
            page.goto(url, wait_until="networkidle", timeout=30000)
            
            # 等待页面稳定
            logger.info(f"等待 {self.wait_time} 秒让页面完全加载...")
            time.sleep(self.wait_time)
            
            # 智能提取内容
            content = self._smart_content_extract(page)
            
            # 截图模式特殊处理
            if self.output_format == "screenshot":
                url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
                output_path = self.output_dir / f"screenshot_{url_hash}.png"
                page.screenshot(path=str(output_path), full_page=True)
                page.close()
                
                return {
                    "success": True,
                    "url": url,
                    "output_path": output_path,
                    "title": content["title"]
                }
            
            # 保存内容
            output_path = self._save_content(content)
            page.close()
            
            logger.info(f"已保存: {output_path}")
            
            return {
                "success": True,
                "url": url,
                "output_path": output_path,
                "title": content["title"],
                "text_length": len(content["text"])
            }
            
        except Exception as e:
            logger.error(f"抓取失败 {url}: {str(e)}")
            return {
                "success": False,
                "url": url,
                "error": str(e)
            }
    
    def scrape_batch(self, urls: List[str]) -> List[Dict]:
        """批量抓取"""
        results = []
        
        for i, url in enumerate(urls, 1):
            logger.info(f"[{i}/{len(urls)}] 抓取: {url}")
            result = self.scrape_single(url)
            results.append(result)
            
            # 批次间随机延迟，更像真人
            if i < len(urls):
                delay = 2 + (i % 3)  # 2-4秒随机延迟
                logger.info(f"等待 {delay} 秒...")
                time.sleep(delay)
        
        return results
    
    def close(self):
        """关闭浏览器"""
        if self.browser:
            self.browser.close()
            logger.info("浏览器已关闭")


if __name__ == "__main__":
    # 简单测试
    scraper = SiteScraper(output_dir=Path("./test_output"))
    result = scraper.scrape_single("https://example.com")
    print(result)
    scraper.close()
