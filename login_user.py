from codecs import backslashreplace_errors
from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox, Checkbutton
from tkinter import ttk
from tkcalendar import Calendar,DateEntry
import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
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


tap=f"{random.randint(111111, 999999)}"

# def generate_otp():
#     import smtplib as s
#     import random
#     E=e1.get()
#     tap=f"{random.randint(111111, 999999)}"
#     server=s.SMTP('smtp.gmail.com',587)
#     server.starttls()
#     server.login('sahilsaifi32786@gmail.com','leqe zffp ujjm sork')
#     server.sendmail('sahilsaifi32786@gmail.com',E,"your otp is :",tap)
def generate_otp():
    # tap=f"{random.randint(111111, 999999)}"
    from_addr="sahilsaifi32786@gmail.com"
    to_addr=e1.get()
    text1=f"{"your otp is :",tap}"
    password='leqe zffp ujjm sork'
    msg=MIMEMultipart()

    msg['from']=from_addr
    msg['To']=to_addr
    msg['Subject']='Text Mail'
    msg.attach(MIMEText(text1,'plain'))

    server=smtplib.SMTP('smtp.gmail.com',587)
    server.starttls()
    server.login('sahilsaifi32786@gmail.com',password)
    server.sendmail(from_addr,to_addr,msg.as_string())
    server.quit()

def ver_otp():
    otp=e2.get()
    if otp==tap:
        messagebox.showinfo("success","Otp validation successful")
        top.destroy()
        import Home_Pge
    else:
        messagebox.showerror("Error","Please enter valid otp")

l=Label(top,text="...LOGIN...",fg='black',font=("Futura 35 bold"))
l.place(x=500,y=10)

l1=Label(top,text="Email :",fg='black',font=("Futura 25 bold"))
l1.place(x=200,y=200)

e1=Entry(top,font=("Futura 25 bold"),fg='blue')
e1.place(x=350,y=200)

l2=Label(top,text="OTP :",fg='black',font=("Futura 25 bold"))
l2.place(x=200,y=300)

e2=Entry(top,font=("Futura 25 bold"),fg='blue')
e2.place(x=350,y=300)

b1=Button(top,text='Generate otp',font=("Futura 15 bold"),command=generate_otp)
b1.place(x=800,y=200)

b2=Button(top,text='Proceed',font=("Futura 15 bold"),bd=7,command=ver_otp)
b2.place(x=600,y=400)
top.mainloop()