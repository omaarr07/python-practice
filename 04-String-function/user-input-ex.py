username=input("Enter your name:")

if len(username)>12:
    print("Your username cant be more than 12 characters")

elif not username.find(" ")==-1:
    print("Username must not have any spaces")

elif not username.isalpha():
    print("Username must not have numbers")
    
else:
    print(f"Welcome:{username}")

