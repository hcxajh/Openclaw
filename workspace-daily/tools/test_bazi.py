#!/usr/bin/env python3
"""
八字解析自动化测试 - Python版本
"""
import subprocess
import json
import time
import os

def run(cmd):
    """执行命令"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"→ {cmd}")
    if result.stdout:
        print(result.stdout)
    if result.returncode != 0 and result.stderr:
        print(f"Error: {result.stderr}")
    return result.stdout

def get_snapshot():
    """获取页面快照"""
    output = run("agent-browser snapshot --json")
    try:
        return json.loads(output)
    except:
        return None

def main():
    print("=" * 50)
    print("八字解析自动化测试")
    print("=" * 50)
    
    # 1. 打开页面
    run("agent-browser open http://localhost:3000/bazi")
    time.sleep(1)
    
    # 2. 获取快照找到元素
    print("\n--- 获取页面元素 ---")
    snap = get_snapshot()
    if snap and 'data' in snap:
        refs = snap['data'].get('refs', {})
        print("找到的元素:")
        for ref, info in list(refs.items())[:10]:
            print(f"  {ref}: {info.get('name', info.get('role', 'N/A'))}")
    
    # 3. 填写表单
    print("\n--- 填写生日信息 ---")
    run('agent-browser fill e10 1990')  # 年
    run('agent-browser fill e11 1')    # 月
    run('agent-browser fill e12 1')    # 日
    run('agent-browser fill e13 12')   # 时
    
    # 4. 点击解析
    print("\n--- 点击解析按钮 ---")
    run("agent-browser click e14")
    
    # 5. 等待结果
    print("\n--- 等待加载 ---")
    run("agent-browser wait --load networkidle")
    time.sleep(2)
    
    # 6. 截图
    print("\n--- 截图 ---")
    run("agent-browser screenshot /tmp/bazi_auto.png")
    
    # 7. 获取结果
    print("\n--- 分析结果 ---")
    snap = get_snapshot()
    if snap and 'data' in snap:
        snapshot_text = snap['data'].get('snapshot', '')
        # 提取关键信息
        for line in snapshot_text.split('\n'):
            if '日柱' in line or '日主' in line or '格局' in line:
                print(f"  {line.strip()}")
    
    # 8. 测试婚姻分析
    print("\n--- 测试婚姻分析功能 ---")
    # 找到婚姻分析按钮
    snap = get_snapshot()
    if snap and 'data' in snap:
        refs = snap['data'].get('refs', {})
        for ref, info in refs.items():
            if '婚姻' in str(info.get('name', '')):
                print(f"点击: {ref} - {info.get('name')}")
                run(f"agent-browser click {ref}")
                time.sleep(2)
                run("agent-browser screenshot /tmp/bazi_marriage_auto.png")
                break
    
    print("\n" + "=" * 50)
    print("测试完成！")
    print("=" * 50)

if __name__ == "__main__":
    main()
