l=list(map(int,input("entr ur nos :").split()))
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if(l[i]<l[j]):
            t=l[j]
            l[j]=l[i]
            l[i]=t
print("aftr sorting :",l)  
k=int(input("entr k st largest ele :"))
print(l[k-1])          
