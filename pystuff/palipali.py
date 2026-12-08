n = str(input("8-2 ost"))

strn = str(n)
rstrn = strn[::-1]
intn = rstrn
if n == intn:
    print("yespalindrome")
else:
    print("nopalindrome")