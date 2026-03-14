#!/Users/huacuo/miniconda3/bin/python3
"""
简单的浏览器自动化工具 - 基于Playwright
"""
import argparse
import os
import sys
from pathlib import Path

# 截图为用户提供
SCREENSHOT_PATH = "/tmp"

def screenshot(filename="screenshot.png", full=False):
    """截图"""
    from playwright.sync_api import sync_playwright
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # 访问URL（如果提供）
        if len(sys.argv) > 2 and sys.argv[2] == "goto":
            url = sys.argv[3] if len(sys.argv) > 3 else "http://localhost:3000"
            page.goto(url)
        
        # 截图
        path = os.path.join(SCREENSHOT_PATH, filename)
        page.screenshot(path=path, full_page=full)
        print(f"Screenshot saved: {path}")
        browser.close()

def open_url(url):
    """打开URL并截图"""
    from playwright.sync_api import sync_playwright
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        
        filename = f"browse_{url.replace('://', '_').replace('/', '_')[:50]}.png"
        path = os.path.join(SCREENSHOT_PATH, filename)
        page.screenshot(path=path, full_page=True)
        print(f"Opened: {url}")
        print(f"Screenshot: {path}")
        browser.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple browser automation")
    parser.add_argument("command", help="screenshot or open")
    parser.add_argument("url", nargs="?", default="http://localhost:3000")
    
    args = parser.parse_args()
    
    if args.command == "screenshot":
        screenshot()
    elif args.command == "open":
        open_url(args.url)
    else:
        print(f"Unknown command: {args.command}")
