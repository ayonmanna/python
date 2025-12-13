#arr=[1,2,2,1,3,4,3]
n=int(input("entr array size :"))
arr=[]
for i in range(0,n):
    arr.append(int(input(f"entr the {i+1}th ele :")))
count_dict={}
for num in arr:
    count_dict[num]=count_dict.get(num,0)+1
print(count_dict)    
non_dupli=[num for num in count_dict if count_dict[num]==1 ]
for key,value in count_dict.items():
    print(f"{key} is {value}")
