age=int(input("Enter your age"))
temp=int(input("Enter the temperature"))
a=int(input("Enter the number"))

status="Adult"if age>=18 else "Child"
game="Game is Cancelled"if temp>30 or temp<=20 else "Game Is Not Cancelled"
oddEven="Even"if a%2==0 else "Odd"
print(oddEven)