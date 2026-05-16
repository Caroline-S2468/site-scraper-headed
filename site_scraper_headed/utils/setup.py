#!/usr/bin/env python3
"""
环境安装助手：自动检测并安装依赖
"""

import os
import sys
import subprocess
import platform
from pathlib import Path
from typing import Dict, List, Tuple

from ..utils.logger import get_logger

logger = get_logger(__name__)


class SetupHelper:
    """环境安装助手"""
    
    def __init__(self):
        self.system = platform.system().lower()
        self.checks = {
            "python": False,
            "pip": False,
            "playwright": False,
            "chromium": False,
        }
    
    def check_environment(self) -> bool:
        """检查环境是否完整"""
        
        logger.info("检查环境...")
        
        # 检查 Python
        try:
            result = subprocess.run(
                ["python3", "--version"],
                capture_output=True,
                text=True,
                check=True
            )
            self.checks["python"] = True
            logger.info(f"✓ Python: {result.stdout.strip()}")
        except (subprocess.CalledProcessError, FileNotFoundError):
            logger.warning("✗ Python3 未安装")
        
        # 检查 pip
        try:
            subprocess.run(
                ["pip3", "--version"],
                capture_output=True,
                text=True,
                check=True
            )
            self.checks["pip"] = True
            logger.info("✓ pip: 已安装")
        except (subprocess.CalledProcessError, FileNotFoundError):
            logger.warning("✗ pip3 未安装")
        
        # 检查 Playwright
        try:
            import playwright
            self.checks["playwright"] = True
            logger.info(f"✓ Playwright: {playwright.__version__}")
        except ImportError:
            logger.warning("✗ Playwright 未安装")
        
        # 检查 Chromium
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                # 尝试获取 chromium 路径
                chromium_path = p.chromium.executable_path
                if chromium_path and Path(chromium_path).exists():
                    self.checks["chromium"] = True
                    logger.info(f"✓ Chromium: {chromium_path}")
                else:
                    logger.warning("✗ Chromium 未安装")
        except Exception as e:
            logger.warning(f"✗ Chromium 检查失败: {e}")
        
        # 返回是否全部就绪
        all_ready = all(self.checks.values())
        if all_ready:
            logger.info("环境检查通过，全部就绪！")
        else:
            missing = [k for k, v in self.checks.items() if not v]
            logger.info(f"缺少组件: {', '.join(missing)}")
        
        return all_ready
    
    def install_dependencies(self) -> bool:
        """自动安装依赖"""
        
        logger.info("开始自动安装依赖...")
        
        try:
            # 安装 playwright
            if not self.checks["playwright"]:
                logger.info("安装 Playwright...")
                subprocess.run(
                    [sys.executable, "-m", "pip", "install", "playwright"],
                    check=True
                )
                logger.info("✓ Playwright 安装完成")
            
            # 安装 chromium
            if not self.checks["chromium"]:
                logger.info("安装 Chromium（约500MB，可能需要几分钟）...")
                subprocess.run(
                    [sys.executable, "-m", "playwright", "install", "chromium"],
                    check=True
                )
                logger.info("✓ Chromium 安装完成")
            
            # 重新检查
            return self.check_environment()
            
        except subprocess.CalledProcessError as e:
            logger.error(f"安装失败: {e}")
            return False
        except Exception as e:
            logger.error(f"安装过程出错: {e}")
            return False
    
    def print_manual_instructions(self):
        """打印手动安装指南"""
        
        print("\n" + "="*60)
        print("手动安装指南")
        print("="*60)
        
        if self.system == "darwin":
            print("""
macOS 安装步骤：

1. 安装 Homebrew（如果还没有）：
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

2. 安装 Python3（如果还没有）：
   brew install python3

3. 安装 Playwright：
   pip3 install playwright

4. 安装 Chromium：
   playwright install chromium

5. 验证安装：
   python3 -c "import playwright; print(playwright.__version__)"
""")
        
        elif self.system == "windows":
            print("""
Windows 安装步骤：

1. 安装 Python3：
   访问 https://python.org 下载安装程序
   安装时勾选 "Add Python to PATH"

2. 安装 Playwright：
   pip install playwright

3. 安装 Chromium：
   playwright install chromium

4. 验证安装：
   python -c "import playwright; print(playwright.__version__)"
""")
        
        else:  # linux
            print("""
Linux 安装步骤：

1. 安装 Python3 和 pip：
   sudo apt-get update
   sudo apt-get install python3 python3-pip

2. 安装 Playwright：
   pip3 install playwright

3. 安装 Chromium：
   playwright install chromium

4. 验证安装：
   python3 -c "import playwright; print(playwright.__version__)"
""")
        
        print("="*60 + "\n")


if __name__ == "__main__":
    helper = SetupHelper()
    
    if helper.check_environment():
        print("环境已就绪！")
    else:
        print("环境不完整，尝试自动安装...")
        if helper.install_dependencies():
            print("自动安装成功！")
        else:
            print("自动安装失败，请尝试手动安装：")
            helper.print_manual_instructions()
