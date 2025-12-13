           
class sort:
    def __init__(self,list):
        self.list=list
    def sorting(self):
        for i in range(len(self.list)):
           for j in range(i+1,4):
               if self.list[i]>self.list[j]:
                   t=self.list[i]
                   self.list[i]=self.list[j]
                   self.list[j]=t
    def sortprint(self):
        for i in range(len(self.list)):
            print(self.list[i])
obj=sort([5,2,1,10])  
obj.sorting()
obj.sortprint()          

