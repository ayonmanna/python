class base(object):
    def __init__(self,name):
        self.name=name
    def getname(self):
        return self.name
class child(base):
    def __init__(self,name,age):
        base.__init__(self,name)
        self.age=age
    def getage(self):
        return self.age
class grandchild(child):
    def __init__(self,name,age,address):
        child.__init__(self,name,age)
        self.address=address
    def getaddress(self):
        return self.address
g=grandchild('ayon','21','kona')
print(g.getname(),g.getage(),g.getaddress())                
