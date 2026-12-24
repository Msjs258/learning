'''
#自定义函数
def hello():
    print("hello?",end='')

name = input("What's your name? ")
hello()
print(name)

#自定义函数带参数(默认)
def hello(to="world"):
    print("hello?",to)

name = input("What's your name? ")
hello(name)
'''

#自定义函数带返回值
def main():
    x = int (input("What's x ? "))
    print("x's square is ",square(x))

def square(x):
    return pow(x,2)
main();




