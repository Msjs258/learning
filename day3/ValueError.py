def main():
    x=get_int1()
    print(x)

    y=get_int2("What's y? ")
    print(y)


#循环获取整数直到正确接收(给出提示信息)
def get_int1():
    while True:
        try:
           return int(input("What's x? "))
        except ValueError:
            print("x is not an integer")


#循环获取整数直到正确接收(不给出提示信息)
def get_int2(prompt):
    while True:
        try:
           return int(input(prompt))
        except ValueError:
            pass


main()