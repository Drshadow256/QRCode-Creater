from tkinter import *
import pyqrcode 
from pyqrcode import QRCode
import random

w = Tk()
w.config(bg='black')

def cr():
    s = str(Enter_Data.get())
    r = random.randint(1, 10)
    crt = QRCode(s)
    crt.png(f'QRCODE{r}.png', scale=8)

Enter_Data = Entry(w,font='calibri 30',bg='red',fg='yellow')
Enter_Data.pack()

Button(w,text='Creat',bg='black',fg='white',font='calibri 20',command=cr).pack()

w.mainloop()
