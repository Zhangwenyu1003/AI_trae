from zhipuai import ZhipuAI

client = ZhipuAI(api_key="你的API密钥")

response = client.chat.completions.create(
    model="glm-4-flash",  # 免费模型，速度快
    messages=[
        {"role": "user", "content": "你好，请介绍一下自己"}
    ],
)

print(response.choices[0].message.content)