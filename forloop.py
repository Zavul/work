T = 0
a = 0
minim = 0
maxi = 0
av = 0
for a in range(10):
    N = int(input("enter a number"))
    if N > -99999999999999999999999999999999999999999999999:
        maxi = N
    elif N < 9999999999999999999999999999999999999999999999:
        minim = N
    T = N + T
    av = T/10
    a = a + 1
print("total is",T,"avg is",av,"max is",maxi,"min is",minim,)