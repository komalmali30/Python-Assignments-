def chkPalindrome(num):
    rev=0
    original=num
    while num>0:
        digit=num%10;
        rev=rev*10+digit
        num=num//10
    
    return original==rev    # one line  #retrun original==str(num)[::-1] #[::-1] used for revers the string

def main():
    no=int(input("Enter number:"))
    ans=chkPalindrome(no)
    print(ans)
    if chkPalindrome(no):
        print(no, "is palindrome number")
    else:
        print(no, "is not palindrome number")

if __name__=="__main__":
    main()