'''class testa():
    def __init__(self,topic):
        self.topic=topic
    def display(self):
        print(self.topic)
test=testa("python")
test.display()     '''
class circle():
    def __init__(self,r,r1):
        self.r=r
        self.r1=r1
    def cal(self):
        v=3.14*self.r1**2
        return v
c1=circle(5,1)
print("the volume :",c1.cal())              