# site-scraper-headed

> 用有头浏览器（Playwright）抓取反爬网站的通用工具。专为**非技术用户**设计，技术操作极简。

## 核心特点

- **任意网站**：自动适配，无需配置选择器
- **有头模式**：真实浏览器窗口，绕过大多数反爬检测
- **一键安装**：自动检测环境，引导完成依赖安装
- **智能识别**：自动定位页面主要内容区域
- **多种输出**：Markdown / HTML / PDF / 截图

## 快速开始

### 安装

```bash
# 方式1：从 PyPI 安装（推荐）
pip3 install site-scraper-headed

# 方式2：从源码安装
git clone https://github.com/Caroline-S2468/site-scraper-headed.git
cd site-scraper-headed
pip3 install -e .
```

### 使用

```bash
# 抓取单个页面
site-scraper-headed --url "https://example.com/page"

# 交互式模式（推荐新手）
site-scraper-headed --interactive

# 批量抓取（从文件读取URL列表）
site-scraper-headed --batch urls.txt
```

## 详细文档

- [安装指南](docs/install.md)
- [使用教程](docs/usage.md)
- [高级配置](docs/advanced.md)
- [常见问题](docs/faq.md)

## 技术原理

```
用户输入 URL
    ↓
Playwright 启动有头 Chromium
    ↓
自动访问页面，等待 JS 渲染完成
    ↓
智能算法识别主要内容区域
    ↓
提取文本/表格/链接
    ↓
保存为 Markdown / HTML / PDF
```

## 适用场景

- 国家法律法规数据库（flk.npc.gov.cn）
- 需要登录才能查看内容的网站
- JavaScript 动态渲染的单页应用（SPA）
- 有反爬机制、无头浏览器被拦截的网站

## 系统要求

- macOS / Windows / Linux
- Python 3.8+
- 约 500MB 磁盘空间（用于 Chromium）

## License

MIT
