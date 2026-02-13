# 🛡️ X (Twitter) Web3 DEX 传道者自动化机器人

这是一个基于 **Python + Playwright + Gemini AI** 的轻量化 X 平台自动化工具。它被设计为“模块化”架构，可以根据不同的“人设文件”快速切换账号行为。

当前配置的人设：**Web3 DEX 传道者 (DEX Evangelist)**。

---

## ✨ 核心功能

* **人设分离**：核心引擎 (`core.py`) 与人设逻辑 (`persona_dex.py`) 解耦，支持快速切换。
* **AI 智能回复**：调用 Gemini 1.5 Flash API，根据推文内容生成专业、不重复的英文回复。
* **拟人化操作**：集成 `playwright-stealth` 绕过自动化检测，支持随机点赞与打字延迟。
* **智能调度**：在设定的时间窗口内（如 18:00 - 23:00）随机运行，避免 24 小时高频操作导致的封号。
* **免密登录**：利用 `state.json` 保存浏览器上下文，无需在脚本中输入密码。

---

## 📂 文件结构说明

* `core.py`: 核心驱动脚本，负责网页交互与 AI 调用。
* `persona_dex.py`: **人设配置文件**，包含搜索关键词、AI 提示词、点赞概率等。
* `scheduler.py`: **调度器**，控制脚本运行的时间段和频率。
* `login.py`: 辅助脚本，用于首次手动登录并保存状态。
* `Start_Bot.bat`: Windows 一键启动脚本。
* `state.json`: (运行后生成) 存储浏览器 Cookies 和 Session。

---

## 🛠️ Windows 部署步骤

### 第一步：环境准备
1. 安装 [Python 3.11+](https://www.python.org/downloads/) (安装时务必勾选 **"Add Python to PATH"**)。
2. 获取 [Gemini API Key](https://aistudio.google.com/)。

### 第二步：安装依赖库
打开 CMD 或 PowerShell，执行以下命令：
```bash
pip install playwright playwright-stealth google-generativeai
playwright install chromium