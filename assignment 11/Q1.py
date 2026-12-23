def checkprime(num):
    if(num<=1):
        False
    else:
        i=2
        while i*i<=num:
            
            if num%i==0:
                
                return False
            
            i+=1
            

        return True

def main():
    no=int(input("Enetr number:"))
    if(checkprime(no)):
        print(no, "is prime number")
    else:
        print(no, "is not prime number")

if __name__=="__main__":
    main()