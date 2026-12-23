
def main():
    n=int(input("Enter number:"))
    print(f"{n:b}")    
    print(f"{n:08b}")
    

    print(format(20, "b"))    
    print(format(20, "08b"))


if __name__=="__main__":
    main()