from pydantic import BaseModel, ValidationError

class Job(BaseModel):
    name: str
    city: str = "南京"          # 默认值
    salary: int

j = Job(name="AI Agent 实习", salary="300")
print(j.salary)                 # 300  ← 字符串 "300" 被自动转成 int
print(j.model_dump())           # {"name": "AI Agent 实习", "city": "南京", "salary": 300}

try:
    Job(name="x", salary="abc")   # 转不成 int → 直接报 ValidationError
except ValidationError as e:
    print("校验失败")
