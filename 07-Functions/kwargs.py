#Get the state addresss
def address(**kwargs):
    for keys,values in kwargs.items():
        print(keys,":",values)

address(street="123 Fake St",
      city="Detroit",
      state="MI",
      zip="54321")