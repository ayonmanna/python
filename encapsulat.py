# Python program to
# demonstrate private members

# Creating a Base class
'''class base:
    def __init__(self):
        #protected member
        self._a=2
class derived(base):
    def __init__(self):
        base.__init__(self)
        print("calling protected member of base class :",self._a)
        # modify of the protected member
        self._a=3
        print("modify of the protectedd member :",self._a)
ob1=derived()
ob2=base()  
print(ob1._a)
print(ob2._a)'''           

'''class Base:
    def __init__(self):
        self.a = "GeeksforGeeks"
        self.__c = "GeeksforGeeks"

# Creating a derived class
class Derived(Base):
    def __init__(self):

        # Calling constructor of
        # Base class
        Base.__init__(self)
        print("Calling private member of base class: ")
        print(self.__c)


# Driver code
obj1 = Derived()
print(obj1)'''
class MyClass:
    def __init__(self):
        self.__a = 10

obj = MyClass()
# print(obj.__a)  # This would raise an AttributeError
print(obj.MyClass__a)  # Name mangling: accessing the private attribute
obj.MyClass__a = 20    # Modifying the private attribute
