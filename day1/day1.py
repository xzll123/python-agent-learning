"""# -*- coding: utf-8 -*-
# Day 1 作业：变量 + 类型 + print + input

# 1. 定义三个变量：你的名字、年龄、学校
name = "阿澈"
age = 20
school = "南京某大学"

# 2. 用 print 把这三样拼成一句话打印出来
print("我叫" + name + "，今年" + str(age) + "岁，在" + school + "读书")

# 3. 用 input 问一个问题，并把它回显出来
answer = input("你最喜欢的一门课是？")
print("你回答的是：" + answer)"""

ages = int(input("你今年几岁了"))
ages += 10

print(f"十年后你{ages}岁")
