import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["TOGETHER_API_KEY"],
    base_url="https://api.together.ai/v1",
)

model = "Qwen/Qwen3.5-9B"

response = client.chat.completions.create(
    model=model,
    messages=[
    {
        "role": "system",
        "content": "You are a transportation safety assistant."
    },
    {
        "role": "user",
        "content": "Explain predictive collision analysis in one sentence."
    }
    ],
    temperature=0.0,
    max_tokens=200,
    extra_body={
        "chat_template_kwargs": {
            "enable_thinking": False
        }
    },
)

print("Model:", model)
print("Response:", response.choices[0].message.content)