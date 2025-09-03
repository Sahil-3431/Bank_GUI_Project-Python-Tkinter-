from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox, Checkbutton
from tkinter import ttk
import datetime

top=Tk()
top.geometry("1500x700")
top.title("update account")

# path=r"C:\Users\HP\Downloads\bbb.jpg"
# img=ImageTk.PhotoImage(Image.open(path))
#
# L1=Label(top,image=img)
# L1.pack()

iggg=r"C:\Users\HP\Downloads\bank.png"
que=ImageTk.PhotoImage(Image.open(iggg))

i3=Label(top,image=que)
i3.place(x=50,y=7)

def change_email():
    k3=e3.get()
    k2=e2.get()
    k6 = int(e6.get())
    import pymysql as sql
    db=sql.connect(host='localhost', user='root', password='root', db='bank_project')
    cur=db.cursor()
    s="update cust set Email='%s' where firstname='%s' and Aadhar_no='%s'"%(k3,k2,k6)
    result=cur.execute(s)
    if result > 0:
        messagebox.showinfo("Result", "Email update successfully")
    else:
        messagebox.showinfo("Result", "Email not Update")
    db.commit()
    e2.delete(0, 'end')
    e3.delete(0, 'end')
    e6.delete(0, 'end')

def change_phone_no():
    k4 = e4.get()
    k2 = e2.get()
    k6 = int(e6.get())
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='root', db='bank_project')
    cur = db.cursor()
    s = "update cust set Phone_no='%s' where firstname='%s' and Aadhar_no='%s'" % (k4,k2,k6)
    result = cur.execute(s)
    if result > 0:
        messagebox.showinfo("Result", "Phone No update successfully")
    else:
        messagebox.showinfo("Result", "Phone No not Update")
    db.commit()
    e2.delete(0, 'end')
    e4.delete(0, 'end')
    e6.delete(0, 'end')

def change_address():
    k5 = e5.get()
    k2 = e2.get()
    k6 = int(e6.get())
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='root', db='bank_project')
    cur = db.cursor()
    s = "update cust set Address='%s' where firstname='%s' and Aadhar_no='%s'" % (k5,k2,k6)
    result = cur.execute(s)
    if result > 0:
        messagebox.showinfo("Result", "Email update successfully")
    else:
        messagebox.showinfo("Result", "Email not Update")
    db.commit()
    e2.delete(0, 'end')
    e5.delete(0, 'end')
    e6.delete(0, 'end')

def back():
    top.destroy()
    import Home_Pge

l=Label(top,text="..Update details in Account..",fg='black',font=("Futura 35 bold"))
l.place(x=370,y=10)

l2=Label(top,text="First Name :",fg='black',font=("Futura 25 bold"))
l2.place(x=50,y=150)

e2=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e2.place(x=250,y=150)

l3=Label(top,text="Email :",fg='black',font=("Futura 25 bold"))
l3.place(x=50,y=300)

e3=Entry(top,fg='violet',font=("Arial 25 bold italic"))
e3.place(x=250,y=300)

l4=Label(top,text="Phone No :",fg='black',font=("Futura 25 bold"))
l4.place(x=50,y=350)

e4=Entry(top,fg='violet',font=("Arial 25 bold italic"))
e4.place(x=250,y=350)

l5=Label(top,text="Address :",fg='black',font=("Futura 25 bold"))
l5.place(x=50,y=400)

e5=Entry(top,fg='violet',font=("Arial 25 bold italic"))
e5.place(x=250,y=400)

l6=Label(top,text="Aadhar No :",fg='black',font=("Futura 25 bold"))
l6.place(x=650,y=150)

e6=Entry(top,fg='violet',font=("Arial 25 bold italic"))
e6.place(x=850,y=150)

b1=Button(top,text="Change Email",font=("Arial 10 bold"),bd=5,command=change_email)
b1.place(x=650,y=300)

b2=Button(top,text="Change Phone No",font=("Arial 10 bold"),bd=5,command=change_phone_no)
b2.place(x=650,y=350)

b3=Button(top,text="Change Address",font=("Arial 10 bold"),bd=5,command=change_address)
b3.place(x=650,y=400)

r=Button(top,text="Back",font=("Arial 10 bold"),bd=7,command=back)
r.place(x=650,y=500)

top.mainloop()
