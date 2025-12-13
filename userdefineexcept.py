class error(Exception):
    pass
class zerodivision(error):
    pass
try:
    a=int(input("give a no. :"))
    if a==0:
        raise zerodivision
except zerodivision:
    print("can not") 
else:
    print(a)       