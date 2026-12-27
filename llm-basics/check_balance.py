import os
import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("DEEPSEEK_API_KEY")
assert key, "没找到 key，检查 .env 位置和变量名"

url = "https://api.deepseek.com/user/balance"
headers = {"Authorization": f"Bearer {key}"}

try:
    r = requests.get(url, headers=headers, timeout=15)
    r.raise_for_status()
    data = r.json()
    print("是否可用:", data.get("is_available"))
    for info in data.get("balance_infos", []):
        print(
            f"余额 {info['total_balance']} {info['currency']} "
            f"(充值 {info['topped_up_balance']} + 赠送 {info['granted_balance']})"
        )
except requests.RequestException as e:
    print("请求失败：", e)
