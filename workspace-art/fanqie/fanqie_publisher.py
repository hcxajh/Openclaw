#!/usr/bin/env python3
"""
番茄小说短故事自动发布脚本
用于辅助发布短故事到番茄小说平台

注意：部分步骤需要手动操作（正文粘贴、封面上传等）
"""

import os
import sys
import time
import webbrowser

# ============== 配置 ==============
CONFIG = {
    # 故事文件路径
    "story_file": "/Users/huacuo/.openclaw/workspace-art/fanqie/2026-03-12/001/婆婆的拆迁款.txt",
    # 封面文件路径
    "cover_file": "/tmp/openclaw/uploads/cover.png",
    # 故事标题（如果重复会自动加后缀）
    "title": "婆婆的拆迁款",
    "title_alt": "婆婆的拆迁款新版",
    # 分类
    "category": "社会伦理",
    # 试读比例
    "trial_read_percent": 30,
    # 发布页面URL
    "publish_url": "https://fanqienovel.com/main/writer/publish-short",
}

def load_story():
    """加载故事内容"""
    story_file = CONFIG["story_file"]
    if os.path.exists(story_file):
        with open(story_file, 'r', encoding='utf-8') as f:
            return f.read()
    return None

def check_files():
    """检查必要文件"""
    print("\n" + "="*50)
    print("检查文件...")
    print("="*50)
    
    # 检查故事文件
    story = load_story()
    if story:
        story_len = len(story)
        trial_chars = int(story_len * CONFIG["trial_read_percent"] / 100)
        print(f"✅ 故事文件: {CONFIG['story_file']}")
        print(f"   字数: {story_len}")
        print(f"   试读({CONFIG['trial_read_percent']}%): {trial_chars}字")
    else:
        print(f"❌ 故事文件不存在: {CONFIG['story_file']}")
        return False
    
    # 检查封面文件
    if os.path.exists(CONFIG["cover_file"]):
        print(f"✅ 封面文件: {CONFIG['cover_file']}")
    else:
        print(f"⚠️ 封面文件不存在: {CONFIG['cover_file']}")
        print("   可以在发布时使用AI生成封面")
    
    return True

def print_steps():
    """打印发布步骤"""
    story = load_story()
    story_len = len(story) if story else 0
    trial_chars = int(story_len * CONFIG["trial_read_percent"] / 100)
    
    print("\n" + "="*50)
    print("番茄小说发布流程步骤")
    print("="*50)
    
    steps = f"""
【第1步】打开发布页面
  浏览器访问: {CONFIG['publish_url']}

【第2步】输入标题
  - 点击标题输入框
  - 输入: {CONFIG['title']}
  - 如果提示标题重复，使用: {CONFIG['title_alt']}

【第3步】输入正文（手动操作）
  - 点击正文区域
  - 粘贴故事内容 (共{story_len}字)
  - 提示: 内容较长，建议手动粘贴

【第4步】设置AI使用
  - 选择"是否使用AI" → 是

【第5步】设置作品分类
  - 点击"请选择作品分类"
  - 选择"{CONFIG['category']}"
  - 点击空白处确认

【第6步】设置试读比例
  - 点击"去设置"
  - 设置为{CONFIG['trial_read_percent']}% (约{trial_chars}字)

【第7步】勾选发布协议
  - 勾选"我已阅读短故事发布事项"

【第8步】设置封面（两种方案）
  方案A: AI生成封面（推荐）
    - 点击"封面制作"
    - 使用"制作封面"标签
    - 选择模板或输入提示词生成
  
  方案B: 手动上传
    - 点击"封面制作"
    - 切换到"本地上传"
    - 选择封面文件: {CONFIG['cover_file']}

【第9步】点击下一步
  - 如果标题重复，修改为: {CONFIG['title_alt']}
  - 点击"继续发布"

【第10步】确认发布
  - 点击"确定"

发布成功！预计1天内审核完成。
"""
    print(steps)

def open_browser():
    """打开发布页面"""
    print(f"\n打开发布页面: {CONFIG['publish_url']}")
    webbrowser.open(CONFIG['publish_url'])

def main():
    import argparse
    parser = argparse.ArgumentParser(description='番茄小说发布辅助脚本')
    parser.add_argument('--open', '-o', action='store_true', help='打开发布页面')
    parser.add_argument('--steps', '-s', action='store_true', help='仅显示步骤')
    args = parser.parse_args()
    
    print("="*50)
    print("番茄小说短故事发布辅助脚本")
    print("="*50)
    
    # 检查文件
    if not check_files():
        print("\n文件检查失败，请确认文件路径正确")
        return
    
    # 打印步骤
    print_steps()
    
    # 如果指定了 --open 参数则打开发布页面
    if args.open:
        open_browser()
    
    if args.steps:
        print("\n仅显示步骤，不打开发布页面")

if __name__ == "__main__":
    main()
