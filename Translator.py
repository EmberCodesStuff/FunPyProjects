# Translator

from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES

window = Tk()
translator = Translator()
window.title("Translator")
window.configure(bg = "steelblue")

name_to_code = {LANGUAGES[key].title(): key for key in LANGUAGES}
language_names = list(name_to_code.keys())

def translateText():
        dest_name = languageSelector.get() 
        if dest_name in name_to_code:
                dest_code = name_to_code[dest_name]
        else:
                dest_code = "en"
        translatedText = translator.translate(
        text = prompt.get(),
        src = "en",
        dest = dest_code
        ).text
        translated.delete(0, END)
        translated.insert(END, translatedText)


title = Label(text = "Translator",
              font = ("Helvetica",
                      25,
                      "bold"),
              width = 25,
              bg = "powderblue",
              fg = "steelblue")

promptText = Label(text = "Enter some text to translate:",
                  font = ("Helvetica"),
                  anchor = "w",
                  fg = "powderblue",
                  bg = "steelblue")

prompt = Entry(font = ("Helvetica",
                       20),
               width = 72,
               bg = "powderblue",
               fg = "steelblue")

languageSelector = ttk.Combobox(values = language_names,
                                font = ("Helvetica",
                                        25,
                                        "bold"),
                                width = 30)

translate = Button(text = "Translate",
                   font = ("Helvetica"),
                   width = 100,
                   bg = "powderblue",
                   fg = "steelblue",
                   command = translateText)

translated = Entry(font = ("Helvetica",
                           20),
                   width = 72,
                   bg = "powderblue",
                   fg = "steelblue")

title.pack()

promptText.pack(anchor = "w", pady = 10)
prompt.pack(ipady = 50)

languageSelector.pack(pady = 20)
translate.pack()
translated.pack(ipady = 50, pady = 20)

window.geometry('495x500')
window.mainloop()

