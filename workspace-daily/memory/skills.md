# 技能库 📦

> 记录已学习的技能，方便随时调用

## 已安装技能

### 1. minimax-image（MiniMax 绘图）
- **位置**：`~/.openclaw/skills/minimax-image/`
- **功能**：文生图 (T2I) + 图生图 (I2I)
- **模型**：`image-01`（基础）、`image-01-live`（支持画风转换）
- **画风**：漫画、元气、中世纪、水彩
- **用法**：
  ```bash
  python scripts/t2i.py --prompt "描述" --style 漫画
  python scripts/i2i.py --reference <图片> --prompt "描述"
  ```

### 2. office-automation（Office 自动化）
- **位置**：`~/.openclaw/skills/office-automation/`
- **功能**：Word/Excel 自动化
- **用法**：
  ```bash
  python scripts/word_processor.py read/write/template/extract/format
  python scripts/excel_processor.py read/write/merge/convert/analyze
  ```

### 3. agent-browser-core（浏览器自动化）
- **位置**：`~/.openclaw/skills/agent-browser-core/`
- **功能**：Rust 版浏览器控制
- **特点**：快照 → refs → 操作 → 快照

### 4. browser-use（AI 浏览器）
- **位置**：`~/.openclaw/skills/browser-use/`
- **功能**：LLM 控制的浏览器自动化
- **支持**：Claude、Gemini、云端 stealth 模式

### 5. agent-tools（150+ AI 应用）
- **位置**：`~/.openclaw/skills/agent-tools/`
- **功能**：inference.sh CLI
- **能力**：FLUX 绘图、Veo 视频、LLM 调用、搜索、推特自动化

### 6. find-skills（技能发现）
- **位置**：`~/.openclaw/skills/find-skills-0.1.0/`
- **命令**：`npx skills find <关键词>`
- **安装**：`npx skills add <包> -g -y`

### 7. self-improving-agent（自我进化）
- **位置**：`~/.agents/skills/self-improving-agent/`
- **功能**：从经验中提取模式，更新技能文件

---

## 飞书技能（内置）

| 技能 | 功能 |
|------|------|
| feishu-doc | 文档读写、表格、图片上传 |
| feishu-drive | 云盘文件管理 |
| feishu-wiki | 知识库操作 |
| feishu-perm | 权限管理 |
| feishu-bitable | 多维表格 CRUD |

---

## 其他内置技能

| 技能 | 功能 |
|------|------|
| 浏览器 | browser 工具控制网页 |
| 搜索 | web_search 网页搜索 |
| 天气 | wttr.in 查天气 |
| 邮件 | himalaya CLI 管邮件 |
| GitHub | gh CLI 查 PR/issues |
| PDF | nano-pdf 编辑 PDF |
| 视频 | ffmpeg 提取帧/片段 |

---

*更新：2026-03-11*
