import tkinter
from tkinter import *
from tkinter import ttk

#El objeto main será llamado "root" con fines de consistencia
root = Tk()
root.config(height=1300, width=700, bg='gray')

#Creando el widget Label
myLabel = Label(root, text='Hola mundo')

myButton = Button(root, text ='Clic')

myButton.config(width=30, height=15, bg='pink')


#Colocando el widget sin un orden asignado
myLabel.pack()
myButton.pack()

myButton.clip
#Haciendo que se ejecute nuestro programa
root.mainloop()
