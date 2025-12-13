l1=[]
l2=[]
l3=[]
l1=list(map(int,input("entr ur nos 1 :").split()))
l2=list(map(int,input("entr ur nos 2 :").split()))
l3=l1+l2
print(l3)
print("aftr sorting :")
for i in range(len(l3)):
    for j in range(i+1,len(l3)):
        if(l3[i]>l3[j]):
            t=l3[j]
            l3[j]=l3[i]
            l3[i]=t
print(l3)            