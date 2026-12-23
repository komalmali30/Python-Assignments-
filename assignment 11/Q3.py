
def sumOfDigits(num):
    sum=0
    for i in range(len(num)):
      
        sum=sum+int(num[i])

    return sum



def main():
    no=input("Enter number:")
    ans= sumOfDigits(no)
    print("sum of digits of",no , " is : ", ans)

if __name__=="__main__":
    main()