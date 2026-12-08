import random
list = [1,2,3,4,5,6,7,8,9,10]
ask = input("Input a number 1to10")
r = random.randint(1,10)
if ask == r:
    print("We gussed",r)
else:
    print("We didn't",r)