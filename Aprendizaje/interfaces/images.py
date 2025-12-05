from tkinter import *
from PIL import ImageTk, Image
import os

root = Tk()
root.title('Uso de imágenes e iconos')
root.geometry('240x400')
root.iconbitmap('C:/Users/juane/Downloads/rex_logo.ico')


directorio = 'C:/Users/juane/Desktop/Programación/images'
images_raw_list = []

for file in os.walk(directorio):
    images_raw_list.append(file)

prueba = []

#print(images_raw_list[0][2][0])
for img in images_raw_list[0][2]:
    #print(f'{directorio}/{img}')
    arch = ImageTk.PhotoImage(Image.open(f'{directorio}/{img}').resize((225,300), Image.Resampling.LANCZOS))
    prueba.append(arch)



current_photo = Entry(root)
current_photo.grid(row=1, column=0, columnspan=3)
current_photo.insert(END, 0)


temp_img = Label(image=prueba[0])
temp_img.grid(row=0, column=0, columnspan=3)


def siguienteImagen():
    if temp_img:
        temp_img.destroy()

    img_num_next = int(current_photo.get())

    if img_num_next >= 0:
        prev_button.config(state=ACTIVE)

    img_num_next += 1

    if img_num_next >= 11:
        next_button.config(state=DISABLED)


    my_image = Label(image=prueba[img_num_next])
    current_photo.delete(0, END)
    current_photo.insert(0,img_num_next)

    my_image.grid(column=0, row=0, columnspan=3)


def anteriorImagen():

    if temp_img:
        temp_img.destroy()

    img_num = int(current_photo.get())

    if img_num <= 1:
        prev_button.config(state=DISABLED)


    img_num -= 1


    if img_num < 12:
        next_button.config(state=ACTIVE)

    my_image = Label(image=prueba[img_num])

    current_photo.delete(0, END)
    current_photo.insert(0, img_num)

    my_image.grid(column=0, row=0, columnspan=3)



next_button = Button(root, text='->>', command=lambda :siguienteImagen())
prev_button = Button(root, text='<<-', command=lambda :anteriorImagen())
salir = Button(root, text='Salir', command=root.quit, width=20, height=5)


prev_button.grid(row=1, column=0)
salir.grid(row=1, column=1)
next_button.grid(row=1, column=2)

prev_button.config(state=DISABLED)

root.mainloop()