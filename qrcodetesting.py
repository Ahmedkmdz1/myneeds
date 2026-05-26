import cv2
from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
import os
import qrcode
def tall(window):
    window.withdraw()
    root = Toplevel()
    root.geometry('340x420+500+200')
    root.title("Create QR-code")
    def createQR():
        aa = mfileEntry.get()
        if aa == "words" or aa == "links" :
            thenamef = nfileEntry.get()
            words = nameE.get()
            thewords = qrcode.make(words)
            thewords.save(""+ str(thenamef) +".png")
            exit()
        else :
            mfileEntry.delete(0, END)
            theerror = "error,select one[words/links]"
            mfileEntry.insert(0,str(theerror))
    def clear():
        nameE.delete(0, END)
        nfileEntry.delete(0, END)
        mfileEntry.delete(0, END)
    air = Label(root,text="  ",font=("Arial",15))
    air.pack()
    lbl = Label(root,text="QR-Code Creator",font=("Arial",15))
    lbl.pack()
    air = Label(root,text="  ",font=("Arial",15))
    air.pack()
    nfile = Label(root,text="enter name the file",font=("Arial",13))
    nfile.pack()
    air = Label(root,text="  ",font=("Arial",8))
    air.pack()
    nfileEntry = Entry(root,font=(12))
    nfileEntry.pack()
    air = Label(root,text="  ",font=("Arial",8))
    air.pack()
    mfile = Label(root,text="enter mode the file[words/links]",font=("Arial",13))
    mfile.pack()
    air = Label(root,text="  ",font=("Arial",8))
    air.pack()
    mfileEntry = Entry(root,font=(12))
    mfileEntry.pack()
    air = Label(root,text="  ",font=("Arial",8))
    air.pack()
    namel = Label(root,text="the words you want to tansform it to qrcode",font=('Arial',13))
    namel.pack()
    air = Label(root,text="  ",font=("Arial",8))
    air.pack()
    nameE = Entry(root,font=(12))
    nameE.pack()
    air = Label(root,text="  ",font=("Arial",8))
    air.pack()
    btn = Button(root,text="create",fg="white",bg="green",font=("Arial",10),width=35,command=createQR)
    btn.pack()
    btn1 = Button(root,text="clear",fg="white",bg="red",font=("Arial",10),width=35,command=clear)
    btn1.pack()
    root.mainloop()
def Iall():
    loginpage.withdraw()
    window = Toplevel()
    window.geometry('340x440+500+100')
    window.title("Qr-code Reader ")
    def open():
        file = filedialog.askopenfile(mode='r',filetypes=[('Files','*.png')])
        if file:
            filepath = os.path.abspath(file.name)
            ent1.insert(0,str(filepath))
    def scantheqr():
        d = ent1.get()
        res = cv2.QRCodeDetector()
        val , points , s_qr = res.detectAndDecode(cv2.imread(d))
        messagebox.showinfo('Qr-Scan',val)
    text = Label(window,text="QR-SCANNER",fg="white",bg="black")
    text.pack(fill=X)
    global photo
    photo = PhotoImage(file="logo_edited.png")
    showphoto = Label(window,image=photo)
    showphoto.image = photo
    showphoto.place(x=40,y=40,width=230,height=190)
    lbl1 = Label(window,text='QR-code scanner',font=('Tajawal',12))
    lbl1.place(x=100,y=250)
    ent1 = Entry(window,font=('Tajawal',12),width=31)
    ent1.place(x=15,y=290)
    btn = Button(window,text='select image',fg='white',bg='green',width=35,font=('Tajawal',12),command=open)
    btn.place(x=10,y=340)
    btn1 = Button(window,text='Read QR-code',fg='white',bg='red',width=35,font=('Tajawal',12),command=scantheqr)
    btn1.place(x=10,y=383)
    btn2 = Button(window,text="Create QR-code",fg="white",bg="red",width=35,font=("Tajawal",12),command=lambda : tall(window))
    btn2.place(x=10,y=430)
    window.mainloop()
def ifcommand():
    aaa = userentry.get()
    bbb = passentry.get()
    if aaa == "aboubakerkm" and bbb == "yacinkm" :
        Iall()
    else :
        userentry.delete(0, END)
        passentry.delete(0, END)
        TheUserError = "error username"
        userentry.insert(0,str(TheUserError))
        ThePassError = "error password"
        passentry.insert(0,str(ThePassError))
def clear():
    userentry.delete(0, END)
    passentry.delete(0, END)

loginpage = Tk()
loginpage.geometry('310x435+500+100')
loginpage.title("Login page")
#create app
air1 = Label(loginpage,text="     ",font=("Arial",30))
air1.pack()
loginlabel = Label(loginpage,text="Login",font=("Arial",30))
loginlabel.pack()

air2 = Label(loginpage,text="     ",font=("Arial",22))
air2.pack()
userlabel = Label(loginpage,text="Username",font=("Arial",20))
userlabel.pack()
air3 = Label(loginpage,text="     ",font=("Arial",7))
air3.pack()
userentry = Entry(loginpage,font=(10))
userentry.pack()


air4 = Label(loginpage,text="     ",font=("Arial",7))
air4.pack()
passlabel = Label(loginpage,text="Password",font=("Arial",20))
passlabel.pack()
air5 = Label(loginpage,text="     ",font=("Arial",7))
air5.pack()
passentry = Entry(loginpage,font=(10))
passentry.pack()

air6 = Label(loginpage,text="     ",font=("Arial",10))
air6.pack()
thebutton = Button(loginpage,text="Login",width=20,command=ifcommand)
thebutton.pack()


air7 = Label(loginpage,text="     ",font=("Arial",10))
air7.pack()
thebutton = Button(loginpage,text="Clear",width=20,command=clear)
thebutton.pack()
loginpage.mainloop()
