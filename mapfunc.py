'''def addition(n):
    return n+n
n=(1,2,3,4)
re=map(addition,n)
print("list of the no. eith add by itself :",list(re))'''
'''n=(1,2,3,4)
re=map(lambda x:x+x,n)
print("add the list :",list(re))'''
'''n1=[1,2,3,4]
n2=[5,6,7,8]
re=map(lambda x,y:x+y,n1,n2)
print("add the 2 touple :",list(re))'''
'''n1=[
    [1,2],
    [3,4]
]
n2=[
    [1,2],
    [1,2]
]
re=map(lambda x,y:x+y,n1,n2)
print("add the 2 matrix :",list(re))'''
import numpy as np
m1=np.array([[1,2],
            [3,4]])
m2=np.array([[5,6],
            [7,8]])
add=lambda m1,m2:m1+m2
print("add 2 matrix :",add(m1,m2))

