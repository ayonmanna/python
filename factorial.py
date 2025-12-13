class factorial:
    def __init__(self,value):
        self.value=value
        self.f=1
    def calfact(self):
        for i in range(1,self.value+1):
            self.f=self.f*i
    def print(self):
        print(self.f)
fact=factorial(5)
fact.calfact()
fact.print()                
            
