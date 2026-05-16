#!/usr/bin/env python3
"""
site-scraper-headed: 有头浏览器网站抓取工具
专为非技术用户设计，技术操作极简。
"""

import argparse
import sys
import os
from pathlib import Path

# 添加包路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from site_scraper_headed.core.scraper import SiteScraper
from site_scraper_headed.core.interactive import InteractiveMode
from site_scraper_headed.utils.setup import SetupHelper
from site_scraper_headed.utils.logger import get_logger

logger = get_logger(__name__)


def main():
    parser = argparse.ArgumentParser(
        description="用有头浏览器抓取网站内容",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s --url "https://flk.npc.gov.cn/detail/xxx"
  %(prog)s --interactive
  %(prog)s --batch urls.txt --output ./downloads
        """
    )
    
    parser.add_argument(
        "--url", "-u",
        help="要抓取的单个页面URL"
    )
    
    parser.add_argument(
        "--batch", "-b",
        help="包含多个URL的文本文件路径"
    )
    
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="交互式模式（推荐新手）"
    )
    
    parser.add_argument(
        "--output", "-o",
        default="./scraped",
        help="输出目录（默认: ./scraped）"
    )
    
    parser.add_argument(
        "--format", "-f",
        choices=["markdown", "html", "pdf", "screenshot"],
        default="markdown",
        help="输出格式（默认: markdown）"
    )
    
    parser.add_argument(
        "--wait",
        type=int,
        default=3,
        help="页面加载后等待秒数（默认: 3）"
    )
    
    parser.add_argument(
        "--setup",
        action="store_true",
        help="仅运行环境安装检查"
    )
    
    args = parser.parse_args()
    
    # 检查环境
    setup_helper = SetupHelper()
    if not setup_helper.check_environment():
        logger.info("环境不完整，开始自动安装...")
        if not setup_helper.install_dependencies():
            logger.error("环境安装失败，请手动安装后重试")
            sys.exit(1)
    
    if args.setup:
        logger.info("环境检查完成")
        return
    
    # 创建输出目录
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 初始化抓取器
    scraper = SiteScraper(
        output_dir=output_dir,
        output_format=args.format,
        wait_time=args.wait
    )
    
    # 执行模式
    if args.interactive:
        # 交互式模式
        interactive = InteractiveMode(scraper)
        interactive.run()
    
    elif args.batch:
        # 批量模式
        if not os.path.exists(args.batch):
            logger.error(f"批量文件不存在: {args.batch}")
            sys.exit(1)
        
        with open(args.batch, "r", encoding="utf-8") as f:
            urls = [line.strip() for line in f if line.strip()]
        
        logger.info(f"批量抓取 {len(urls)} 个页面...")
        results = scraper.scrape_batch(urls)
        
        success = sum(1 for r in results if r["success"])
        logger.info(f"完成: {success}/{len(urls)} 成功")
    
    elif args.url:
        # 单URL模式
        logger.info(f"抓取: {args.url}")
        result = scraper.scrape_single(args.url)
        
        if result["success"]:
            logger.info(f"成功保存: {result['output_path']}")
        else:
            logger.error(f"抓取失败: {result.get('error', '未知错误')}")
            sys.exit(1)
    
    else:
        parser.print_help()
        sys.exit(0)


if __name__ == "__main__":
    main()
