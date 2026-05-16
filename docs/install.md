# 安装指南

## 系统要求

- **操作系统**：macOS / Windows / Linux
- **Python**：3.8 或更高版本
- **磁盘空间**：约 500MB（用于 Chromium 浏览器）
- **网络**：能访问外网（下载 Chromium）

## 安装方式

### 方式一：从 PyPI 安装（推荐，最简单）

```bash
pip3 install site-scraper-headed
```

安装完成后，命令 `site-scraper-headed` 就可用。

### 方式二：从源码安装

```bash
# 克隆仓库
git clone https://github.com/Caroline-S2468/site-scraper-headed.git

# 进入目录
cd site-scraper-headed

# 安装
pip3 install -e .
```

## 首次运行：环境检查

安装后，建议先运行环境检查：

```bash
site-scraper-headed --setup
```

系统会自动检测并安装缺失的依赖（主要是 Chromium 浏览器）。

### 环境检查输出示例

```
✓ Python: 3.11.0
✓ pip: 23.0
✓ Playwright: 1.40.0
✓ Chromium: /Users/xxx/Library/Caches/ms-playwright/...
环境检查通过，全部就绪！
```

如果显示缺少组件，系统会尝试自动安装。如果自动安装失败，会显示手动安装指南。

## 各系统详细说明

### macOS

macOS 通常自带 Python3，只需安装 Playwright 和 Chromium：

```bash
pip3 install site-scraper-headed
site-scraper-headed --setup
```

### Windows

1. 先确认 Python3 已安装：
   ```cmd
   python --version
   ```
   如果未安装，从 [python.org](https://python.org) 下载安装程序，**安装时勾选 "Add Python to PATH"**。

2. 安装本工具：
   ```cmd
   pip install site-scraper-headed
   site-scraper-headed --setup
   ```

### Linux (Ubuntu/Debian)

```bash
# 安装 Python3 和 pip（如果还没有）
sudo apt-get update
sudo apt-get install python3 python3-pip

# 安装本工具
pip3 install site-scraper-headed
site-scraper-headed --setup
```

## 常见问题

**Q: 安装 Chromium 很慢或失败？**

A: Chromium 约 500MB，下载需要时间。如果失败，可以尝试：
- 切换网络环境（如使用手机热点）
- 手动安装：`python3 -m playwright install chromium`
- 使用国内镜像（见高级配置）

**Q: 提示权限不足？**

A: 尝试加 `sudo`（macOS/Linux）或以管理员身份运行（Windows）：
```bash
sudo pip3 install site-scraper-headed
```

**Q: 命令找不到？**

A: 确认 Python 的 Scripts 目录在 PATH 中。或者使用完整路径：
```bash
python3 -m site_scraper_headed.cli --help
```
