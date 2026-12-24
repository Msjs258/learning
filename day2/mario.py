#马里奥二维
def main():
    print_square1(5)
    print()
    print_square2(4)

def print_square1(size):

    for i in range(size):
        for j in range(size):
            print("#",end='')
        print()
        
def print_square2(size):
    for i in range(size):
        print("#"*size)

    
main()