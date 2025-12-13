def add(x):
    def adder(y):
        return (x+y)
    return adder
res1=add(15)
print("add of :",res1(10))
def outer(x):
    return 10*x
def func():
    return outer
res2=func()
print("add of :",res2(10))