bill={
    'pizza':100,
    'puffs':20,
    'colddrink':10
}
t=0
order=input("we have only 100-pizza,20-puffs,10-colddrinks :\n if u order something then press yes :")
while(order=='yes'):
    take_order=input("entr ur order..:")
    n1=int(input("entr no. of items :"))
    t=t+bill[take_order]*n1
    order=input("add something then yes otherwise no. :")
print(f"ur total bill {t}")
print("thank u")    


