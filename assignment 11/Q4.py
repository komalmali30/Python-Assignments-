
def revers(num):
    revNum=0
    while num>0:
        digit=num%10
        revNum=revNum*10+digit
        num=num//10
    return revNum


def main():
    no=int(input("Enter number:"))
    ans=revers(no)
    print("Rvers of ", no , " is :", ans)

if __name__=="__main__":
    main()