#!/Users/huacuo/miniconda3/bin/python3
"""
算命应用自动化测试
"""
import os
import time
from playwright.sync_api import sync_playwright

BASE_URL = "http://localhost:3000"
SCREENSHOT_DIR = "/Users/huacuo/.openclaw/workspace-daily"

def save_screenshot(page, name):
    path = os.path.join(SCREENSHOT_DIR, f"test_{name}.png")
    page.screenshot(path=path, full_page=True)
    print(f"  📸 {name}.png")
    return path

def test_home(page):
    """测试首页"""
    print("\n=== 测试首页 ===")
    page.goto(BASE_URL)
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "01_home")
    return True

def test_bazi(page):
    """测试八字页面"""
    print("\n=== 测试八字解析 ===")
    page.goto(f"{BASE_URL}/bazi")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "02_bazi_page")
    
    # 填写生日
    page.fill('input[type="number"]', "1990")
    page.click('button:has-text("解析")')
    page.wait_for_timeout(2000)
    save_screenshot(page, "03_bazi_result")
    return True

def test_meihua(page):
    """测试梅花易数"""
    print("\n=== 测试梅花易数 ===")
    page.goto(f"{BASE_URL}/meihua")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "04_meihua_page")
    
    # 点击起卦
    page.click('button:has-text("起卦")')
    page.wait_for_timeout(2000)
    save_screenshot(page, "05_meihua_result")
    return True

def test_daily(page):
    """测试每日运势"""
    print("\n=== 测试每日运势 ===")
    page.goto(f"{BASE_URL}/daily")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "06_daily_page")
    
    # 点击生肖选择框
    page.click('.zodiac-select')
    page.wait_for_timeout(500)
    
    # 选择鼠
    page.click('text=鼠')
    page.wait_for_timeout(500)
    
    # 点击查询按钮
    page.click('text=查看今日运势')
    page.wait_for_timeout(2000)
    save_screenshot(page, "07_daily_result")
    return True

def test_marriage(page):
    """测试八字合婚"""
    print("\n=== 测试八字合婚 ===")
    page.goto(f"{BASE_URL}/marriage")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "08_marriage_page")
    return True

def test_calendar(page):
    """测试黄历"""
    print("\n=== 测试黄历 ===")
    page.goto(f"{BASE_URL}/calendar")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "09_calendar_page")
    return True

def test_dream(page):
    """测试周公解梦"""
    print("\n=== 测试周公解梦 ===")
    page.goto(f"{BASE_URL}/dream")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "10_dream_page")
    
    # 输入梦境
    page.fill('input[type="text"]', "龙")
    page.click('button:has-text("解梦")')
    page.wait_for_timeout(2000)
    save_screenshot(page, "11_dream_result")
    return True

def test_fate(page):
    """测试命理分析"""
    print("\n=== 测试命理分析 ===")
    page.goto(f"{BASE_URL}/fate")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "12_fate_page")
    return True

def test_luck(page):
    """测试吉凶预测"""
    print("\n=== 测试吉凶预测 ===")
    page.goto(f"{BASE_URL}/luck")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "13_luck_page")
    
    # 查询运势
    page.click('button:has-text("查看")')
    page.wait_for_timeout(2000)
    save_screenshot(page, "14_luck_result")
    return True

def test_coin(page):
    """测试卜卦"""
    print("\n=== 测试卜卦 ===")
    page.goto(f"{BASE_URL}/coin")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "15_coin_page")
    
    # 抛硬币
    page.click('button:has-text("抛掷")')
    page.wait_for_timeout(2000)
    save_screenshot(page, "16_coin_result")
    return True

def test_name(page):
    """测试姓名分析"""
    print("\n=== 测试姓名分析 ===")
    page.goto(f"{BASE_URL}/name")
    page.wait_for_load_state("networkidle")
    save_screenshot(page, "17_name_page")
    
    # 输入姓名
    page.fill('input[type="text"]', "张三")
    page.click('button:has-text("分析")')
    page.wait_for_timeout(2000)
    save_screenshot(page, "18_name_result")
    return True

def main():
    print("🚀 算命应用自动化测试开始")
    print("=" * 50)
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # 测试所有页面
        tests = [
            ("首页", test_home),
            ("八字解析", test_bazi),
            ("梅花易数", test_meihua),
            ("每日运势", test_daily),
            ("八字合婚", test_marriage),
            ("黄历", test_calendar),
            ("周公解梦", test_dream),
            ("命理分析", test_fate),
            ("吉凶预测", test_luck),
            ("卜卦", test_coin),
            ("姓名分析", test_name),
        ]
        
        passed = 0
        failed = 0
        
        for name, test_func in tests:
            try:
                test_func(page)
                passed += 1
                print(f"  ✅ {name} - 通过")
            except Exception as e:
                print(f"  ❌ {name} - 失败: {e}")
                failed += 1
        
        browser.close()
    
    print("\n" + "=" * 50)
    print(f"📊 测试完成: {passed} 通过, {failed} 失败")
    print(f"📁 截图位置: {SCREENSHOT_DIR}/test_*.png")

if __name__ == "__main__":
    main()
