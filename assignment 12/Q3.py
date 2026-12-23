

add=lambda num1,num2 : num1+num2


subtraction=lambda num1,num2 : num1-num2


multiplication=lambda num1,num2 : num1*num2

division=lambda num1,num2 : num1/num2


no1=int(input("Enter first number:"))
no2=int(input("Enter second number:"))
ans=add(no1,no2)
print("Addition :", ans)
ans=subtraction(no1,no2)
print("Subtraction :", ans)
ans=multiplication(no1,no2)
print("Multiplication :", ans)
ans=division(no1,no2)
print("Division :", ans)

