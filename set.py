# not allow any duplicate value in the set syntax ={}
'''s={1,2,1,2,1,33}
print(s)'''
ay=set()
n=int(input("entr how many nos u want :"))
for i in range(n):
    ele=int(input(f"entr ur {i+1} element :"))
    ay.add(ele)
print(ay)