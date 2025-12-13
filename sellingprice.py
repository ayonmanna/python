maxcostitem=""
maxcost=0
totalp=0
n=int(input("entr items no. :"))
for i in range(n):
    item=input("entr name of items :")
    q=int(input("entr the quantity :"))
    price=int(input("entr the price :"))
    total=q*price
    totalp=total+totalp
    if totalp>maxcost:
        maxcostitem=item
    avg=totalp/(i+1) 
print("item{}, total price :{:.2f} and avg price {:.2f}".format(maxcostitem,totalp,avg))       
