#n=input("entr the integer no. :\n")
#l=list(map(int,n.split()))
l=[]
for i in range(4):
    l.append(int(input("entr ur no. :\n")))
#print(l[1])
for i in l:
    if(i%3==0 and i%15!=0):
        print("Three",end=" ")
    elif(i%5==0 and i%15!=0):
        print("five",end=" ")
    elif(i%15==0):
        print("ThreeFive",end=" ")  
    else:
        print(i,end=" ")          