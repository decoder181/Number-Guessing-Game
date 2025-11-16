import random

print("Welcome to my number game. Guess a number, 1-100. You will be shown how close you are to the actual number. Good luck!")

x = True

def nwgme():
    return  random.randint(1, 100)

num = nwgme()

while x:
    guess = int(input("Input your number >"))

    if guess > num:
        print("You are", guess - num, "from the number.")

    elif guess < num:
        print("You are", num - guess, "from the number.")

    elif guess == num:
        
        x = input("You got it! Y to play again, n to quit.").lower()
        x = (x == "y")
        num = nwgme()