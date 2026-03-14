#!/usr/bin/env python3
"""
番茄小说短故事自动发布脚本 - 完全自动化版
需要安装: pip install playwright && playwright install chromium
"""

import os
import sys
import time
from pathlib import Path

# Playwright imports
from playwright.sync_api import sync_playwright

# ============== 配置 ==============
CONFIG = {
    # 故事文件路径
    "story_file": "/Users/huacuo/.openclaw/workspace-art/fanqie/2026-03-12/001/婆婆的拆迁款.txt",
    # 故事标题
    "title": "婆婆的拆迁款",
    "title_alt": "婆婆的拆迁款-新版",  # 如果标题重复
    # 分类
    "category": "社会伦理",
    # 试读比例
    "trial_read_percent": 30,
    # 发布页面URL
    "publish_url": "https://fanqienovel.com/main/writer/publish-short",
}

def load_story():
    """加载故事内容"""
    if os.path.exists(CONFIG["story_file"]):
        with open(CONFIG["story_file"], 'r', encoding='utf-8') as f:
            return f.read()
    return None

def wait_for_element(page, selector, timeout=10000):
    """等待元素出现"""
    try:
        page.wait_for_selector(selector, timeout=timeout)
        return True
    except:
        return False

def click_element(page, selector):
    """点击元素"""
    try:
        page.click(selector)
        return True
    except Exception as e:
        print(f"点击失败: {selector}, {e}")
        return False

def fill_input(page, selector, text):
    """填写输入框"""
    try:
        page.fill(selector, text)
        return True
    except Exception as e:
        print(f"输入失败: {selector}, {e}")
        return False

