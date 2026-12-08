class student:
    def getdata (self,name,index,age):
        self.name = name
        self.index = index
        self.age = age
    def display (self):
        print("enterd name",self.name,"enterd id",self.index,"enterd age",self.age)
s = student()
n = "Daniel"
i = "2026769"
a = "67"
s.getdata(n,i,a)
s.display()