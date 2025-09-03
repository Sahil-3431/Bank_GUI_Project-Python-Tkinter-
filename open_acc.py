from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox, Checkbutton
from tkinter import ttk
from tkcalendar import Calendar,DateEntry
import datetime
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import random
top=Tk()
top.geometry("1500x700")
top.title("open a account")

# path=r"C:\Users\HP\Downloads\bbb.jpg"
# img=ImageTk.PhotoImage(Image.open(path))
#
# L1=Label(top,image=img)
# L1.pack()

iggg=r"C:\Users\HP\Downloads\bank.png"
que=ImageTk.PhotoImage(Image.open(iggg))

i3=Label(top,image=que)
i3.place(x=50,y=7)

ACC=f"{random.randint(1111111111, 9999999999)}"
CIF=f"{random.randint(111111, 999999)}"


'''
Dear Sir/Madam,
Welcome to National Bank – we’re delighted to have you as a part of our banking family!

Your new account has been successfully opened, and we’re excited to support you on your financial journey. Here are your account details:

Account Number: []
Customer ID: [] 

Enjoy secure, 24/7 banking
Receive instant alerts and account updates
Use our ATMs and other convenient banking services
If you have any questions or need help,
our customer support team is always here for you. Call us at 1800343321 or email nationalbank@supprt.in.
Thank you for choosing National bank. We look forward to serving you.

Thanking you.
'''


def insert():
    k2=e2.get()
    k3=e3.get()
    k4=e4.get()
    k5=e5.get()
    k6=int(e6.get())
    k7=int(e7.get())
    k8=e8.get_date()
    k9=e9.get()
    k10=int(e10.get())
    k11=v1.get()
    k12=e12.get()
    k13=e13.get()
    k14=v2.get()
    k15=int(e15.get())
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='root', db='bank_project')
    cur = db.cursor()
    t = "insert into cust values('%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12,k13,k14,k15)
    result = cur.execute(t)
    if result > 0:
        messagebox.showinfo("Result", "Record insert successfully")
        from_addr = "sahilsaifi32786@gmail.com"
        to_addr = e13.get()
        text1 = ("Dear Sir/Madam,\n"
                "Welcome to National Bank–we’re delighted to have you as a part of our banking family!\n"
                "Your new account has been successfully opened, and we’re excited to support you on your financial journey. Here are your account details:\n\n"
                f"{"Account Number :",ACC}\n"
                f"{"Customer ID :",CIF}\n\n"
                "Enjoy secure, 24/7 banking\n"
                "Receive instant alerts and account updates\n"
                "Use our ATMs and other convenient banking services\n"
                "If you have any questions or need help,our customer support team is always here for you.\n\n"
                "Call us at 1800343321 or email nationalbank@supprt.in.\n"
                "Thank you for choosing National bank. We look forward to serving you.\n"
                "Thanking you.")
        password = 'leqe zffp ujjm sork'
        msg = MIMEMultipart()

        msg['from'] = from_addr
        msg['To'] = to_addr
        msg['Subject'] = 'Welcome to National Bank–Your New Account is Now Active!'
        msg.attach(MIMEText(text1, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login('sahilsaifi32786@gmail.com', password)
        server.sendmail(from_addr, to_addr, msg.as_string())
        server.quit()
    else:
        messagebox.showinfo("Result", "Record not inserted")
    db.commit()
    e2.delete(0, 'end')
    e3.delete(0, 'end')
    e4.delete(0, 'end')
    e5.delete(0, 'end')
    e6.delete(0, 'end')
    e7.delete(0, 'end')
    e8.delete(0, 'end')
    e9.delete(0, 'end')
    e10.delete(0, 'end')
    e12.delete(0, 'end')
    e13.delete(0, 'end')
    e15.delete(0,'end')

def back():
    top.destroy()
    import Home_Pge

v1=StringVar()
v2=StringVar()

# def email_send():
#     import smtplib as s
#     E=e13.get()
#
#     server = s.SMTP('smtp.gmail.com', 587)
#     server.starttls()
#
#     server.login('sahilsaifi32786@gmail.com', 'ajxz rogf bpid cczw')
#
#     server.sendmail('sahilsaifi32786@gmail.com', E, "Thank you for choosing our bank.")

l=Label(top,text="..Open a New Account..",fg='black',font=("Futura 35 bold"))
l.place(x=400,y=10)

l2=Label(top,text="First Name :",fg='black',font=("Futura 25 bold"))
l2.place(x=50,y=150)

e2=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e2.place(x=250,y=150)

l3=Label(top,text="Last Name :",fg='black',font=("Futura 25 bold"))
l3.place(x=50,y=200)

e3=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e3.place(x=250,y=200)

l4=Label(top,text="Father's :",fg='black',font=("Futura 25 bold"))
l4.place(x=50,y=250)

e4=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e4.place(x=250,y=250)

l5=Label(top,text="PAN Card :",fg='black',font=("Futura 25 bold"))
l5.place(x=50,y=300)

e5=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e5.place(x=250,y=300)

l6=Label(top,text="Aadhar No :",fg='black',font=("Futura 25 bold"))
l6.place(x=50,y=350)

e6=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e6.place(x=250,y=350)

l7=Label(top,text="Phone No :",fg='black',font=("Futura 25 bold"))
l7.place(x=50,y=400)

e7=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e7.place(x=250,y=400)

l8=Label(top,text="DOB :",fg='black',font=("Futura 25 bold"))
l8.place(x=50,y=450)

e8=DateEntry(top,width=20,height=20,fg="blue",font=('Arial 12 bold'),year=2020)
e8.place(x=250,y=450)

l9=Label(top,text="Address :",fg='black',font=("Futura 25 bold"))
l9.place(x=50,y=500)

e9=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e9.place(x=250,y=500)

l10=Label(top,text="Pin Code :",fg='black',font=("Futura 25 bold"))
l10.place(x=650,y=150)

e10=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e10.place(x=850,y=150)

l11=Label(top,text="Acc Type :",fg='black',font=("Futura 25 bold"))
l11.place(x=650,y=200)

options = ["--Select--","Savings","Current","Salary","PF"]
d=ttk.Combobox(top,values=options,textvariable=v1,font=("Futura 23 bold"))
d.place(x=850,y=200)
d.current(0)

l12=Label(top,text="Date :",fg='black',font=("Futura 25 bold"))
l12.place(x=650,y=250)

e12=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e12.place(x=850,y=250)

l13=Label(top,text="Email :",fg='black',font=("Futura 25 bold"))
l13.place(x=650,y=300)

e13=Entry(top,fg='blue',font=("Arial 25 bold italic"))
e13.place(x=850,y=300)

l14=Label(top,text="Edu Lvl :",fg='black',font=("Futura 25 bold"))
l14.place(x=650,y=350)

options = ["--Select--","High School or Below","Undergraduate","Postgraduate"]
d2=ttk.Combobox(top,values=options,textvariable=v2,font=("Futura 23 bold"))
d2.place(x=850,y=350)
d2.current(0)

l15=Label(top,text="An Income :",fg='black',font=("Futura 25 bold"))
l15.place(x=650,y=400)

e15=Entry(top,font=("Arial 25 bold italic"),fg='blue')
e15.place(x=850,y=400)

but=Button(top,text="Proceed",font=("Arial 15 bold"),bd=7,command=insert)
but.place(x=700,y=500)
#
# but2=Button(top,text="Send",font=("Arial 10 bold"),command=email_send)
# but2.place(x=1220,y=300)

r=Button(top,text="Back",font=("Arial 15 bold"),bd=7,command=back)
r.place(x=850,y=500)

top.mainloop()




