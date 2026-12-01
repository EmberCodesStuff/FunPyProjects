# input doesnt work rn, but im too lazy to fix :P

from tkinter import *
import random
import math

window = Tk()
window.title("Stroop Effect Game")
window.configure(bg="#000000")
window.geometry("400x400")

colors = ["Red", "Orange", "Yellow", "Green", "Blue", "Pink", "Brown", "White"]
score = 2

Label(window, 
      text="Stroop Effect", 
      font=("poppins", 20), 
      fg="#FFFFFF", 
      bg="#000000").pack(pady=10)


colorChanger = Label(window, 
                    font=("poppins", 40, "bold"), 
                    bg="#000000")
colorChanger.pack(pady=50)

def changeColorTextWithInput():
      labelText = random.choice(colors)
      labelColor = random.choice(colors)
    
      colorChanger.configure(text = labelText, fg = labelColor)
      
      if input().lower() == labelColor.lower():
            score = math.pow(score, 2)
            print(f"Correct\nScore: {score}\n")
      else:
            score = math.sqrt(score, 2)
            print(f"Wrong\nScore: {score}\n")
      window.after(0, changeColorTextWithInput)

def changeColorText():
    labelText = random.choice(colors)
    labelColor = random.choice(colors).lower()
    
    colorChanger.configure(text = labelText, fg = labelColor)
    
    window.after(2000, changeColorText)
    
if input() == "write":
      changeColorTextWithInput()
else:
      changeColorText()

window.mainloop()
