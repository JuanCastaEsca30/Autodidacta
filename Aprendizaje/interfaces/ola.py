from tkinter import *

root = Tk()


operacion = Entry(root, width=40)
operacion.grid(row=0, column=0)

prueba1 = Button(root, text='4')
prueba2 = Button(root, text='4')
prueba3 = Button(root, text='4')
prueba4 = Button(root, text='4')
prueba5 = Button(root, text='4')
prueba6 = Button(root, text='4')

prueba1.grid(row=1, column=0)
prueba2.grid(row=1, column=1)
prueba3.grid(row=1, column=2)
prueba4.grid(row=1, column=0)
prueba5.grid(row=1, column=1)
prueba6.grid(row=1, column=2)

root.mainloop()