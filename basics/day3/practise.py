jobs = [
    {"name": "AI Agent 实习", "city": "南京", "salary": 300, "skill": "Python"},
    {"name": "Java 后端实习", "city": "南京", "salary": 200, "skill": "Java"},
    {"name": "RAG 应用开发", "city": "上海", "salary": 250, "skill": "Python"},
    {"name": "前端实习", "city": "南京", "salary": 150, "skill": "JS"},
    {"name": "大模型应用开发", "city": "北京", "salary": 280, "skill": "Python"},
]

def show_jobs(jobs):
    for job in jobs:
        print(f"{job['name']} | {job['city']} | {job['salary']}")


def filter_city(jobs,city):
    result = []
    for job in jobs:
        if job["city"] == city:
            result.append(job)

    return result
        


def avg_salary(jobs):
    if len(jobs) == 0:
        return 0
    total = 0
    for job in jobs:
        total +=job["salary"]

    return round(total/len(jobs),1)

def filter_skill(jobs, skill):
    result =[]
    for job in jobs:
        if job["skill"] == skill:
            result.append(job)
    return result

show_jobs(jobs)


nanjing = filter_city(jobs, "南京")
show_jobs(nanjing)

print("南京平均薪资：", avg_salary(nanjing))
show_jobs(filter_skill(nanjing, "Python"))