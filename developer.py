from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import webbrowser

class Developer:
    def __init__(self, root):
        self.root = root
        self.width= self.root.winfo_screenwidth()               
        self.height= self.root.winfo_screenheight()               
        self.root.geometry("%dx%d" % (self.width, self.height))
        self.root.title("Facial Recognition System for Attendance Maintenance")
    
        # ---------------- BACKGROUND IMAGE ----------------
        img_top = Image.open("images/devBG.png")
        img_top = img_top.resize((self.width, int(self.height * 0.92)), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=0, width=self.width, height=int(self.height * 0.92))

        # ---------------- TITLE ----------------
        title_lbl = Label(
            self.root,
            text="DEVELOPER INFORMATION",
            font=("times new roman", int(self.height * 0.04), "bold"),
            bg="#7B0000", fg="white"
        )
        title_lbl.place(x=0, y=int(self.height * 0.23), width=self.width, height=int(self.height * 0.052))

        # ---------------- BACK BUTTON ----------------
        def go_back():
            self.root.destroy()

        back_btn_img = Image.open("images/R.png")
        back_btn_img = back_btn_img.resize(
            (int(self.width * 0.032), int(self.height * 0.046)),
            Image.LANCZOS
        )
        self.back_btn_photo = ImageTk.PhotoImage(back_btn_img)
        back_btn = Button(self.root, image=self.back_btn_photo, command=go_back, bd=0, bg="#7B0000", activebackground="#7B0000", cursor="hand2")
        back_btn.place(x=int(self.width * 0.006), y=int(self.height * 0.2325))

        # ---------------- CLICKABLE LINKS ----------------
        link_font = ("times new roman", int(self.height * 0.018), "underline")

        # Emails
        email1 = Label(self.root, text="ar.razaahmed22@gmail.com", fg="white", cursor="hand2",
                    font=link_font, bg="black")
        email1.place(x=int(self.width * 0.11), y=int(self.height * 0.82))
        email1.bind("<Button-1>", lambda e: webbrowser.open("mailto:ar.razaahmed22@gmail.com"))

        email2 = Label(self.root, text="dineshnarwani175@gmail.com", fg="white", cursor="hand2",
                    font=link_font, bg="black")
        email2.place(x=int(self.width * 0.11), y=int(self.height * 0.53))
        email2.bind("<Button-1>", lambda e: webbrowser.open("mailto:dineshnarwani175@gmail.com"))

        email3 = Label(self.root, text="abbas031911@gmail.com", fg="white", cursor="hand2",
                    font=link_font, bg="black")
        email3.place(x=int(self.width * 0.74), y=int(self.height * 0.52))
        email3.bind("<Button-1>", lambda e: webbrowser.open("mailto:abbas031911@gmail.com"))

        email4 = Label(self.root, text="zohaibahmedqadri1452@gmail.com", fg="white", cursor="hand2",
                    font=link_font, bg="black")
        email4.place(x=int(self.width * 0.74), y=int(self.height * 0.81))
        email4.bind("<Button-1>", lambda e: webbrowser.open("mailto:zohaibahmedqadri1452@gmail.com"))

        # LinkedIn
        linkedin1 = Label(self.root, text="LinkedIn - Ahmed", fg="white", cursor="hand2",
                        font=link_font, bg="#1275B1")
        linkedin1.place(x=int(self.width * 0.11), y=int(self.height * 0.76))
        linkedin1.bind("<Button-1>", lambda e: webbrowser.open("https://www.linkedin.com/in/ahmed-raza-193686146/"))

        linkedin2 = Label(self.root, text="LinkedIn - Dinesh", fg="white", cursor="hand2",
                        font=link_font, bg="#1275B1")
        linkedin2.place(x=int(self.width * 0.11), y=int(self.height * 0.46))
        linkedin2.bind("<Button-1>", lambda e: webbrowser.open("https://www.linkedin.com/in/dinesh-kumar17/"))

        linkedin3 = Label(self.root, text="LinkedIn - Abbas", fg="white", cursor="hand2",
                        font=link_font, bg="#1275B1")
        linkedin3.place(x=int(self.width * 0.74), y=int(self.height * 0.46))
        linkedin3.bind("<Button-1>", lambda e: webbrowser.open("https://www.linkedin.com/in/abbas"))

        linkedin4 = Label(self.root, text="LinkedIn - Zohaib", fg="white", cursor="hand2",
                        font=link_font, bg="#1275B1")
        linkedin4.place(x=int(self.width * 0.74), y=int(self.height * 0.75))
        linkedin4.bind("<Button-1>", lambda e: webbrowser.open("https://www.linkedin.com/in/zohaib"))


if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()