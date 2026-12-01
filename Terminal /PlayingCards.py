import random

types = {"Clubs":1,
         "Diamonds":2,
         "Hearts":3,
         "Spades":4}

nums = {"Ace":1,
         "2":2,
         "3":3,
         "4":4,
         "5":5,
         "6":6,
         "7":7,
         "8":8,
         "9":9,
         "10":10,
         "Jester":11,
         "Queen":12,
         "King":13}

def getKey(dict, t_value):
    for key, value in dict.items():
      if value == t_value:
        return key

def drawCard():
   num = random.choice(list(nums.keys()))
   type = random.choice(list(types.keys()))
   card_s = [nums.get(num), types.get(type)]
   card_n = f"{num} of {type}"
   return card_s, card_n
  
def pointsC(u_card, c_card):
    u_card_n = u_card[0]
    u_card_t = u_card[1]
    c_card_n = c_card[0]
    c_card_t = c_card[1]
    up = 0
    cp = 0
    if u_card_n > c_card_n:
        print(f"You have a higher number than the computer ({u_card_n} > {c_card_n})")
        up += 1
    elif u_card_n < c_card_n:
        print(f"You have a lower number than the computer ({u_card_n} < {c_card_n})")
        cp += 1
    else:
        print(f"You both have the same number ({u_card_n} = {c_card_n})")
    
    if u_card_t > c_card_t:
        print(f"You have a higher type than the computer ({getKey(types, u_card_t)} > {getKey(types, c_card_t)})")
        up += 1
    elif u_card_t < c_card_t:
        print(f"You have a lower type than the computer ({getKey(types, u_card_t)} < {getKey(types, c_card_t)})")
        cp += 1
    else:
        print(f"You both have the same type ({getKey(types, u_card_t)} = {getKey(types, c_card_t)})")
    print()
    return up, cp
    
up = 0 
cp = 0
    
while True:
    input("Press enter to draw your card!\n")
    u_card = drawCard()
    u_card_s = u_card[0]
    print(f"You drawed a {u_card[1]}")
    c_card = drawCard()
    c_card_s = c_card[0]
    print(f"The computer drawed a {c_card[1]}")
    print()
    points = pointsC(u_card_s, c_card_s)   
    up += points[0]
    cp += points[1]
    print(f"You have {up} points\nThe computer has {cp} points\n")
    if int(input("Do you want to continue drawing cards?\n1: Yes\n2: No\n")) == 2:
        break
    print()

if up > cp:
    print(f"You have more points than the computer! ({up} > {cp}) You win!")
elif up < cp:
    print(f"You have less points than the computer... ({up} < {cp}) You lose...")
else:
    print(f"You have the same points as the computer. ({up} = {cp}) It is a draw.\n\npsst... we say you win O_o")
    
print("\n"*5)
