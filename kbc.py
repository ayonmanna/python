questions=[["national flower of our country","jasmin","lotus","sunflower","rose",4],
           ["national flower of our country","jasmin","lotus","sunflower","rose",4],
           ["national flower of our country","jasmin","lotus","sunflower","rose",4],
           ["national flower of our country","jasmin","lotus","sunflower","rose",4]]
levels=[1000,2000,3000,4000]

for i in range(0, len(questions)):
    question = questions[i]
    print(f"Question for Rs. {levels[i]}")
    print(f"{question[0]} :")
    print(f"a. {question[1]},  b. {question[2]},  c. {question[3]},  d. {question[4]}")
    
    reply = int(input("Enter your value between 1 to 4: "))
    
    if reply == question[-1]:
        print(f"You won the prize of Rs. {levels[i]}")
    else:
        print("Sorry, try again next time...")
