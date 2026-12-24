def main():
    height=int (input("What's height "))
    pyramid(height)

def pyramid(height):
    for i in range(height):
        print("#"*i);

main()


