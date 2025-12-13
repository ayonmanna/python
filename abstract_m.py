from abc import ABC,abstractmethod
class polygon(ABC):
    @abstractmethod
    def side(self):
        pass
        
class triangle(polygon):
    def side(self):
        print("i have 3 sides")
class rectangle(polygon):
    def side(self):
        print("i have 4 sides")
class penragon(polygon):
    def side(self):
        print("i have 5 sides")
t=triangle()
t.side()
r=rectangle()
r.side()
p=penragon()
p.side()                            