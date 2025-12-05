from tkinter import *
from random import randint

root = Tk()
root.config(bg='blue')


def suma():
    myCommand = Label(root, text=randint(0,100)).grid(column=3, row=0)

myLabel1 = Label(root, text='uso de grid')
myLabel2 = Label(root, text='segundo texto de prueba')

myButton = Button(root, text='clicame', command=suma)

myLabel1.grid(row=0, column=0)
myLabel2.grid(row=1, column=1)
myButton.grid(row=2, column=2)

root.mainloop()