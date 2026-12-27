import requests

# url = "https://api.open-meteo.com/v1/forecast?latitude=32.06&longitude=118.80&current_weather=true"
# r = requests.get(url, timeout=15)


url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 32.06, "longitude": 118.80, "current_weather": True}
r = requests.get(url, params=params, timeout=15)

print(r.status_code)
print(r.text[:200])

d = r.json()
print(type(d))                                  # <class 'dict'>
print(d["current_weather"])                     # 里面一个字典
print(d["current_weather"]["temperature"])      # 当前温度
print(d["current_weather"]["windspeed"])        # 风速
