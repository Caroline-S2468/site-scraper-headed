# 常见问题

## 安装问题

### Q: pip install 失败，提示权限不足？

**A:** 尝试以下方法：

```bash
# 方法1：加 --user 参数（不需要 sudo）
pip3 install --user site-scraper-headed

# 方法2：使用 sudo（macOS/Linux）
sudo pip3 install site-scraper-headed

# 方法3：使用虚拟环境
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 或 venv\Scripts\activate  # Windows
pip3 install site-scraper-headed
```

### Q: 安装 Chromium 时卡住或失败？

**A:** Chromium 约 500MB，下载需要时间。如果失败：

```bash
# 方法1：手动安装，查看详细输出
python3 -m playwright install chromium --with-deps

# 方法2：使用国内镜像（中国用户）
export PLAYWRIGHT_DOWNLOAD_HOST=https://npmmirror.com/mirrors/playwright
python3 -m playwright install chromium

# 方法3：跳过浏览器安装，使用系统 Chrome
# 设置环境变量：PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1
```

### Q: 提示 "command not found: site-scraper-headed"？

**A:** Python 的 Scripts 目录不在 PATH 中。解决方法：

```bash
# 方法1：使用模块方式运行
python3 -m site_scraper_headed.cli --help

# 方法2：找到安装位置，使用完整路径
which site-scraper-headed
# 或
python3 -c "import site_scraper_headed; print(site_scraper_headed.__file__)"
```

## 使用问题

### Q: 浏览器窗口弹出来就闪退？

**A:** 可能是 Chromium 安装不完整。尝试重新安装：

```bash
python3 -m playwright install chromium --force
```

### Q: 页面显示空白或内容不全？

**A:** 增加等待时间，让 JavaScript 充分渲染：

```bash
site-scraper-headed --url "https://example.com" --wait 10
```

### Q: 抓取结果被反爬拦截，显示验证码？

**A:** 有头模式已经能绕过大多数反爬。如果仍被拦截：

1. 降低抓取频率（批量时增加延迟）
2. 手动在弹出的浏览器中完成验证码
3. 考虑使用付费代理服务

### Q: 如何抓取需要登录的网站？

**A:** 使用交互式模式，在浏览器弹出后手动登录：

```bash
site-scraper-headed --interactive
# 浏览器弹出后，手动登录
# 然后粘贴目标 URL，继续抓取
```

### Q: 输出格式不满意，想要纯文本？

**A:** Markdown 已经是纯文本格式。如果需要更简单的文本：

```bash
# 抓取为 Markdown
site-scraper-headed --url "https://example.com" --format markdown

# 然后用 pandoc 转换（如果需要）
pandoc output.md -t plain -o output.txt
```

## 性能问题

### Q: 批量抓取很慢？

**A:** 这是正常的，因为：
- 每个页面都要等浏览器加载
- 有头模式比无头模式慢
- 加入了随机延迟避免被封

提速方法：
- 使用无头模式（但可能被反爬）
- 并行运行多个实例
- 只抓取必要页面

### Q: 磁盘空间不足？

**A:** Chromium 需要约 500MB。如果空间不足：

```bash
# 查看 Chromium 位置
cd ~/.cache/ms-playwright
ls -lh

# 清理旧版本
rm -rf chromium-*
# 然后重新安装最新版
python3 -m playwright install chromium
```

## 其他问题

### Q: 可以抓取任何网站吗？

**A:** 技术上可以，但请注意：
- 遵守网站的 robots.txt 和 Terms of Service
- 不要高频抓取，避免给对方服务器造成压力
- 尊重版权，不要抓取付费内容

### Q: 支持移动端网站吗？

**A:** 支持。可以修改 viewport 模拟手机：

```python
from site_scraper_headed.core.scraper import SiteScraper

scraper = SiteScraper(output_dir="./output")
# 在 scraper.py 中修改 viewport 为手机尺寸
```

### Q: 如何导出为 PDF？

**A:** 当前版本支持 HTML 输出，可以用浏览器转换为 PDF：

```bash
# 抓取为 HTML
site-scraper-headed --url "https://example.com" --format html

# 用 Chrome 转换为 PDF（macOS）
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --headless --print-to-pdf=output.pdf input.html
```

未来版本将直接支持 PDF 输出。

## 获取帮助

如果以上无法解决你的问题：

1. 开启调试模式，查看详细日志：
   ```bash
   site-scraper-headed --url "https://example.com" --verbose
   ```

2. 提交 Issue 到 GitHub：
   https://github.com/Caroline-S2468/site-scraper-headed/issues

3. 附上以下信息：
   - 操作系统版本
   - Python 版本 (`python3 --version`)
   - 完整错误信息
   - 运行的命令
