import random
def guess(x):
    computerguess = int(random.randint(1,x))
    userguess = 0
    while userguess!=computerguess:
        userguess = int(input(f"guess a number btw 1 to {x} : "))
        if userguess < computerguess:
            print("sorry guess again, 😔 Too Low")
        elif userguess > computerguess:
            print("sorry guess again, 😔 Too high")
    print(f"Yaaaa, you guess the number {computerguess}  it right 🥳")

guess(10)