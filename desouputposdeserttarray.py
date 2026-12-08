des = ["ice","apple","banana","mellon","cream"]
ask = input("desetrytuyu")
for i in range(5):
    if ask == des[i]:
        print("Found at",i + 1,)
    elif ask != des[i]:
        print("Not Found")