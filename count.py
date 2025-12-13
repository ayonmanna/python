a=[]
n=int(input("entr ur size :"))
for i in range(n):
    a.append(int(input("entr ur no. :")))
for i in range(len(a)):
    print(a[i],end=" ")
def sort(a):
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if a[i]>a[j]:
                t=a[i]
                a[i]=a[j]
                a[j]=t
print("aftr sorting :")
sort(a)                
for i in range(len(a)):
    print(a[i],end=" ") 
def cou_nt(a):
  for i in range(len(a)):
      c=0
      for j in range(i+1,len(a)):
          if a[i]==a[j]:
              c=c+1
              i=i+1
      print(c+1)        
cou_nt(a)        


   