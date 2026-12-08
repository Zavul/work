n = int(input("number"))
while (n > 1):
if(n == 0)or (n == 1):
    print("factorial is 1")
else:
    f = f*n
    n = n - 1
    print("factorial is "(f))