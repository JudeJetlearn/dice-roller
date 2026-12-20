from tkinter import *
import random

Screen = Tk()
Screen.title("Dice Roller")
Screen.geometry("350x350")
Screen.config(background = "light grey")

RolledValue = ""

def rollDice():
    RolledValue = random.randint(1,6)

    displayRoll.config(text = f"{RolledValue}")

    if RolledValue == 6:
        displayRoll.config(fg = "red")
    else:
        displayRoll.config(fg = "black")

title = Label(Screen, text = "Roll the Dice!", font = "Arial 20", background = "light grey")
title.place(x = 95 , y = 10)

displayRoll = Label(Screen, text = "-", font = "Arial 75", background = "light grey")
displayRoll.pack(expand=True)

roll = Button(Screen, text = "ROLL", font = "Arial 15", background = "light blue", command = rollDice)
roll.place(x = 140 , y = 275)

Screen.mainloop()