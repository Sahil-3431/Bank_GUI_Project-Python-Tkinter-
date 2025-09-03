from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox, Checkbutton
from tkinter import ttk
import datetime

top=Tk()
top.geometry("1500x700")
top.title("Search account")

# path=r"C:\Users\HP\Downloads\bbb.jpg"
# img=ImageTk.PhotoImage(Image.open(path))
#
# L1=Label(top,image=img)
# L1.pack()

iggg=r"C:\Users\HP\Downloads\bank.png"
que=ImageTk.PhotoImage(Image.open(iggg))

i3=Label(top,image=que)
i3.place(x=50,y=7)

def show():
    for i in tv.get_children():
        tv.delete(i)
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='root', db='bank_project')
    cur = db.cursor()
    s="select * from cust"
    cur.execute(s)
    result=cur.fetchall()
    for col in result:
        firstname=col[0]
        lastname=col[1]
        father=col[2]
        PAN=col[3]
        Aadhar_no=col[4]
        Phone_no=col[5]
        DOB = col[6]
        Address = col[7]
        pin_code=col[8]
        Acc_type=col[9]
        Date=col[10]
        Email=col[11]
        Edu_lvl=col[12]
        Anu_income=col[13]
        tv.insert("",'end',values=(firstname,lastname,father,PAN,Aadhar_no,Phone_no,DOB,Address,pin_code,Acc_type,Date,Email,Edu_lvl,Anu_income))

def search():
    for i in tv.get_children():
        tv.delete(i)
    r1=e2.get()
    r2=e3.get()
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='root', db='bank_project')
    cur = db.cursor()
    t="select * from cust where firstname='%s' and Aadhar_no='%s'"%(r1,r2)
    cur.execute(t)
    result=cur.fetchall()
    for col in result:
        firstname = col[0]
        lastname = col[1]
        father = col[2]
        PAN = col[3]
        Aadhar_no = col[4]
        Phone_no = col[5]
        DOB = col[6]
        Address = col[7]
        pin_code = col[8]
        Acc_type = col[9]
        Date = col[10]
        Email = col[11]
        Edu_lvl = col[12]
        Anu_income = col[13]
        tv.insert("", 'end', values=(firstname, lastname, father, PAN, Aadhar_no, Phone_no, DOB, Address, pin_code, Acc_type, Date, Email, Edu_lvl,Anu_income))


def back():
    top.destroy()
    import Home_Pge

tv = ttk.Treeview(top)
tv['columns'] = ('Firstname','Lastname','Father','PAN','Aadhar_no','Phone_no','DOB','Address','Pin_code','Acc_type','Date','Email','Edu_lvl','Anu_income')
tv.column('#0', width=0, stretch=NO)
tv.column('Firstname', anchor=CENTER, width=80)
tv.column('Lastname', anchor=CENTER, width=80)
tv.column('Father', anchor=CENTER, width=90)
tv.column('PAN', anchor=CENTER, width=90)
tv.column('Aadhar_no', anchor=CENTER, width=110)
tv.column('Phone_no', anchor=CENTER, width=80)
tv.column('DOB', anchor=CENTER, width=80)
tv.column('Address', anchor=CENTER, width=70)
tv.column('Pin_code', anchor=CENTER, width=70)
tv.column('Acc_type', anchor=CENTER, width=70)
tv.column('Date', anchor=CENTER, width=80)
tv.column('Email', anchor=CENTER, width=110)
tv.column('Edu_lvl', anchor=CENTER, width=110)
tv.column('Anu_income', anchor=CENTER, width=80)

tv.heading('Firstname', text='Firstname', anchor=CENTER)
tv.heading('Lastname', text='Lastname', anchor=CENTER)
tv.heading('Father', text='Father', anchor=CENTER)
tv.heading('PAN', text='PAN', anchor=CENTER)
tv.heading('Aadhar_no', text='Aadhar_no', anchor=CENTER)
tv.heading('Phone_no', text='Phone_no', anchor=CENTER)
tv.heading('DOB', text='DOB', anchor=CENTER)
tv.heading('Address', text='Address', anchor=CENTER)
tv.heading('Pin_code', text='Pin_code', anchor=CENTER)
tv.heading('Acc_type', text='Acc_type', anchor=CENTER)
tv.heading('Date', text='Date', anchor=CENTER)
tv.heading('Email', text='Email', anchor=CENTER)
tv.heading('Edu_lvl', text='Edu_lvl', anchor=CENTER)
tv.heading('Anu_income', text='Anu_income', anchor=CENTER)
tv.place(x=60,y=200)


l=Label(top,text="..Search an Account..",fg='black',font=("Futura 35 bold"))
l.place(x=400,y=10)

l2=Label(top,text="Firstname :",fg='black',font=("Futura 25 bold"))
l2.place(x=300,y=100)

e2=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e2.place(x=500,y=100)

l3=Label(top,text="Aadhar_no :",fg='black',font=("Futura 25 bold"))
l3.place(x=300,y=150)

e3=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e3.place(x=500,y=150)

b3=Button(top,text="Show",font=("Arial 15 bold"),bd=7,command=show)
b3.place(x=500,y=450)

b4=Button(top,text="Back",font=("Arial 15 bold"),bd=7,command=back)
b4.place(x=600,y=450)

b5=Button(top,text="Search",font=("Arial 10 bold"),bd=7,command=search)
b5.place(x=880,y=150)


top.mainloop()



'''import random
def otp():
    tap=f"{random.randint(111111,999999)}"
    return tap

import smtplib as s

server=s.SMTP('smtp.gmail.com',587)
server.starttls()

server.login('sahilsaifi32786@gmail.com','ajxz rogf bpid cczw')

server.sendmail('sahilsaifi32786@gmail.com','sahil321567@gmail.com',"your otp is :",otp())
'''
