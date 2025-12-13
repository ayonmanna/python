'''a=int(input("entr ur no. :"))
n=a
s=0
while n!=0:
    r=n%10
    s=s+r
    n=n//10
print(s)  '''
class sumdigit:
    def __init__(self,value):
        self.value=value
        self.n=self.value 
        self.s=0 
        while self.n!=0:
            self.r=self.n%10
            self.s=self.s+self.r
            self.n=self.n//10
    def print(self):
        print(self.s)       
d=sumdigit(121)
d.print()           