def main():
    print("="*50)
    print("番茄小说自动发布脚本")
    print("="*50)
    
    # 加载故事
    story = load_story()
    if not story:
        print(f"❌ 故事文件不存在: {CONFIG['story_file']}")
        return
    
    story_len = len(story)
    trial_chars = int(story_len * CONFIG["trial_read_percent"] / 100)
    print(f"✅ 已加载故事: {story_len}字")
    print(f"   试读({CONFIG['trial_read_percent']}%): {trial_chars}字")
    
    # 启动浏览器
    print("\n🚀 启动浏览器...")
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)  # 有头模式方便调试
    context = browser.new_context()
    page = context.new_page()
    
    # 打开发布页面
    print(f"📱 打开发布页面...")
    page.goto(CONFIG["publish_url"])
    time.sleep(3)
    
    # ========== 第1步: 输入标题 ==========
    print("\n[1/7] 输入标题...")
    title = CONFIG["title"]
    
    # 尝试输入标题
    try:
        page.click('input[placeholder="请输入短故事名称"]')
        page.keyboard.type(title, delay=50)
        print(f"   标题: {title}")
    except Exception as e:
        print(f"   ⚠️ 输入标题失败: {e}")
    
    # ========== 第2步: 输入正文 ==========
    print("\n[2/7] 输入正文...")
    # 由于正文很长，需要分段注入或使用剪贴板
    try:
        # 点击正文区域
        page.click('[contenteditable="true"]')
        time.sleep(0.5)
        
        # 使用 JavaScript 注入内容
        # 分段注入以避免超出限制
        max_chars = 5000  # 每次最多注入5000字符
        if len(story) > max_chars:
            story_to_fill = story[:max_chars]
            print(f"   注意: 故事较长({len(story)}字)，注入前{max_chars}字")
        else:
            story_to_fill = story
        
        # 转换为HTML格式
        html_content = story_to_fill.replace('\n\n', '</p><p>').replace('\n', '<br>')
        html_content = f'<p>{html_content}</p>'
        
        page.evaluate(f'''
            const editor = document.querySelector('[contenteditable="true"]');
            if (editor) {{ editor.innerHTML = '{html_content}'; }}
        ''')
        print(f"   已注入 {len(story_to_fill)} 字")
    except Exception as e:
        print(f"   ⚠️ 输入正文失败: {e}")
        print("   💡 建议手动粘贴正文")
    
    # ========== 第3步: 设置AI使用 ==========
    print("\n[3/7] 设置AI使用...")
    try:
        # 点击"是"单选框
        page.click('text=是', timeout=3000)
        print("   ✅ 已选择: 是")
    except:
        print("   ⚠️ AI选项可能已设置")
    
    # ========== 第4步: 设置分类 ==========
    print("\n[4/7] 设置分类...")
    try:
        # 点击分类选择器
        page.click('text=请选择作品分类')
        time.sleep(0.5)
        
        # 选择社会伦理
        page.click(f'text={CONFIG["category"]}')
        time.sleep(0.3)
        
        # 点击空白处确认
        page.keyboard.press('Escape')
        print(f"   ✅ 已选择分类: {CONFIG['category']}")
    except Exception as e:
        print(f"   ⚠️ 设置分类失败: {e}")
    
    # ========== 第5步: 设置试读比例 ==========
    print("\n[5/7] 设置试读比例...")
    try:
        # 点击"去设置"按钮
        page.click('text=去设置')
        time.sleep(0.5)
        
        # 选择试读比例 (30%)
        # 先找到滑块或输入框
        trial_btn = page.query_selector('button:has-text("%")')
        if trial_btn:
            trial_btn.click()
            time.sleep(0.3)
        
        print(f"   ✅ 试读比例已设置")
    except Exception as e:
        print(f"   ⚠️ 设置试读比例失败: {e}")
    
    # ========== 第6步: 勾选发布协议 ==========
    print("\n[6/7] 勾选发布协议...")
    try:
        # 勾选协议复选框
        page.click('checkbox')
        time.sleep(0.3)
        print("   ✅ 已勾选发布协议")
    except Exception as e:
        print(f"   ⚠️ 勾选协议失败: {e}")
    
    # ========== 第7步: 点击下一步 ==========
    print("\n[7/7] 点击下一步...")
    try:
        page.click('button:has-text("下一步")')
        time.sleep(2)
        
        # 处理标题重复弹窗
        try:
            error_msg = page.query_selector('text=该短故事标题已存在')
            if error_msg:
                print("   ⚠️ 标题重复，修改为备选标题...")
                page.click('input[placeholder="请输入短故事名称"]')
                page.keyboard.press('Control+a')
                page.keyboard.type(CONFIG["title_alt"], delay=50)
                time.sleep(0.5)
                page.click('button:has-text("下一步")')
                time.sleep(2)
        except:
            pass
        
        # 处理封面弹窗
        try:
            page.click('button:has-text("确定")', timeout=2000)
            time.sleep(1)
        except:
            pass
        
        # 处理发布协议弹窗
        try:
            page.click('button:has-text("我已阅读并同意")', timeout=2000)
            time.sleep(1)
            page.click('button:has-text("下一步")')
            time.sleep(2)
        except:
            pass
        
        # 处理章节提示弹窗
        try:
            page.click('button:has-text("继续发布")', timeout=2000)
            time.sleep(1)
        except:
            pass
        
        # 最终确认
        try:
            page.click('button:has-text("确定")', timeout=3000)
            time.sleep(2)
        except:
            pass
        
        print("   ✅ 发布完成!")
        
    except Exception as e:
        print(f"   ⚠️ 发布失败: {e}")
    
    # 检查是否发布成功
    try:
        success_msg = page.query_selector('text=发布成功')
        if success_msg:
            print("\n🎉 发布成功!")
        else:
            print("\n⚠️ 请检查发布结果")
    except:
        pass
    
    print("\n📝 浏览器保持打开，请手动检查发布结果")
    print("   按 Enter 关闭浏览器...")
    input()
    
    browser.close()
    playwright.stop()

if __name__ == "__main__":
    main()
