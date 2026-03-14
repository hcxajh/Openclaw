#!/bin/bash
# 八字解析自动化测试脚本
# 用法: ./test_bazi.sh

echo "=== 1. 打开八字页面 ==="
agent-browser open http://localhost:3000/bazi

echo "=== 2. 获取页面快照 ==="
agent-browser snapshot --json > /tmp/snap1.json
echo "年份输入框: e10, 月份: e11, 日期: e12, 时辰: e13, 解析按钮: e14"

echo "=== 3. 填写生日 ==="
agent-browser fill e10 1990
agent-browser fill e11 1
agent-browser fill e12 1
agent-browser fill e13 12

echo "=== 4. 点击解析按钮 ==="
agent-browser click e14

echo "=== 5. 等待结果加载 ==="
agent-browser wait --load networkidle
agent-browser wait 2000

echo "=== 6. 截图保存 ==="
agent-browser screenshot /tmp/bazi_result.png

echo "=== 7. 获取结果快照 ==="
agent-browser snapshot --json > /tmp/snap2.json

echo "=== 8. 点击高级功能：婚姻分析 ==="
agent-browser click e29
agent-browser wait 2000
agent-browser screenshot /tmp/bazi_marriage.png

echo "=== 完成！==="
echo "截图保存在: /tmp/bazi_*.png"
