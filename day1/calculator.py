#将输入字符串转化为整型
x = int(input("What's x? "))
y = int(input("What's y? "))

print(x+y)

#格式化较大整型
x = int(input("What's x? "))
y = int(input("What's y? "))

z= x+y

print(f"{z:,}")


#浮点数运算
x = float(input("What's x? "))
y =  float(input("What's y? "))

z = x+y  
print(z)

#四舍五入函数round(浮点数,四舍五入位数)

x = float(input("What's x? "))
y =  float(input("What's y? "))

z = round(x+y,2)  
print(z)

#格式化输出实现四舍五入函数

x = float(input("What's x? "))
y =  float(input("What's y? "))

z = x+y 
print(f"{z:.2f}")
