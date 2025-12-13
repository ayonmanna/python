ar=[3,4,-7,1,3,3,1,-4]
#print(ar)
s=0
for i in range(len(ar)):
    s=0
    for j in range(i,len(ar)):
         s=s+ar[j]
         if s==7:
              print(ar[i:j+1])