#!/usr/bin/env python3
"""番茄小说发布辅助脚本 - 使用Playwright直接操作"""

import os
import time

# 读取故事内容
story_file = "/Users/huacuo/.openclaw/workspace-art/fanqie/2026-03-12/001/婆婆的拆迁款.txt"
with open(story_file, 'r', encoding='utf-8') as f:
    story_content = f.read()

print(f"故事字数: {len(story_content)}")

# 启动playwright
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    # 打开发布页面
    page.goto("https://fanqienovel.com/main/writer/publish-short")
    page.wait_for_load_state("networkidle")
    time.sleep(2)
    
    # 输入标题
    page.fill('input[placeholder="请输入短故事名称"]', "婆婆的拆迁款")
    print("已输入标题")
    
    # 点击正文区域
    page.click('[contenteditable="true"]')
    time.sleep(1)
    
    # 使用键盘输入内容（逐行输入）
    print("开始输入正文...")
    # 由于内容太长，直接用剪贴板
    page.keyboard.press("Control+v")
    time.sleep(5)
    
    # 检查字数
    word_count = page.locator('.text-primary').text_content()
    print(f"当前字数: {word_count}")
    
    print("\n请手动完成剩余步骤:")
    print("1. 选择AI: 是")
    print("2. 选择分类: 社会伦理")
    print("3. 设置试读比例")
    print("4. 勾选发布协议")
    print("5. 点击下一步")
    print("6. 确认发布")
    
    input("\n完成后按回车关闭浏览器...")
    browser.close()
