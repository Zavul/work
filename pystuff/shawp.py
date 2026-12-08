stock = ["rock", "paper", "scissors","banana","gamama","jarana","salara"]
price = [11,111,1111,22,222,2222,3]
m = 0
while m == 0:
    print(stock)
    ask = input("Enter your choice: ")
    a = stock.index(ask)
    total_price = price[a] + total_price
    print(total_price)
    asc = int(input("Enter your discount: "))
    total_price = (total_price / 100) * asc
    if ask == "1":
        m = 1