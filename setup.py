from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="site-scraper-headed",
    version="0.1.0",
    author="Caroline Shen",
    author_email="caroline.shen@sunrisebiz.cn",
    description="用有头浏览器抓取反爬网站的通用工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Caroline-S2468/site-scraper-headed",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Internet :: WWW/HTTP :: Browsers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "playwright>=1.40.0",
        "beautifulsoup4>=4.12.0",
        "lxml>=4.9.0",
        "markdownify>=0.11.0",
        "click>=8.0.0",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "site-scraper-headed=site_scraper_headed.cli:main",
        ],
    },
)
