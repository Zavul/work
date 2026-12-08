c =  0
class shape :
    def getshape (self):
        self.c = int(input("1:Rectangle 2:Square 3:Triangle"))
class dimen(shape) :
    def getd (self):
        self.l = int(input("Lenght"))
        self.b = int(input("Breadth"))
        self.h = int(input("Height"))
class calc(dimen) :
    def rcalc (self):
        self.a = self.l * self.b
    def scalc (self):
        self.a = self.l * self.l
    def tcalc (self):
        self.a = (self.b * self.h)/2
    def display (self):
        print("area is ",self.a)

A = shape()
A.dimen()
if c == 1:
    A.rcalc
elif c == 2:
    A.scalc()
elif c == 3 :
    A.tcalc
A.display