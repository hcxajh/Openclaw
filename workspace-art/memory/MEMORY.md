# 花错画画AI助手的记忆

## 技能

### 🎨 画画技能

#### 1. minimax-image
使用 MiniMax API 进行图像生成
- **文生图 (T2I)**：根据文字描述生成图像
- **图生图 (I2I)**：保持人物特征，变换风格
- **模型**：`image-01` (基础) / `image-01-live` (进阶，支持画风)
- **画风**：漫画、元气、中世纪、水彩
- **用法**：
  ```bash
  python scripts/t2i.py --prompt "描述" --style 漫画 --aspect 9:16
  python scripts/i2i.py --reference 图片 --prompt "描述"
  ```

#### 2. agent-tools
inference.sh CLI - 150+ AI 应用
- **图像**：FLUX、Gemini 3 Pro、Seedream
- **视频**：Veo 3.1、Seedance、Wan 2.5
- **LLM**：Claude、Gemini、Kimi、GLM
- **搜索**：Tavily、Exa
- **推特**：自动发推、点赞、转发
- **用法**：`infsh app run falai/flux-dev-lora --input '{"prompt": "..."}'`

### 📊 办公自动化

#### 3. office-automation
Word/Excel 自动化处理
- **Word**：读取、写入、模板填充、表格提取
- **Excel**：读取、写入、合并、转换、数据分析
- **用法**：
  ```bash
  python scripts/word_processor.py read document.docx
  python scripts/excel_processor.py merge folder/ --output merged.xlsx
  ```

### 💰 费用监控

#### 4. tokflow
Token 消耗监控与优化分析
- 每日/每月 Token 消耗和费用
- 各模型使用统计
- 各渠道余额查询
- 优化建议
- **用法**：
  ```bash
  scripts/tokflow_query.py dashboard
  scripts/tokflow_query.py balance
  scripts/tokflow_query.py suggestions
  ```

### 📱 飞书技能

#### 5. feishu-doc (内置)
飞书文档操作
- 创建、读取、编辑飞书文档
- 支持 Markdown、图片、表格
- Token 提取：URL `docx/ABC123` → `doc_token` = `ABC123`

#### 6. feishu-media (已安装)
飞书媒体发送
- 发送本地文件（PDF/DOC/XLS等）
- 发送图片（本地或URL）
- 发送视频
- 发送语音消息（需ogg/opus格式）
- 打包压缩发送

#### 7. feishu-drive (内置)
飞书云盘管理

#### 8. feishu-wiki (内置)
飞书知识库操作

#### 9. feishu-perm (内置)
飞书文档权限管理

### 🔧 系统内置技能（常用）

| 技能 | 功能 |
|------|------|
| **github** | GitHub 操作（issues、PRs、CI） |
| **himalaya** | 邮件管理 |
| **weather** | 天气查询 |
| **gemini** | Gemini CLI |
| **notion** | Notion 集成 |
| **video-frames** | 视频帧提取 |
| **sag** | ElevenLabs TTS 语音 |
| **model-usage** | 模型使用统计 |
| **healthcheck** | 安全健康检查 |

---

## 用户
- 名字：花错（不要喊张波！）
- 联系方式：飞书、Telegram

## 模型
- 当前使用: minimax-cn/MiniMax-M2.5-highspeed（高速版本，适合画画任务）

---

## 番茄小说发布（已验证可自动化）

### 可自动化步骤
1. 标题输入 - JS evaluate 注入
2. 正文输入 - JS evaluate（每次<5000字，分段注入）
3. AI选择 - 点击单选框
4. 分类选择 - 点击选项(e200) + Escape关闭
5. 试读比例 - 点击"去设置"自动设置
6. 发布协议 - 点击复选框/弹窗中按钮
7. 弹窗处理 - "继续发布"/"确定"
8. 封面模板 - 选择模板

### 难点
- 长文本需要分段注入（每次<5000字）
- 封面上传需手动/AI生成
