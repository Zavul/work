n = int(input("3 digit armstrong number"))
ln = n
total = 0
while n > 0:
    digit = n%10
    total = total + (digit**3)
    n = n//10
if ln == total:
    print("yesararararararm")
else:
    print("noararararararm")