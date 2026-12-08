n = int(input("enter the number: "))
n2 = n
r = 0
n3 = 0
while n > 0:
    n3 = n%10
    r = n3 + r*10
    n = n//10
if r == n2:
    print("plainefwrebrjytj")
else:
    print("notplainefwrebrj")
