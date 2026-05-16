# site-scraper-headed

## Description
A universal website data scraping tool using headed browser (Playwright) to bypass anti-crawling mechanisms. Designed for non-technical users with minimal technical operations.

## Installation
```bash
pip3 install site-scraper-headed
```

## Usage

### Interactive Mode (Recommended for beginners)
```bash
site-scraper-headed --interactive
```

### Single Page
```bash
site-scraper-headed --url "https://example.com/page"
```

### Batch Scraping
```bash
site-scraper-headed --batch urls.txt
```

## Features
- **Universal**: Auto-adapts to any website without selector configuration
- **Headed Mode**: Real browser window bypasses most anti-bot detection
- **One-click Setup**: Auto-detects environment and guides dependency installation
- **Smart Recognition**: Automatically identifies main content areas
- **Multiple Outputs**: Markdown / HTML / Screenshot

## System Requirements
- macOS / Windows / Linux
- Python 3.8+
- ~500MB disk space (for Chromium)

## License
MIT
