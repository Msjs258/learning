
#while
i = 0
while i < 3:
    print("meow")
    i +=1

#for
for i in [0,1,2]:
    print("meow")

#for range
for i in range(3):
    print("meow")

print("meow\n"*3,end='')

#期望用户给出正确输入
while True:
    n = int(input("What's n ?"))
    if n > 0:
        break
for _ in range(n):
    print("meow")


