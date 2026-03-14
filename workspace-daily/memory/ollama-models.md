

# Ollama 远程模型配置指南

## 背景

当前远程 Ollama 服务器：`10.1.1.90:11434`

### 远程已安装的模型（2026-03-10）

| 模型名称 | 大小 | 参数量 |
|----------|------|--------|
| qwen3.5:9b | 6.5GB | 9.7B |
| qwen3:8b | 5.2GB | 8.2B |
| gemma3:12b | 8.1GB | 12.2B |
| qwen3.5:27b | 17.4GB | 27.8B |

---

## 添加新模型步骤

### 步骤 1：查看远程模型列表

```bash
# 方法1：API 调用（不需要 SSH）
curl -s http://10.1.1.90:11434/api/tags

# 方法2：SSH 到远程服务器
ssh huacuo@10.1.1.90 "ollama list"
```

### 步骤 2：编辑 OpenClaw 配置

配置文件位置：`/Users/huacuo/.openclaw/openclaw.json`

需要修改两处：

#### 2.1 添加模型到 models 列表
```json
"ollama": {
  "baseUrl": "http://10.1.1.90:11434",
  "models": [
    {
      "id": "qwen3.5:9b",        // 模型 ID（远程名称）
      "name": "Qwen 3.5 9B",     // 显示名称
      "reasoning": true,
      "input": ["text"],
      "contextWindow": 128000,
      "maxTokens": 8192
    }
  ]
}
```

#### 2.2 添加模型别名
```json
"models": {
  "ollama/qwen3.5:9b": {
    "alias": "Qwen3.5-9B"
  }
}
```

#### 2.3 设置默认模型（可选）
```json
"defaults": {
  "model": {
    "primary": "ollama/qwen3.5:9b"
  }
}
```

### 步骤 3：重启 Gateway（如果需要）

```bash
openclaw gateway restart
# 或
openclaw gateway start
```

---

## 常见问题

### Q1: 如何查看当前配置的所有模型？
```bash
cat /Users/huacuo/.openclaw/openclaw.json | grep -A5 "ollama"
```

### Q2: 如何切换当前使用的模型？
在配置中修改 `defaults.model.primary` 即可

### Q3: 模型显示 "not found"？
确保远程 Ollama 服务器正在运行，且 API 可访问：
```bash
curl -s http://10.1.1.90:11434/api/tags
```

---

## 经验总结

1. **远程模型是通过 API 访问的**，不需要 SSH
2. **配置路径**：`/Users/huacuo/.openclaw/openclaw.json`
3. **模型 ID** 要和远程完全一致（如 `qwen3.5:9b`）
4. **修改后可能需要重启 Gateway** 才能生效

---

*记录时间：2026-03-10 21:27*
