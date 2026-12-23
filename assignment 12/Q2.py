def factor(num):
    fact=[]
    for i in range(1,num+1):
        if num%i==0:
            print(i, end=" ")

    return fact


def main():
    no=int(input("Enter number:"))
    factor(no)
    

if __name__=="__main__":
    main()