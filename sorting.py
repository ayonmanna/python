'''a=[10,5,7,1,8,7]
print(sorted(a,reverse=True))'''
# if >18 then vote <18 not vote
'''ages=[59,18,12,10,19,20]
voted=list(filter(lambda age:age>18,ages))
print(voted)'''
li = [5, 7, 22, 97, 54, 62, 77, 23, 73, 61]

final_list = list(filter(lambda x: x%2==0, li))
print(final_list)