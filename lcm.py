class cal_lcm:
    def __init__(self,n1,n2):
        self.n1=n1
        self.n2=n2
    def lcm(self):
        if (self.n1%self.n2==0):
            re=(self.n1*self.n2)/self.n2
            print(re)
            
        elif (self.n2%self.n1==0):
            re=(self.n1*self.n2)/self.n1
            print(re) 

        else:     
             if self.n1>self.n2:
                 
                 d=self.n1-self.n2
             
             else:
                 
                 d=self.n2-self.n1  
             
             if (self.n1/d and self.n2/d):
                 
                 re=(self.n1*self.n2)/d
                 
                 print(re)
             
             else:
                 
                 for i in range(d-1,0,-1):
                     
                     if (self.n1/i and self.n2/i):
                         
                         re=(self.n1*self.n2)/i
                         
                         print(re)
                         
                         break
calculate_lcm=cal_lcm(16,12)
calculate_lcm.lcm()               

