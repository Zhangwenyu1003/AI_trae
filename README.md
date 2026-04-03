
# AI 聊天助手

一个基于智谱AI GLM-4-Flash 模型的命令行聊天程序。支持多轮对话，可记住上下文，提供流畅的自然语言交互体验。

## ✨ 功能特性

- **多轮对话**：自动维护对话历史，AI 能够记住上下文
- **免费模型**：使用智谱 AI 提供的 `glm-4-flash` 免费模型，无调用成本
- **环境变量配置**：API Key 通过 `.env` 文件管理，安全便捷
- **错误处理**：网络异常或 API 错误时给出友好提示，程序不会崩溃
- **轻量简洁**：仅依赖两个第三方库，易于理解和扩展

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <your-repo-url>
cd AI_trae
```

### 2. 安装依赖

确保你的 Python 版本 ≥ 3.8，然后安装所需库：

```bash
pip install -r requirements.txt
```

`requirements.txt` 内容：
```
python-dotenv
zhipuai
```

### 3. 配置 API Key

1. 访问 [智谱AI开放平台](https://open.bigmodel.cn/) 注册账号，获取 API Key。
2. 在项目根目录创建 `.env` 文件，写入以下内容：
   ```
   ZHIPU_API_KEY=27e447e042554a94a553069389dc4f81.JoJ3sLKhhPEQgrB1
   ```

> ⚠️ **重要**：`.env` 文件不要提交到版本控制系统，建议将其加入 `.gitignore`。

### 4. 运行程序

```bash
python app.py
```

启动后，你将在终端看到提示：
```
AI 聊天助手启动（智谱 GLM-4-Flash），输入 'exit' 退出
你:
```

输入你的消息，即可与 AI 对话。输入 `exit` 退出程序。

## 🧩 项目结构

```
AI_trae/
├── app.py               # 主程序，包含聊天循环和AI调用逻辑
├── requirements.txt     # Python依赖列表
├── .env                 # 环境变量（需自行创建，不提交）
└── README.md            # 项目说明文档
```

## 📦 核心代码说明

### `app.py`

- **加载环境变量**：`load_dotenv()` 读取 `.env` 文件中的 `ZHIPU_API_KEY`。
- **初始化客户端**：`ZhipuAI(api_key=ZHIPU_API_KEY)`
- **`ai_chat(message, history)`**：
  - 接收当前用户消息和对话历史。
  - 调用 `glm-4-flash` 模型生成回复。
  - 返回 AI 的回复以及更新后的历史记录。
- **`main()`**：
  - 循环获取用户输入，维护 `history` 列表，实现多轮对话。

## 🔧 自定义配置

你可以修改 `ai_chat` 函数中的模型参数：

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `model` | 模型名称（免费模型可选 `glm-4-flash`） | `glm-4-flash` |
| `temperature` | 控制回复的随机性，0~1之间 | `0.7` |
| `max_tokens` | 单次回复的最大长度 | `2000` |

例如，在 `app.py` 中调用时修改：

```python
response = client.chat.completions.create(
    model="glm-4-flash",
    messages=history,
    temperature=0.9,      # 更随机
    max_tokens=1000
)
```

## 📝 后续扩展建议

本项目已具备基础的多轮对话能力，你可以继续完善以下功能（面试加分项）：

- **流式输出**：实现逐字打印，提升交互体验。
- **命令行参数**：通过 `argparse` 支持启动时指定模型、温度等。
- **日志记录**：用 `logging` 记录每次请求的关键信息。
- **模型抽象**：设计接口类，方便切换到其他 AI 服务（如 OpenAI、本地 Ollama）。
- **单元测试**：为 `ai_chat` 函数编写测试用例，确保稳定性。


