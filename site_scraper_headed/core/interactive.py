#!/usr/bin/env python3
"""
交互式模式：引导非技术用户完成抓取
"""

from pathlib import Path
from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm

from .scraper import SiteScraper
from ..utils.logger import get_logger

logger = get_logger(__name__)
console = Console()


class InteractiveMode:
    """交互式引导模式"""
    
    def __init__(self, scraper: SiteScraper):
        self.scraper = scraper
    
    def run(self):
        """运行交互式向导"""
        
        console.print(Panel.fit(
            "[bold blue]网站数据抓取助手[/bold blue]\n"
            "[dim]用有头浏览器绕过反爬，自动提取内容[/dim]",
            title="site-scraper-headed",
            border_style="blue"
        ))
        
        # 步骤1：输入URL
        console.print("\n[bold]步骤 1/4：输入要抓取的网址[/bold]")
        console.print("[dim]提示：从浏览器地址栏复制完整URL，粘贴到这里[/dim]")
        
        url = Prompt.ask("网址")
        
        if not url.startswith(("http://", "https://")):
            console.print("[yellow]自动添加 https:// 前缀[/yellow]")
            url = "https://" + url
        
        # 步骤2：选择输出格式
        console.print("\n[bold]步骤 2/4：选择输出格式[/bold]")
        console.print("[dim]• markdown：推荐，易读易编辑[/dim]")
        console.print("[dim]• html：保留原始样式[/dim]")
        console.print("[dim]• screenshot：保存为图片[/dim]")
        
        format_choice = Prompt.ask(
            "格式",
            choices=["markdown", "html", "screenshot"],
            default="markdown"
        )
        self.scraper.output_format = format_choice
        
        # 步骤3：确认输出位置
        console.print(f"\n[bold]步骤 3/4：确认保存位置[/bold]")
        console.print(f"[dim]默认保存到：{self.scraper.output_dir}[/dim]")
        
        if Confirm.ask("使用默认位置？", default=True):
            output_dir = self.scraper.output_dir
        else:
            custom_path = Prompt.ask("请输入保存路径")
            output_dir = Path(custom_path)
            output_dir.mkdir(parents=True, exist_ok=True)
            self.scraper.output_dir = output_dir
        
        # 步骤4：开始抓取
        console.print(f"\n[bold]步骤 4/4：开始抓取[/bold]")
        console.print(f"[dim]目标：{url}[/dim]")
        console.print(f"[dim]格式：{format_choice}[/dim]")
        console.print(f"[dim]保存到：{output_dir}[/dim]")
        
        if Confirm.ask("确认开始？", default=True):
            console.print("\n[bold green]开始抓取...[/bold green]")
            console.print("[dim]你会看到一个浏览器窗口自动打开和操作[/dim]")
            console.print("[dim]请不要关闭它，完成后会自动关闭[/dim]\n")
            
            try:
                result = self.scraper.scrape_single(url)
                
                if result["success"]:
                    console.print(Panel.fit(
                        f"[bold green]抓取成功！[/bold green]\n\n"
                        f"标题：{result['title']}\n"
                        f"保存位置：{result['output_path']}\n"
                        f"内容长度：{result.get('text_length', 'N/A')} 字符",
                        border_style="green"
                    ))
                else:
                    console.print(Panel.fit(
                        f"[bold red]抓取失败[/bold red]\n\n"
                        f"错误：{result.get('error', '未知错误')}\n\n"
                        f"[dim]建议：\n"
                        f"1. 检查网址是否正确\n"
                        f"2. 确认网站可以正常访问\n"
                        f"3. 尝试增加等待时间（--wait 参数）[/dim]",
                        border_style="red"
                    ))
                    
            except Exception as e:
                console.print(f"[bold red]发生错误：{str(e)}[/bold red]")
                logger.exception("交互式模式执行失败")
        
        # 清理
        self.scraper.close()
        
        console.print("\n[dim]按回车键退出...[/dim]")
        input()


if __name__ == "__main__":
    # 测试
    scraper = SiteScraper(output_dir=Path("./test_output"))
    interactive = InteractiveMode(scraper)
    interactive.run()
