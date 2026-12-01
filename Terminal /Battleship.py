# Terminal Based, and did get help from my Tutor.

import random

# Create the 5x5 grid/board

def create_board():
  board = []
  for x in range(0,5):
    board.append(["O"] * 5)
  return board

# Hide the ships on the board
    
def hideShips():
    # Return a list of unique ship positions as [row, col]
    ships = []
    while len(ships) < 3:
        pos = [random.randint(0,4), random.randint(0,4)]
        if pos not in ships:
            ships.append(pos)
    return ships
 
 # Print the Board
 
def board_print(board):
        for row in board:
                print(" ".join(row))

# Check if the guessed position has a ship

def checkForShip(row, col, ships):
    if [row, col] in ships:
        ships.remove([row, col])
        board[row][col] = "S"
        print("Congratulations! You sunk my battleship!")
        if len(ships) == 0:
            print("You have sunk all my battleships! You win!")
            return True
        return False
    else:
        if board[row][col] == "X" or board[row][col] == "S":
            print("You guessed that one already.")
        else:
            board[row][col] = "X"
            print("You missed my battleship!")
    return False

# Get the player's guess

def Guess(ships):
    row = int(input("Guess Row (1-5): ")) - 1
    col = int(input("Guess Column (1-5): ")) - 1
    # Validate range
    if not (0 <= row <= 4) or not (0 <= col <= 4):
        print("Row and column must be between 1 and 5 (inclusive).")
        return False
    return checkForShip(row, col, ships)

# Initialize the game

board = create_board()
ships = hideShips()

## Game Loop - 5 turns

print("Find all the Battleships!\n")

#print(ships) #cheat code to see ship positions lol

for i in range(0,5,1):
    board_print(board)
    print(f"\nTurn {i+1}\n--------------------")
    if Guess(ships):
        break
    if i == 4:
        print("Game Over! You've used all your turns.")
        
    
