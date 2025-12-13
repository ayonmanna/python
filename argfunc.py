'''def func(arg1,*args):
    print("the ele :",arg1)
    for i in args:
        print(i,end=" ")
func(1,2,3)     '''
'''def func(**kwargs):
    for key,value in kwargs.items():
        print("%s: %s"%(key,value))
func(name='ayon manna',age='21',city='Howrah')   '''
'''def adder(*args):
    s=0
    for num in args:
        s += num
    print("total is :",s)
adder(1,2,3,4)   '''
# *args used in oops concept like class
class car():
    def __init__(self,*args):
        self.speed=args[0]
        self.color=args[1]

audi=car(200,'black')
bmw=car(150,'red')
mg=car(150,'white')                 
print(audi.color)
print(audi.speed)