'''file=open('ayon.txt','r')
for i in file:
    print(i)
file.close()  '''
with open('ayon.txt','a') as file:
    file.write('lora\n')
