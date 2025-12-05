from tkinter import *
from random import randint

root = Tk()

def myClick():
    num1 = int(myInput.get())
    num2 = randint(0, 100)
    resultado = num2 + num1
    myAnswer = Label(root, text=resultado)
    myAnswer.pack()

myInput = Entry(root, width=100, fg="#ffffff", bg='#000000', border=1)
myInput.pack()

myButton = Button(root, text='clicame', command=myClick)
myButton.pack()



root.mainloop()