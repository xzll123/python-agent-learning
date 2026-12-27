# if int(input("你的年龄为:")) >= 18 :
#     print("已成年")


num = float(input("消费金额为:"))
if num >= 500 :
    print(f"{num*0.7:.2f}")
elif num >=300 :
    print("8折")
elif num >= 100 :
    print("9折")
else :
    print("不打折")