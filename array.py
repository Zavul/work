arr =  []
tot = 0
sum = sum(arr)
for i in range(15):
    n = int(input("enter a number"))
    arr.append(n)
    tot = tot + arr[i]

print(tot)