"""
赋值多个变量为同一个值
"""
# a=b=c=10
# print(a)
# print(b)
# print(c)


# 赋值多个变量为不同的值
# A,B,C=10,20,30
# print(A,B,C)

# 关键字不能作为变量名  可以从下面方式查看关键字
# 1.进入命令交互模式 python
# 2. import keyword  导入
# 2. print(keyword.kwlist)  打印所有关键字列表



# 互换变量值
# 1. 添加第三个变量互换 例如：
# a=10
# b=20
#
# c=a
# a=b
# b=c
# print(a,b)

# 2. 也可python语法 例如：
a=10
b=20
a,b=b,a   # 直接互换

print(a,b)
