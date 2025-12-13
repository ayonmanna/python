import functools
import operator
lis=[1,2,3,6,5]
lis1=[1,2,3,4,5]
'''print("the max ele of the list :")
a=functools.reduce(lambda a,b:a if a>b else b,lis)
print(a)
a=functools.reduce(operator.add,lis,lis1)
print(a)'''
a=list(map(lambda x,y:x+y,lis,lis1))
print("add of the list :",a)