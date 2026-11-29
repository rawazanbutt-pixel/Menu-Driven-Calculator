import random

secret=random.randint(1,20)
tries=0
print("I am thinking of number between 1 and 20")


while True:
    guess = int(input("your guess:"))
    tries = tries + 1

    if guess < secret:
        print("too low")
    elif guess > secret:
        print("too high")  
    else:
        print(f"correct! you got it it in {tries}tries.")  
        break