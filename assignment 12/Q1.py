
def checkOvwel(chr):
    if chr.lower() in ("aeiou"):
        return True
    else:
        return False

def main():
    ch=input("Enter character").strip()
    if len(ch)==1 and ch.isalpha():
        if checkOvwel(ch):
            print(ch, " is ovwel")
        else:
            print(ch," is constant")

    else:
        print("Enter single character")

if __name__=="__main__":
    main()