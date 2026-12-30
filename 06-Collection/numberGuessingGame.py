import random
lowest_num=1
highest_num=100
answer=random.randint(lowest_num,highest_num)
guesses=0
is_running=True

print("Python Random Number Guessing Game")
print(f"Enter a number between{lowest_num }and {highest_num} ")

while is_running:
    guess=(input("Enter the number"))
   
    if guess.isdigit():
        guess=int(guess)
        guesses+=1
        if guess>highest_num or guess<lowest_num:
            print(f"The number cannot exceed {lowest_num} or {highest_num}")
        elif guess<answer:
            print("Too Low !! Try Again")
        elif guess>answer:
            print("Too High!! Try Again!")
        else:
            print(f"CORRECT! The answer was{answer}")
            print(f"It Took You {guesses} Guesses!")
    else:
         print("invalid response")
         print(f"Enter a number between{lowest_num} and {highest_num}")


