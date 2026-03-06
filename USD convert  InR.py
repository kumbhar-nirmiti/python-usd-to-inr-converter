def converter (USD_val):
    INR_val =USD_val*83
    print (USD_val,"usd=",INR_val,"INR")
converter(1)



# user input ?
def converter ():
    USD_val = float(input("enter the USD value:"))
    INR_val =USD_val*83
    print (USD_val,"usd=",INR_val,"INR")

converter()
