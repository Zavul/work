n = int(input("number"))

strn = str(n)
rstrn = strn[::-1]
intn = int(rstrn)
if n == intn:
    print("yespalindrome")
    else:
    print("nopalindrome")