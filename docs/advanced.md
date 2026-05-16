# 高级配置

## 配置文件

可以创建配置文件 `~/.site-scraper-headed/config.json` 来设置默认值：

```json
{
  "default_output_dir": "~/Documents/网站抓取",
  "default_format": "markdown",
  "default_wait_time": 5,
  "browser": {
    "viewport_width": 1280,
    "viewport_height": 800,
    "slow_mo": 500
  }
}
```

## 自定义浏览器行为

### 修改 User-Agent

在脚本中自定义：

```python
from site_scraper_headed.core.scraper import SiteScraper

scraper = SiteScraper(
    output_dir="./output",
    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
)
```

### 处理弹窗和对话框

```python
# 自动接受弹窗
page.on("dialog", lambda dialog: dialog.accept())
```

### 模拟登录

```python
# 先访问登录页，填写表单
page.goto("https://example.com/login")
page.fill("#username", "your_username")
page.fill("#password", "your_password")
page.click("#submit")

# 然后再访问目标页面
page.goto("https://example.com/protected")
```

## 批量处理高级场景

### 从 Excel 读取 URL

```python
import pandas as pd
from site_scraper_headed.core.scraper import SiteScraper

# 读取 Excel
df = pd.read_excel("法规清单.xlsx")
urls = df["URL"].tolist()

# 批量抓取
scraper = SiteScraper(output_dir="./output")
results = scraper.scrape_batch(urls)
```

### 定时自动抓取

使用 cron（macOS/Linux）或任务计划程序（Windows）：

```bash
# 每天凌晨 2 点执行
0 2 * * * /usr/local/bin/site-scraper-headed --batch /path/to/urls.txt --output /path/to/output
```

## 处理特殊网站

### JavaScript 渲染的单页应用 (SPA)

```python
# 等待特定元素出现
page.wait_for_selector(".content-loaded", timeout=10000)

# 或等待网络空闲
page.wait_for_load_state("networkidle")
```

### 无限滚动页面

```python
# 滚动到页面底部，触发加载
for _ in range(5):
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    page.wait_for_timeout(2000)
```

### 处理 iframe

```python
# 切换到 iframe
frame = page.frame_locator("#content-iframe").locator("body")
content = frame.inner_html()
```

## 性能优化

### 禁用图片加载（加快速度）

```python
# 拦截图片请求
page.route("**/*.{png,jpg,jpeg,gif,svg}", lambda route: route.abort())
```

### 并行抓取

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(scraper.scrape_single, url) for url in urls]
    results = [f.result() for f in futures]
```

## 错误处理与重试

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=4, max=10)
)
def scrape_with_retry(url):
    return scraper.scrape_single(url)
```

## 日志配置

```python
import logging

# 开启调试日志
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```
