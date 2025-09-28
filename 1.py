#canvas
from tkinter import *

root = Tk()
root.title('Canvas')
root.geometry('300x300')

canvas = Canvas(bg='white', width=250, height=250)
canvas.pack(ancho=CENTER, expand=1)

canvas.create_line(0, 0, 250, 250, fill='red', width=5, dash=2)

canvas.create_rectangle(10, 20, 200, 60, fill='#80cbc4', outline='red')

canvas.create_oval(10, 10, 200, 50, fill='blue')

canvas.create_polygon(10, 30, 200, 200, 200, 30, 20, 20)

canvas.create_arc((10, 10), (200, 200), fill='#80cbc4')

canvas.create_text(50, 100, text='Hello')

#python_image = PhotoImage(file='1.png')
#canvas.create_image(10, 10, image=python_image)

def click():
    print(1)
btn = Button(text='CLick', command=click)

canvas.create_window(10, 20, window=btn)


root.mainloop()