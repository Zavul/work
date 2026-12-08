n = int(input("Enter a number: "))
p = n - 1
c = 2
s = bool(True)
while c <= p:
    r = 0
    r = n % c
    if r == 0:
        s = bool(False)
    c = c + 1
if s == False:
    print("not prime number")
else:
    print("prime number")