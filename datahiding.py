from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk
import os
from stegano import lsb  # pip install stegano

root = Tk()
root.title("Steganography - Hide a secret text message in an image")
root.geometry("700x500+250+180")
root.resizable(False, False)
root.configure(bg="#2f4155")

def showimage():
    global filename
    filename = filedialog.askopenfilename(
        initialdir=os.getcwd(),
        title="Select Image file",
        filetypes=(
            ("PNG file", "*.png"),
            ("JPG file", "*.jpg"),
            ("All files", "*.*")
        )
    )
    if filename:
        img = Image.open(filename)
        img = ImageTk.PhotoImage(img)
        lbl.configure(image=img, width=250)
        lbl.image = img

def Hide():
    global secret
    message = text1.get(1.0, END).strip()
    if filename and message:
        secret = lsb.hide(filename, message)

def Show():
    if filename:
        clear_message = lsb.reveal(filename)
        text1.delete(1.0, END)
        text1.insert(END, clear_message or "")

def save():
    if 'secret' in globals():
        secret.save("hidden.png")

# icon and logo (ensure files exist)
image_icon = PhotoImage(file="logo.jpg")
root.iconphoto(False, image_icon)
logo_img = PhotoImage(file="logo.png")
Label(root, image=logo_img, bg="#2f4155").place(x=10, y=0)
Label(root, text="CYBER SCIENCE", bg="#2d4155", fg="white", font="arial 25 bold").place(x=100, y=20)

# First frame
f = Frame(root, bd=3, bg="black", width=340, height=280, relief=GROOVE)
f.place(x=10, y=80)
lbl = Label(f, bg="black")
lbl.place(x=40, y=10)

# Second frame (text area)
frame2 = Frame(root, bd=3, bg="white", width=340, height=280, relief=GROOVE)
frame2.place(x=350, y=80)
text1 = Text(frame2, font="robote 20", bg="white", fg="black", relief=GROOVE, wrap=WORD)
text1.place(x=0, y=0, width=320, height=295)
Scrollbar1 = Scrollbar(frame2, command=text1.yview)
Scrollbar1.place(x=320, y=0, height=300)
text1.configure(yscrollcommand=Scrollbar1.set)

# Third frame (open & save)
frame3 = Frame(root, bd=3, bg="#2f4155", width=330, height=100, relief=GROOVE)
frame3.place(x=10, y=370)
Button(frame3, text="Open Image", width=10, height=2, font="arial 14 bold",
       command=showimage).place(x=20, y=30)
Button(frame3, text="Save Image", width=10, height=2, font="arial 14 bold",
       command=save).place(x=180, y=30)
Label(frame3, text="Picture, Image, Photo File", bg="#2f4155", fg="yellow").place(x=20, y=5)

# Fourth frame (hide & show)
frame4 = Frame(root, bd=3, bg="#2f4155", width=330, height=100, relief=GROOVE)
frame4.place(x=360, y=370)
Button(frame4, text="Hide Data", width=10, height=2, font="arial 14 bold",
       command=Hide).place(x=20, y=30)
Button(frame4, text="Show Data", width=10, height=2, font="arial 14 bold",
       command=Show).place(x=180, y=30)
Label(frame4, text="Picture, Image, Photo File", bg="#2f4155", fg="yellow").place(x=20, y=5)

root.mainloop()
