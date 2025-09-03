from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox, Checkbutton
from tkinter import ttk
import datetime

top=Tk()
top.geometry("1500x700")
top.title("NATIONAL BANK")
# top.iconbitmap(r"C:\Users\HP\Downloads\7.png")

# path=r"C:\Users\HP\Downloads\bbb.jpg"
# img=ImageTk.PhotoImage(Image.open(path))

# L1=Label(top,image=img)
# L1.pack()

iggg=r"C:\Users\HP\Downloads\bank.png"
que=ImageTk.PhotoImage(Image.open(iggg))

i3=Label(top,image=que)
i3.place(x=50,y=7)

def create():
    top.destroy()
    import open_acc
def delete():
    top.destroy()
    import delete_acc
def update():
    top.destroy()
    import update_acc
def search():
    top.destroy()
    import search_acc
def exit():
    top.destroy()

l=Label(top,text="NATIONAL BANK",fg='black',font=("Futura 35 bold"))
l.place(x=450,y=20)

l2=Label(top,text="Bank Details:",fg='black',bg='grey',font=("Futura 20 bold"))
l2.place(x=0,y=200)

l3=Label(top,text="Branch Name : Mumbai \n"
                  "  IFSC Code : NATL000001 \n"
                  "   Branch Pin Code : 400001 \n"
                  "                   Customer Care(Toll Free) : 18001800",fg='black',font=("Futura 20 bold"))
l3.place(x=0,y=250)

l4=Label(top,text="Services:",fg='black',bg='grey',font=("Futura 20 bold"))
l4.place(x=0,y=400)

b=Button(top,text="Create Account",font=("Arial 20 bold"),bd=8,command=create)
b.place(x=200,y=450)

b2=Button(top,text="Delete Account",font=("Arial 20 bold"),bd=8,command=delete)
b2.place(x=200,y=540)

b3=Button(top,text="Search Account",font=("Arial 20 bold"),bd=8,command=search)
b3.place(x=460,y=450)

b4=Button(top,text="Update Account",font=("Arial 20 bold"),bd=8,command=update)
b4.place(x=460,y=540)

b5=Button(top,text="Exit",font=("Arial 20 bold italic"),bd=8,command=exit)
b5.place(x=750,y=540)
top.mainloop()
