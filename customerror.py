n=int(input("entr a number between 5 to 10 :"))
if(n<5 or n>10):
    raise ValueError("eeror")
else:
 print(n)