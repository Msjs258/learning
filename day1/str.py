#从终端获取字符串
name = input("What's your name? david manland ")

#去掉字符串前的空格和首字母大写
name = name.strip().title()


#拆分字符串中的字符
first,last = name.split()
print(f"hello,{first}")

print("uiehriu",sep=" ",end='\n') 


#三种打印方式
print("hello,",name)
print("hello, "+name)
print(f"hello, {name}") 