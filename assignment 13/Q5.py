
def main():
    marks= float(input("Enter markes :"))
    if marks>=75:
        print("Distinction")
    elif marks<75 and marks>=60:
        print("First Class")
    elif marks<60 and marks>=50:
        print("Second Class")
    else:
        print("Fail")

        
if __name__=="__main__":
    main()
   