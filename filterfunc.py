'''a=[1,2,3,4,5,6]
even=filter(lambda x:x%2!=0,a)
print("even no. r :",list(even))'''
# find out even no. from a list
''''a=[1,2,3,4,5,6]
even=map(lambda x:x%2!=0,a)
print("even no. r :",list(even))'''
#multiple of 3
a=[1,2,3,6,9,7,8,12]
def mult_3(v):
    if v%3==0:
        return v
re=filter(lambda x:mult_3(x),a)   
print("multiply of 3 :",list(re)) 