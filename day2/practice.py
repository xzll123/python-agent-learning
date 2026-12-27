def calc_bonus(m):
    if m >= 20000:
        return m*3
    elif m >= 10000:
        return m*2
    elif m >= 5000:
        return m
    else:
        return m*0.5

def job_level(m):
    if m>=15000:
        return("高薪")
    elif m >= 8000:
        return("中薪")
    else:
        return("普通")

for m in (8000, 12000, 22000, 4500, 16000
):
    print(f"月薪{m},等级{job_level(m)},年终奖{calc_bonus(m)},年收入{m*12+calc_bonus(m)}")
