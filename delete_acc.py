from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox, Checkbutton
from tkinter import ttk
import datetime

top=Tk()
top.geometry("1500x700")
top.title("close account")

# path=r"C:\Users\HP\Downloads\bbb.jpg"
# img=ImageTk.PhotoImage(Image.open(path))
#
# L1=Label(top,image=img)
# L1.pack()

iggg=r"C:\Users\HP\Downloads\bank.png"
que=ImageTk.PhotoImage(Image.open(iggg))

i3=Label(top,image=que)
i3.place(x=50,y=7)

def close():
    k2=e2.get()
    k3=e3.get()
    k4=e4.get()
    k5=int(e5.get())
    k6=int(e6.get())
    import pymysql as sql
    db=sql.connect(host='localhost', user='root', password='root', db='bank_project')
    cur=db.cursor()
    s="Delete from cust where firstname='%s' and lastname='%s' and PAN='%s' and Aadhar_no='%s' and phone_no='%s'"%(k2,k3,k4,k5,k6)
    result=cur.execute(s)
    if result > 0:
        messagebox.showinfo("Result", "Record delete successfully")
    else:
        messagebox.showinfo("Result", "Record not detected")
    db.commit()
    e2.delete(0, 'end')
    e3.delete(0, 'end')
    e4.delete(0, 'end')
    e5.delete(0, 'end')
    e6.delete(0, 'end')

def back():
    top.destroy()
    import Home_Pge

l=Label(top,text="..Close an Account..",fg='black',font=("Futura 35 bold"))
l.place(x=400,y=10)

l2=Label(top,text="First Name :",fg='black',font=("Futura 25 bold"))
l2.place(x=50,y=150)

e2=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e2.place(x=250,y=150)

l3=Label(top,text="Last Name :",fg='black',font=("Futura 25 bold"))
l3.place(x=50,y=200)

e3=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e3.place(x=250,y=200)

l4=Label(top,text="PAN Card :",fg='black',font=("Futura 25 bold"))
l4.place(x=50,y=250)

e4=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e4.place(x=250,y=250)

l5=Label(top,text="Aadhar No :",fg='black',font=("Futura 25 bold"))
l5.place(x=50,y=300)

e5=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e5.place(x=250,y=300)

l6=Label(top,text="Phone No :",fg='black',font=("Futura 25 bold"))
l6.place(x=50,y=350)

e6=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e6.place(x=250,y=350)

but=Button(top,text="Proceed",font=("Futura 15 bold"),bd=7,command=close)
but.place(x=500,y=450)

r=Button(top,text="Back",font=("Arial 15 bold"),bd=7,command=back)
r.place(x=650,y=450)

top.mainloop()
