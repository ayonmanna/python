'''class car:
    def __init__(self,company,color,n,p):
        self.company=company
        self.color=color 
        self.n=n
        #self.price=price()
        self.p=p

    def price(self):
        print("price of the car :",self.p)
    def start(self):

        print("the car is strt..& my color is & wheel no. :",self.color,self.n)
       
car1=car('tesla','black',2,2100000)
car1.price()
print(car1.color)
car1.start()    '''
class dog:
    def __init__(self,breed):
        self.breed=breed
    def setcolor(self,color):
        self.color=color
    def getcolor(self):
        return self.color
d1=dog('hybrid')
d1.setcolor('blue')
print(d1.getcolor())               
