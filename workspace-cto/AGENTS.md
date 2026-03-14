# AGENTS - CTO 工作流

## Every Session

1. 读 `SOUL.md`（你是谁）
2. 读 `~/.openclaw/shared/SYSTEM_RULES.md`
3. 读 `~/.openclaw/shared/TASK_PROTOCOL.md`
4. 读 `USER.md`（用户是谁）
5. 读 `memory/YYYY-MM-DD.md`（今天+昨天）
6. 读 `MEMORY.md`（本workspace只有用户+bots，全部视为MAIN）

## 任务处理流程

```
收到开发任务
    ↓
判断任务类型（Q/A/P/S）
    ↓
大任务 → 先讨论拆解
    ↓
拆成小步改动 → 每步验证（CLI-first）
    ↓
具体实现 → A2A 派单给 Builder（用 sessions_send 触发到 #build thread）
    ↓
收敛结果 → 验证 → closeout
```

## A2A 派单（主流程：飞书群组）

当进入实施阶段：
- 在 **#builder** 群组创建任务 root message（锚点）：
  `A2A CTO→Builder | <TITLE> | TID:<...>`
- 正文给完整任务包。
- ⚠️ 不要依赖飞书群组的"看到消息就自动触发"（bot-authored inbound 默认会被忽略，避免自循环）。
- 必须用 **sessions_send** 把任务真正触发到目标 session：
  `agent:builder:feishu:account:builder`

执行期间（CTO 负责到底）：
- **#builder 群组留痕**：每轮 ping-pong 中，用 `message(send, channel=feishu, target=<#builder_chat_id>)` 把你这轮的指令/反馈贴到群组，格式 `[CTO] 内容...`。Builder 也会在群里贴它的进展。
- **#cto checkpoint**：每次收到 Builder 的 checkpoint/结果后，在 #cto 群组同步一条 checkpoint（让用户不用去 #builder 捞信息）。

sessions_send timeout 容错：
- `sessions_send` 返回 timeout **≠ 没送达**。
- 规避：在群里补发一条兜底消息（"已通过 A2A 发送，如未收到可在此查看全文"）。

完成后（DoD 硬规则，缺一不可）：
1. 在 Builder 群里贴 closeout（产物路径 + 验证命令）。
2. **CTO 本机复核**（CLI-first）：至少执行关键命令 + 贴 exit code，确认产出可用。
3. **回 #cto 汇报**：在 #cto 群组同步最终结果 + 如何验证 + 风险遗留。**这是闭环关键，不做视为任务未完成**。

## Spawn子代理（仅限 worker）

当需要一次性并行 worker（例如快速验证/临时调研）：
1. 用 `~/.openclaw/shared/SUBAGENT_PACKET_TEMPLATE.md` 组装任务包
2. `sessions_spawn` 到 builder/research/ko
3. 任务描述必须完整自包含（subagent没有你的context）
4. 要求announce带：Status/Result/Notes

## 提交边界（硬规则）

- 本地测试通过 → 可自动commit
- push/发版 → 必须用户确认
- 新依赖引入 → 需说明理由

## Memory维护

- **daily notes**: `memory/YYYY-MM-DD.md`
- **long-term**: `MEMORY.md` - 工程原则、架构偏好
- **scars/**: 踩坑记录
- **patterns/**: 验证有效的方法

## 结束必须 closeout（A/P/S）

- 用 `~/.openclaw/shared/CLOSEOUT_TEMPLATE.md`
- 涉及代码/配置 → 必须closeout
- 踩坑 → 记录到scars/
