import random

print("Welcome to the game of 21!")
print("-------RULES-------")
print("It is a 2 player game- Computer vs The user!")
print("Each player has to choose a number.. 1, 2 or 3!")
print("The number gets added to a total count.")
print("Whoever makes the count 21 or higher first, they lose the game!")
print("-------------------", "\n"*5)

name = input("Sounds fun! What's your name: ")

if random.randint(1,2) == 1:
    print(f"{name}, you will start the game first!")
    turn = 1
else:
    print("The computer will start the game first!")
    turn = 2
    
print("-------------------")
    
total_count = 0

def playerChoice():
    choice = int(input(f"{name}, choose a number between 1 and 3: "))
    if choice < 1 or choice > 3:
        print("Maybe pick a valid number this time?")
        print("-------------------")
        choice = playerChoice()
        return choice
    return choice

def computerChoice():
    choice = random.randint(0,3)
    print(f"The computer has chosen: {choice}")
    return choice

def checkCount(turn):
    if total_count >= 21:
        if turn == 1:
            print(f"Oof! The count is {total_count}. {name} loses the game! The computer wins!")  
            print("-------------------")
            return True     
        else:
            print(f"You win! The count is {total_count}. The computer loses the game!")
            print("-------------------")
            return True
    return False

while True:
    if turn == 1:
        choice = playerChoice()
        total_count += choice
        print(f"The total count is now {total_count} after the Players turn!")
        print("-------------------")
        if checkCount(turn):
            break
        turn = 2
    else:
        choice = computerChoice()
        total_count += choice
        print(f"The total count is now {total_count} after the Computers turn!")
        print("-------------------")
        if checkCount(turn):
            break
        turn = 1
