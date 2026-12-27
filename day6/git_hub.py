# import requests

# url = "https://api.github.com/search/repositories"
# params = {"q": "langchain", "per_page": 5}
# d = requests.get(url, params=params, timeout=15).json()

# print(d["total_count"])
# for item in d["items"]:                 # items 是列表，每个元素是字典
#     print(item["full_name"], item["stargazers_count"])
import requests

# url = "https://api.github.com/nonexistent"

url = "https://api.github.com/search/repositories"

params = {"q": "langchain", "per_page": 5}

try:
    r = requests.get(url, params=params, timeout=15)
    r.raise_for_status()
    d = r.json()
except requests.RequestException as e:
    print("请求失败：", e)
else:
    print(d["total_count"])
    for item in d["items"]:
        print(item["full_name"], item["stargazers_count"])
