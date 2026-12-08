t = []
mini = 999999999999999999999999999999999999
maxi = -99999999999999999999999999999999999
for i in range(10):
    te = int(input("enter temperature"))
    t.append(te)
    if t[i] < mini:
        mini = t[i]
    elif t[i] > maxi:
        maxi = t[i]
print("min is ",mini,"max is ",maxi,)