#!/usr/bin/env python3
"""
番茄小说 - 分类选择自动化
"""

from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # 打开发布页面
        page.goto("https://fanqienovel.com/main/writer/publish-short")
        page.wait_for_load_state("networkidle")
        
        print("请先填写标题和正文...")
        input("完成后回车继续...")
        
        # 点击分类选择器
        print("\n[1] 点击分类选择器...")
        page.click('text=请选择作品分类')
        page.wait_for_timeout(500)
        
        # 打印页面上的所有文本，看看分类选项在哪里
        print("\n页面上的可点击元素:")
        elements = page.query_selector_all('text=社会伦理')
        for i, el in enumerate(elements):
            print(f"  {i}: {el.text_content()}")
        
        # 尝试点击社会伦理
        print("\n[2] 选择社会伦理分类...")
        try:
            # 使用更精确的定位
            page.click('div[role="option"]:has-text("社会伦理")', timeout=3000)
            print("  ✅ 选择成功")
        except:
            # 尝试其他方式
            page.click('text=社会伦理', timeout=3000)
            print("  ✅ 选择成功")
        
        page.wait_for_timeout(500)
        
        # 点击空白处确认
        print("\n[3] 点击空白处确认...")
        page.keyboard.press("Escape")
        
        print("\n✅ 分类设置完成!")
        input("按回车退出...")
        
        browser.close()

if __name__ == "__main__":
    main()
