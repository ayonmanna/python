x,y=map(int,input("entr ur 2 nos :").split())
print(x+y)
# as list taking using map function 
x=list(map(int,input("entr ur 2 nos :").split()))
s=0
for i in range(len(x)):
      s=s+x[i]
print(s)