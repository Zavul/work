from abc import ABC,abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
class Circle(Shape):
    def area(self):
        r = int(input("Radius"))
        print("Circle area",(r*r*3.14))

class Square(Shape):
    def area(self):
        l = int(input("Lenght"))
        print("Square area",(l*l))
       
c = Circle()
s = Square()
v = int(input("1c 2s"))
if v == 1:
    c.area()
elif v == 2:
    s.area()