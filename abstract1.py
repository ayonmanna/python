from abc import ABC,abstractmethod
class animal(ABC):
    @abstractmethod
    def eat(self):
        pass
    @abstractmethod
    def sleep(self):
        pass
class dog(animal):
    def eat(self):
        print("woof")
    def sleep(self):
        print("sleep d")
class cat(animal):
    def eat(self):
        print("maow")
    def sleep(self):
        print("sleep c")
d1=dog()
d1.eat()
d1.sleep()
c1=cat()
c1.eat()                    