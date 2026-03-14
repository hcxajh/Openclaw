# OpenClaw 定时任务完全指南

## 概述

定时任务（Cron Jobs）可以让 OpenClaw 在指定时间自动执行任务并发送消息到指定渠道。

## 任务文件位置

```
~/.openclaw/cron/jobs.json
```

## 任务结构

```json
{
  "jobs": [
    {
      "id": "唯一ID",
      "name": "任务名称",
      "enabled": true,
      "schedule": {
        "kind": "cron",
        "expr": "cron表达式"
      },
      "payload": {
        "kind": "agentTurn",
        "message": "要发送的消息内容"
      },
      "delivery": {
        "mode": "announce",
        "channel": "feishu",
        "to": "user:用户ID",
        "accountId": "账号名"
      },
      "state": {}
    }
  ]
}
```

## Cron 表达式格式

```
分 时 日 月 周
┌  ┌  ┌  ┌  ┌
│  │  │  │  │
│  │  │  │  └─── 周 (0-6, 0=周日)
│  │  │  └────── 月 (1-12)
│  │  └────────── 日 (1-31)
│  └───────────── 小时 (0-23)
└──────────────── 分钟 (0-59)
```

### 常用表达式

| 表达式 | 含义 |
|--------|------|
| `0 8 * * *` | 每天 8:00 |
| `30 7 * * *` | 每天 7:30 |
| `0 9 * * 1-5` | 工作日 9:00 |
| `25 9 * * 1-5` | 工作日 9:25 |
| `*/15 * * * *` | 每15分钟 |
| `*/4 * * * *` | 每4分钟 |
| `0 0 * * *` | 每天午夜 |
| `0 * * * *` | 每小时整点 |

## 常用命令

### 添加任务（命令行）

```bash
openclaw cron add \
  --name "任务名" \
  --cron "cron表达式" \
  --message "消息内容" \
  --channel feishu \
  --to "user:用户ID" \
  --account 账号名 \
  --announce
```

### 查看任务

```bash
openclaw cron list
```

### 删除任务

```bash
openclaw cron remove 任务ID
```

### 手动管理

直接编辑 `~/.openclaw/cron/jobs.json`：
1. 读取现有任务
2. 添加新任务到 `jobs` 数组
3. 保存文件

## 目标格式

### 飞书用户
```
user:ou_xxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 飞书群聊
```
chat:oc_xxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 电报用户
```
user:用户ID或用户名
```

### 电报群组
```
chat:群组ID
```

## 账号配置

### 飞书账号
| 账号名 | 说明 |
|--------|------|
| daily | 日常对话 |
| coding | 编程助手 |
| art | 画画助手 |
| video | 视频助手 |

### 电报账号
| 账号名 | 机器人 |
|--------|--------|
| daily | @zip_xiaohua_bot |
| coding | @huacuocodeing_bot |
| art | @huacuo_huahua_bot |

## 完整示例

### 示例1：每日天气提醒

```json
{
  "id": "weather-daily",
  "name": "每日天气",
  "enabled": true,
  "schedule": {
    "kind": "cron",
    "expr": "30 7 * * *"
  },
  "payload": {
    "kind": "agentTurn",
    "message": "给我发郑州今天的天气预报"
  },
  "delivery": {
    "mode": "announce",
    "channel": "feishu",
    "to": "user:ou_95e8881ead17df0dde6049db1bac3341",
    "accountId": "daily"
  }
}
```

### 示例2：股票提醒

```json
{
  "id": "stock-alert",
  "name": "股票提醒",
  "enabled": true,
  "schedule": {
    "kind": "cron",
    "expr": "25 9 * * 1-5"
  },
  "payload": {
    "kind": "agentTurn",
    "message": "查询银信科技(300231)股票价格并发送给我"
  },
  "delivery": {
    "mode": "announce",
    "channel": "feishu",
    "to": "user:ou_95e8881ead17df0dde6049db1bac3341",
    "accountId": "daily"
  }
}
```

### 示例3：每4分钟测试任务

```json
{
  "id": "test-4min",
  "name": "测试任务",
  "enabled": true,
  "schedule": {
    "kind": "cron",
    "expr": "*/4 * * * *"
  },
  "payload": {
    "kind": "agentTurn",
    "message": "echo hello"
  },
  "delivery": {
    "mode": "announce",
    "channel": "feishu",
    "to": "user:ou_95e8881ead17df0dde6049db1bac3341",
    "accountId": "daily"
  }
}
```

## 注意事项

1. **Gateway 必须运行**：定时任务依赖 Gateway 服务
2. **检查状态**：查看 `state.nextRunAtMs` 确认任务是否被调度
3. **错误处理**：`state.consecutiveErrors` 连续错误需要排查
4. **手动编辑**：命令行失败时可直写编辑 jobs.json

## 故障排查

### 任务未执行
1. 检查 Gateway 状态：`openclaw gateway status`
2. 确认 `enabled: true`
3. 查看 `state.nextRunAtMs` 是否正确

### 消息未送达
1. 检查 `--to` 目标格式
2. 确认 `--account` 账号存在
3. 确认 `--channel` 渠道启用

### 查看日志

```bash
tail -f ~/.openclaw/logs/gateway.log | grep cron
```

## 快速添加任务的 Python 脚本

```python
import json
from datetime import datetime

def add_cron_job(jobs_file, job_name, cron_expr, message, channel, to, account_id):
    with open(jobs_file) as f:
        data = json.load(f)
    
    new_job = {
        'id': f"{job_name}-{int(datetime.now().timestamp()*1000)}",
        'name': job_name,
        'enabled': True,
        'createdAtMs': int(datetime.now().timestamp()*1000),
        'updatedAtMs': int(datetime.now().timestamp()*1000),
        'schedule': {'kind': 'cron', 'expr': cron_expr},
        'sessionTarget': 'isolated',
        'wakeMode': 'now',
        'payload': {'kind': 'agentTurn', 'message': message},
        'delivery': {
            'mode': 'announce',
            'channel': channel,
            'to': to,
            'accountId': account_id
        },
        'state': {'consecutiveErrors': 0}
    }
    
    data['jobs'].append(new_job)
    
    with open(jobs_file, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"✅ 已添加任务: {job_name}")

# 使用示例
add_cron_job(
    '~/.openclaw/cron/jobs.json',
    '每日简报',
    '0 8 * * *',
    '生成今日简报',
    'feishu',
    'user:ou_xxx',
    'daily'
)
```
