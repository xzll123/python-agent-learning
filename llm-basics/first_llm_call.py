import os
import requests
from dotenv import load_dotenv

load_dotenv()                           # 读 .env 里的变量到环境变量
key = os.getenv("DEEPSEEK_API_KEY")     # 取出来
assert key, "没找到 key，检查 .env 位置和变量名"

url = "https://api.deepseek.com/chat/completions"
headers = {"Authorization": f"Bearer {key}"}
payload = {
    "model": "deepseek-chat",
    "messages": [{"role": "user", "content": "用一句话介绍 AI Agent"}],
}

try:
    r = requests.post(url, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    d = r.json()
    print(d["choices"][0]["message"]["content"])
except requests.RequestException as e:
    print("请求失败：", e)
