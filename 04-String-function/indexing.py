credit_number="123-456-784-9234"

print(credit_number[0])
print(credit_number[4:7])
print(credit_number[0:])
print(credit_number[:4])
print(credit_number[-1])

reverse=credit_number[::-1]#used to reverse the entire string
last_digit=credit_number[-4:]
print(f"The last 4 digits of your credit card are 123-456-784-{last_digit}")
print(reverse)