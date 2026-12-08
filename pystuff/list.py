import random

score_ai = 0
score_me = 0
m = 0
while m==0:
    list = ["rock", "paper", "scissors"]
    print(list)
    print("Type 1 to stop")
    ask = input("enter your choice")
    r = random.choice(list)
    print(r)
    if ask == r:
        print("draw")
    if ask == "rock" and r == "paper":
        print("You lose")
        score_ai = score_ai + 1
    elif ask == "scissors" and r == "rock":
        print("You lose")
        score_ai = score_ai + 1
    elif ask == "paper" and r == "scissors":
        print("You lose")
        score_ai = score_ai + 1
    elif ask == "scissors" and r == "paper":
        print("You win")
        score_me = score_me + 1
    elif ask == "rock" and r == "scissors":
        print("You win")
        score_me = score_me + 1
    elif ask == "paper" and r == "rock":
        print("You win")
        score_me = score_me + 1
    elif ask != "rock" and ask != "paper" and ask != "scissors" and ask != "1":
        print("INVALID CHOICE")

    elif ask == "1":
        m = 1

    print("AI scored", score_ai)
    print("Me scored", score_me)
