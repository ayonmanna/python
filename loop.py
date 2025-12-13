'''s='ayonmanna'
for l in s:
    if l=='a' or l=='y':
        continue
    print(l,end=" ")'''
for i in range(1,5):
    for j in range(2,5):
        if j%i==0:
            break
        print(i," ",j)