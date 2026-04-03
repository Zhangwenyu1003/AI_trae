# app.py
import os
from dotenv import load_dotenv
from zhipuai import ZhipuAI

"""" 运行程序

```bash
python app.py
```"""


# 加载 .env 中的环境变量
load_dotenv()
ZHIPU_API_KEY = os.getenv("ZHIPU_API_KEY")

# 初始化智谱客户端
client = ZhipuAI(api_key=ZHIPU_API_KEY)

def ai_chat(message, history=None):
    """
    调用智谱 AI 的 GLM-4-Flash 免费模型
    参数:
        message: 当前用户输入
        history: 历史对话列表，格式 [{"role": "user/assistant", "content": ...}]
    返回:
        reply: AI 的回复
        updated_history: 更新后的历史记录
    """
    if history is None:
        history = []
    
    # 将当前用户消息加入历史
    history.append({"role": "user", "content": message})
    
    try:
        response = client.chat.completions.create(
            model="glm-4-flash",           # 免费模型，速度快
            messages=history,
            temperature=0.7,
            max_tokens=2000
        )
        reply = response.choices[0].message.content
        # 将 AI 回复也加入历史，以便多轮对话
        history.append({"role": "assistant", "content": reply})
        return reply, history
    except Exception as e:
        error_msg = f"调用 AI 时出错: {e}"
        return error_msg, history

def main():
    print("AI 聊天助手启动（智谱 GLM-4-Flash），输入 'exit' 退出")
    history = []  # 保存对话历史，支持多轮上下文
    
    while True:
        user_input = input("你: ")
        if user_input.lower() == 'exit':
            print("再见！")
            break
        
        reply, history = ai_chat(user_input, history)
        print(f"AI: {reply}")

if __name__ == "__main__":
    main()