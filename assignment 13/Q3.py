def is_perfect(n):
    if n <= 1:
        return False

    total = 0
    for i in range(1, n // 2 + 1):
        if n % i == 0:
            total += i

    return total == n

def main():

    num = int(input("Enter a number: "))
    if is_perfect(num):
        print(f"{num} is a perfect number.")
    else:
        print(f"{num} is not a perfect number.")


if __name__=="__main__":
    main()