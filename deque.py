from collections import deque
q=deque()
n=int(input("how many ele u want to be store :"))
for i in range(n):
    q.append(int(input("entr ur ele")))


e1=q.popleft()
print(e1)
e2=q.pop()
print(e2)