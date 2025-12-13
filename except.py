'''a=5
b='hellow'
try:
    z=a+b
except:
    print("can not addd str and int")    '''
class wrongpin(Exception):
        pass
        
def cal (a):
        try:
                if a!=111:
                  raise wrongpin("wrong pin")

                
        except wrongpin as e:
                print(e)
        else:
                print("welcome")
        finally:
                print("thanks for visiting")        
#cal(132)
cal(111)                        
        
