def check_posi(n):
    if n<0:
        raise ValueError("the no must be a positive...")
    else:
        print("positive..")
try:
    check_posi(5)
except ValueError as e:
    print(e)
finally:
    print("welcome bro...")    

