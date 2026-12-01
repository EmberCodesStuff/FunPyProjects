# VERY VERY VERY VERY VERY VERY unpolished so donut kill meee

from tkinter import *
window=Tk()
window.title("Calculator")
window.configure(bg = "powderblue")

def add():
   firstNumber_str = firstNumberEntry.get()
   secondNumber_str = secondNumberEntry.get()
   try:
        firstNumber = float(firstNumber_str)
        secondNumber = float(secondNumber_str)
        result = firstNumber + secondNumber
        answer.configure(text=str(result))
   except ValueError:
        answer.configure(text="ERROR!")
   return
   
def subtract():
   firstNumber_str = firstNumberEntry.get()
   secondNumber_str = secondNumberEntry.get()
   try:
        firstNumber = float(firstNumber_str)
        secondNumber = float(secondNumber_str)
        result = firstNumber - secondNumber
        answer.configure(text=str(result))
   except ValueError:
        answer.configure(text="ERROR!")
   return

def multiply():
   firstNumber_str = firstNumberEntry.get()
   secondNumber_str = secondNumberEntry.get()
   try:
        firstNumber = float(firstNumber_str)
        secondNumber = float(secondNumber_str)
        result = firstNumber * secondNumber
        answer.configure(text=str(result))
   except ValueError:
        answer.configure(text="ERROR!")
   return

def divide():
   firstNumber_str = firstNumberEntry.get()
   secondNumber_str = secondNumberEntry.get()
   try:
        firstNumber = float(firstNumber_str)
        secondNumber = float(secondNumber_str)
        if secondNumber == 0:
           answer.configure(text="ERROR!")
           return
        result = firstNumber / secondNumber
        answer.configure(text=str(result))
   except ValueError:
        answer.configure(text="ERROR!")
   return

firstNumberLabel = Label(text = "Enter the first number for the operation:", bg = "steelblue", fg = "white", width = 63)
secondNumberLabel = Label(text = "Enter the second number for the operation:", bg = "steelblue", fg = "white", width = 63)

firstNumberEntry = Entry(bg = "steelblue", fg = "white", width = 74)
secondNumberEntry = Entry(bg = "steelblue", fg = "white", width = 74)

addButton = Button(text = "+",bg = "steelblue", fg = "white", width = 5, command = add)
subButton = Button(text = "-",bg = "steelblue", fg = "white", width = 5, command = subtract)
multiplyButton = Button(text = "x",bg = "steelblue", fg = "white", width = 5, command = multiply)
divideButton = Button(text = "÷",bg = "steelblue", fg = "white", width = 5, command = divide)

answer = Label(bg = "steelblue", fg = "white", width = 63)
#--
firstNumberLabel.grid(column = 0, row = 2)
firstNumberEntry.grid(column = 0, row = 3)

Label(text="",bg="steelblue").grid(column = 3, row = 2) #
Label(text="",bg="steelblue").grid(column = 3, row = 3) #
Label(text="",bg="steelblue").grid(column = 3, row = 4) #
Label(text="",bg="steelblue").grid(column = 3, row = 5) #
# -- 
secondNumberLabel.grid(column = 0, row = 6)
secondNumberEntry.grid(column = 0, row = 7)

Label(text="",bg="steelblue").grid(column = 3, row = 6) #
Label(text="",bg="steelblue").grid(column = 3, row = 7) #
Label(text="",bg="steelblue").grid(column = 3, row = 8) #
#--
answer.grid(column = 0, row = 9)

Label(text="",bg="steelblue").grid(column = 3, row = 9) #
#--
Label(text="",bg="powderblue").grid(column = 4, row = 2) #

addButton.grid(column = 5, row = 4)
subButton.grid(column = 6, row = 4)
multiplyButton.grid(column = 5, row = 5)
divideButton.grid(column = 6, row = 5)

window.geometry("550x178")
window.mainloop()
