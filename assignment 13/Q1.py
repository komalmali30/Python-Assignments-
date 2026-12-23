
def reactangleArea(leng,wed):
    return leng*wed

def main():
    lenght=float(input("Enter leanght of rectangle : "))
    width=float(input("Enter width of rectangle :"))
    area= reactangleArea(lenght,width)
    print("area :", area)

if __name__=="__main__":
    main()