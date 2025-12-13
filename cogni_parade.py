strg=[]
n=int(input("entr ur std no. :"))
strg=input("entr ur strng. :")
#print(strg[1])
i=0
j=n-1
found=False
while(i<n):
    if (strg[i]=='I'):
        if found==True:
            break
        else:
            found=True
    i=i+1
while(j>=i):
    if (strg[j]=='I'):
        break
    j=j-1
if i==n:
    print(0)
else:
    print(i,j)
    print(j-i+1)            
