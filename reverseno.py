class reverse:
    def __init__(self,value):
        self.value=value
        self.r=0
    def op(self):
         
           while self.value!=0:
              d=self.value%10
              self.r=self.r*10+d
              self.value=self.value//10
           print(self.r)
    def checkpallindrom(self):
         if self.r==self.value:
              print("pallindrom")  
         else:
              print("not pallindron")          
          
ob=reverse(1213)
ob.op()
ob.checkpallindrom()
