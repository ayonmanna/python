'''class add(object):
    def __init__(self,n1,n2):
        self.n1=n1
        self.n2=n2
    def addfunc(self):
        print(self.n1+self.n2)
class cal(add):
    def __init__(self,m1,m2):
        self.m1=m1
        self.m2=m2
        super().__init__(self.m1,self.m2)
    def subtrfunc(self):
        print(self.m1-self.m2) 
c1=cal(10,5)
#c1.subtrfunc()
c1.addfunc()  '''
from abc import ABC,abstractclassmethod
# may contain both method of corcreate method and abstract
class Rk(ABC):
    def rk(self):
        print("concreate method")
class lol(Rk):
      def rk(self):
           super().rk()
           print("subclass")
l=lol()
l.rk()           

                    
        