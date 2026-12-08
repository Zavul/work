dessert = []
t = 0
for i in range(5):
    ask = (input("enter a dessert"))
    dessert.append(ask)
    if ask == "Ice cream" or ask == "icecrem" or ask == "ice cream" or ask == "icecream" or ask == "Icecream":
        t  = t + 1
print("",t,"ppl chose iccream")