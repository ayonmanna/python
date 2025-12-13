# u can used same name of method
# i used here also inheritance method
'''class shape:
    def area(self):
        pass
class rectangle(shape):
    def __init__(self,w,l):
        self.w=w
        self.l=l
    def area(self):
        re=self.l*self.w
        print("area of the rectangle :",re)  
class circle(shape):
    def __init__(self,r):
        self.r=r       
    def area(self):
        re=self.r*3.14
        print("area of the circle :",re)
r1=rectangle(1,1)
r1.area()
c1=circle(1)
c1.area()      '''
# inherit behavior of parent class and used constructor 
class person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name)
        print(self.age)    
class student(person):
    def __init__(self, name, age,idnum):
        self.idnum=idnum
        person.__init__(self,name,age) 
        
        print(self.idnum)   

s1=student('ayon',20,33)
s1.display()