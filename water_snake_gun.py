import random

#0=water
#1=snake
#2= gun       snake water gun
match_matrix=  [[0,  1,   -1],#snake
                [-1, 0,   1],#water
                [ 1, -1,  0]#gun
                ]

score=[]
c=0
for i in range(5):
    rn=random.randint(0,2)
    #print(rn)
    print("let's play...")
    n=int(input("entr no ..."))
    print(f"compuer give {rn}")
    print(f"u give {n}")
    c += match_matrix[n][rn]
    
    print(c)
