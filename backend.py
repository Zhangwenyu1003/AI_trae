# backend.py
import os
from flask import Flask, request, Response, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from zhipuai import ZhipuAI

load_dotenv()
client = ZhipuAI(api_key=os.getenv("ZHIPU_API_KEY"))

app = Flask(__name__)
CORS(app)  # 允许前端跨域访问

@app.route('/chat', methods=['POST'])
def chat():
    """
    接收前端传来的消息和对话历史，返回流式响应
    请求格式: JSON { "message": "用户输入", "history": [{"role": "user", "content": "..."}, ...] }
    响应格式: 流式文本，每块是一个 token
    """
    data = request.get_json()
    user_message = data.get('message', '')
    history = data.get('history', [])  # 前端传来的历史消息列表

    # 构建完整的 messages 列表：历史 + 当前用户消息
    messages = history + [{"role": "user", "content": user_message}]

    try:
        # 调用智谱 API，开启流式
        response = client.chat.completions.create(
            model="glm-4-flash",
            messages=messages,
            temperature=0.7,
            stream=True  # 关键：流式输出
        )

        def generate():
            """生成器函数，逐块返回 AI 回复"""
            for chunk in response:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

        # 返回流式响应，MIME 类型设为 text/plain 或 text/event-stream
        return Response(generate(), mimetype='text/plain')

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)