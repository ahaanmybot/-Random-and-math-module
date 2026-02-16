import random
print("welcome to the guessing game")
number=random.randint(0,10)
while True:
    ged=int(input("enter your guess="))
    if number==ged:
        print("you beat the Game the actual number is",number)
        break
    elif number>ged:
        print("you guessed smaller") 
    else:
        print("you guessed bigger")