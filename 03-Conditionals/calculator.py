operator=input("Enter an operator ( - + % * / ):")
num1=int(input("Enter the 1st Number"))
num2=int(input("Enter the 2nd Number"))

if operator == "+":
    print(round(num1+num2,3))
elif operator =="-":
    print(round(num1-num2,3))
elif operator=="*":
    print(round(num1*num2,3))
elif operator=="%":
    print(round(num1%num2,3))
elif operator=="/":
    print(round(num1/num2,3))
else:
    print("Please Enter A Valid Operator")
