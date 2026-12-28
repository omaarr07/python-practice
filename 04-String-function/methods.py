name="Alan"
phone_number=input("Enter your number")

#result=len(name)
#result=name.find("k")finds the letter from the beginning
#result=name.rfind("a")finds the letter in a reverse order
#result=name.upper() Capitizes the entire name
#result=name.lower()
#result=name.isdigit()
#result=name.isalpha()#denotes false if the name has spaces and numbers

#repetitions=phone_number.count("-")

repetitions=phone_number.replace("-","")



print(repetitions)