from tkinter import *
from PIL import ImageTk, Image

root = Tk()
root.title('Frames')

frame = LabelFrame(root, text='This is my frame', padx=5, pady=5)
frame.pack(padx=10, pady=10)

buron = Button(frame, text='clic', command=root.quit)
buron.pack()



root.mainloop()