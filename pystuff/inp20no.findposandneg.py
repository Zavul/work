count = 0
p = 0
ne = 0
while count < 20:
    n = int(input("Enter a number: "))
    if n > 0:
        p = p+1
    if n < 0:
        ne = ne+1
    count = count + 1
print("-ve is",ne,"+ve is",p)