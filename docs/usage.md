# 使用教程

## 交互式模式（推荐新手）

最简单的使用方式，系统会一步步引导你：

```bash
site-scraper-headed --interactive
```

### 交互流程

```
┌─────────────────────────────────────┐
│  网站数据抓取助手                    │
│  用有头浏览器绕过反爬，自动提取内容   │
└─────────────────────────────────────┘

步骤 1/4：输入要抓取的网址
提示：从浏览器地址栏复制完整URL，粘贴到这里
网址: https://flk.npc.gov.cn/detail/xxx

步骤 2/4：选择输出格式
• markdown：推荐，易读易编辑
• html：保留原始样式
• screenshot：保存为图片
格式 [markdown]: 

步骤 3/4：确认保存位置
默认保存到：./scraped
使用默认位置？ [Y/n]: 

步骤 4/4：开始抓取
目标：https://flk.npc.gov.cn/detail/xxx
格式：markdown
保存到：./scraped
确认开始？ [Y/n]: 

[开始抓取...]
[你会看到一个浏览器窗口自动打开和操作]
[请不要关闭它，完成后会自动关闭]

┌─────────────────────────────────────┐
│  抓取成功！                          │
│  标题：中华人民共和国安全生产法      │
│  保存位置：./scraped/安全生产法_abc123.md │
│  内容长度：15234 字符                 │
└─────────────────────────────────────┘
```

## 命令行模式

### 抓取单个页面

```bash
site-scraper-headed --url "https://flk.npc.gov.cn/detail/xxx" --format markdown
```

### 批量抓取

准备一个文本文件 `urls.txt`，每行一个网址：

```
https://flk.npc.gov.cn/detail/xxx
https://flk.npc.gov.cn/detail/yyy
https://flk.npc.gov.cn/detail/zzz
```

然后运行：

```bash
site-scraper-headed --batch urls.txt --output ./downloads
```

### 保存为截图

```bash
site-scraper-headed --url "https://example.com" --format screenshot
```

### 调整等待时间

如果页面加载慢，增加等待时间：

```bash
site-scraper-headed --url "https://example.com" --wait 10
```

## 输出格式说明

| 格式 | 扩展名 | 适用场景 |
|------|--------|----------|
| markdown | .md | 推荐，易读、易编辑、兼容性好 |
| html | .html | 保留原始样式，适合存档 |
| screenshot | .png | 完整页面截图，适合视觉核对 |

## 实际示例

### 示例1：抓取国家法律法规数据库

```bash
site-scraper-headed --interactive
# 然后输入网址：https://flk.npc.gov.cn/detail2.html?ZmY4MDgxODEyNjc1ZTZkNDAxMjY3NmJkMzA3NDA4NmE%3D
```

### 示例2：批量抓取多个法规

```bash
# 创建 URL 列表文件
cat > laws.txt << EOF
https://flk.npc.gov.cn/detail/xxx
https://flk.npc.gov.cn/detail/yyy
https://flk.npc.gov.cn/detail/zzz
EOF

# 批量抓取
site-scraper-headed --batch laws.txt --output ./laws
```

### 示例3：抓取需要登录的网站

对于需要登录的网站，先用浏览器手动登录，然后复制登录后的页面 URL：

```bash
site-scraper-headed --url "https://example.com/protected-page" --wait 5
```

**注意**：有头模式会弹出真实浏览器窗口，你可以在脚本运行期间手动操作（如登录）。

## 高级技巧

### 查看帮助

```bash
site-scraper-headed --help
```

### 指定输出目录

```bash
site-scraper-headed --url "https://example.com" --output ~/Documents/抓取结果
```

### 组合使用

```bash
site-scraper-headed \
  --batch urls.txt \
  --output ./results \
  --format markdown \
  --wait 5
```
