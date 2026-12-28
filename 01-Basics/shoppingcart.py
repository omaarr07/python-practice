item=input("Enter the item you would like to purchase:")
Price=float(input("Enter the price of the item:"))
quantitty=int(input("how much quantity:"))
total=quantitty * Price

print(f"You have bought:{quantitty} x {item}/s")

print(f"Your Total is:{total}")