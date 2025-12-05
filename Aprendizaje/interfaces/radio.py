from tkinter import *

root = Tk()

r = IntVar()
r.set("1")

frutas = ['Manzana', 'Pera', 'Mango', 'Fresa', 'Platáno', 'Limón']

indice = 0
for fruta in frutas:
    Radiobutton(root, text=fruta, variable=r, value=indice).pack()
    indice+=1


def clic(value):

    myLabel = Label(root, text=value)
    myLabel.pack()

confirmar = Button(root, text='Confirmar selección!', command=lambda :clic(r.get()))
confirmar.pack()


#Radiobutton(root, text='Ola', variable=r, value=1, command=lambda :clic(r.get())).pack()
#Radiobutton(root, text='Ola2', variable=r, value=2, command=lambda :clic(r.get())).pack()



root.mainloop()