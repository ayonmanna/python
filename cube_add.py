n1,n2=map(int,input().split())
#n1=int(input("entr the 1st no. :"))
#n2=int(input("entr 2nd no. :"))
s=0
for i in range(n1,n2+1):
    s=i*i*i+s
print(s)    

