# VERY unpolished, make sure to fullscreen

import pyjokes
import requests

from tkinter import *
from tkinter import ttk

window = Tk()
window.title("Jokes and Facts!")
window.configure(bg = "snow")

def fact():
    data = requests.get("https://uselessfacts.jsph.pl/random.json").json()
    Ftext = data.get("text")

    jokeOrFact.configure(text = Ftext)

def joke():
    Jtext = pyjokes.get_joke()
    
    jokeOrFact.configure(text = Jtext)
        
title = Label(text = "Jokes and Facts!",
              font = ("Helvetica",
                      25,
                      "bold"),
              width = 25,
              bg = "orange",
              fg = "snow")

jokesB = Button(text = "Joke",
                font = ("Helvetica"),
                width = 60,
                bg = "orange",
                fg = "snow",
                command = joke)

factsB = Button(text = "Fact",
                font = ("Helvetica"),
                width = 60,
                bg = "orange",
                fg = "snow",
                command = fact)

jokeOrFact = Label(font = ("Helvetica",
                            14),
                    width = 100,
                    height = 30,
                    fg = "orange",
                    bg = "snow")

title.pack()

jokesB.pack(pady = 20)
factsB.pack()

jokeOrFact.pack(pady = 30)

window.geometry('495x535')
window.mainloop()

''' Awesome!! You have done a great job'''
