import numpy as np
a=np.zeros((2,2))
b=np.zeros((2,2))
c=np.zeros((2,2))
for i in range(2):
   for j in range(2):
      v=int(input(f"entr ur {i,j} position value :"))
      a[i,j]=v
for i in range(2):
   for j in range(2):
      v1=int(input(f"entr ur {i,j} position value :"))
      b[i,j]=v1   
#print(a[i,j]*b[i,j])       
for i in range(2):
   for j in range(2):
#c[i,j]=0
      for k in range(2):
         c[i,j]=a[i,k]*b[k,j]+c[i,j]
#v2=c[i,j]
print(c)               
     