from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from student import Student
from Extras.Code.Previous_train import Train
from developer import Developer
from time import strftime 
from datetime import datetime
from face_recognition import Face_Recognition
from help import Help
from attendance import Attendance

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.width= self.root.winfo_screenwidth()               
        self.height= self.root.winfo_screenheight()               
        self.root.geometry("%dx%d" % (self.width, self.height))     # Screen Width = 1536 px, Screen Height = 864 px
        self.root.title ("Facial Recognition System Software")

        # -------------------------------------------------------------------------------
        # -------------------------------- IMAGES ---------------------------------------
        # -------------------------------------------------------------------------------
        '''img = Image.open(r"images\face-recognition.png")
        img = img.resize((505,130))
        self.photoimg = ImageTk.PhotoImage(img)
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=505, height=130)

        img1 = Image.open(r"images\smart-attendance.jpg")
        img1 = img1.resize((530,130))
        self.photoimg1 = ImageTk.PhotoImage(img1)
        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=505, y=0, width=530, height=130)

        img2 = Image.open(r"images\2-AI-invades-automobile-industry-in-2019.jpeg")
        img2 = img2.resize((505,130))
        self.photoimg2 = ImageTk.PhotoImage(img2)
        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=1030, y=0, width=505, height=130)'''
        
        '''img = Image.open(r"images\Banner.png")
        img = img.resize((1530,150))
        self.photoimg = ImageTk.PhotoImage(img)
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=1530, height=150)'''

        # -------------------------------------------------------------------------------
        # --------------------------BACKGROUND IMAGE-------------------------------------
        # -------------------------------------------------------------------------------
        img3 = Image.open(r"images\BG2.png")
        img3 = img3.resize((self.width, self.height-64))
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=0, width=self.width, height=self.height-64)

        '''# -------------------------------------------------------------------------------
        # --------------------------BANNER IMAGE-------------------------------------
        # -------------------------------------------------------------------------------
        img = Image.open(r"images\Banner.png")
        img = img.resize((1530,170))
        self.photoimg = ImageTk.PhotoImage(img)
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=1530, height=170)'''


        # -------------------------------------------------------------------------------
        # --------------------------------- TITLE ---------------------------------------
        # -------------------------------------------------------------------------------
        '''title_lbl = Label (bg_img, text="FACIAL RECOGNITION SYSTEM SOFTWARE", font=("times new roman", 35, "bold"), bg="darkblue", fg="white")
        title_lbl.place(x=-2, y=-2, width=1530, height=75)'''
        
        # --------------------------------- Time ----------------------------------------
        
        '''def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text = string)
            lbl.after(1000, time)
            
        lbl = Label(title_lbl, font= ('times new roman', 14, 'bold'), background='darkblue', foreground='lightblue')
        lbl.place(x=10,y=10,width=110,height=50)
        time()'''

        # -------------------------------------------------------------------------------
        # --------------------------BUTTONS (IMAGES) ------------------------------------
        # -------------------------------------------------------------------------------
        
        '''# STUDENT BUTTON
        img4 = Image.open(r"images\StudentDetails.png")
        img4 = img4.resize((220,220))
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1= Button (bg_img, image=self.photoimg4, cursor="hand2",command=self.student_details)
        b1.place(x=200, y=70, width=220, height=220)

        b1_1= Button (bg_img, text="Student Details", cursor="hand2",command=self.student_details, font=("times new roman", 15, "bold"), bg="#01014C", fg="white")
        b1_1.place(x=200, y=270, width=220, height=40)'''
        
        # STUDENT BUTTON
        img4 = Image.open(r"images\StudentDetails.png")
        img4 = img4.resize((100,100))
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1= Button (bg_img, image=self.photoimg4, cursor="hand2",command=self.student_details)
        b1.place(x=190, y=220, width=100, height=100)

        b1_1= Button (bg_img, text="Student Details", cursor="hand2",command=self.student_details, font=("times new roman", 15, "bold"), bg="#43fef6", fg="#0b2332")
        b1_1.place(x=290, y=220, width=200, height=100)
        
        
        '''# TRAIN BUTTON
        img8 = Image.open(r"images\TrainData.jpg")
        img8 = img8.resize((220,220))
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1= Button (bg_img, image=self.photoimg8, cursor="hand2",command=self.train_data)
        b1.place(x=200, y=350, width=220, height=220)

        b1_1= Button (bg_img, text="Train Data", cursor="hand2",command=self.train_data, font=("times new roman", 15, "bold"), bg="#01014C", fg="white")
        b1_1.place(x=200, y=550, width=220, height=40)'''
        
        # TRAIN BUTTON
        img8 = Image.open(r"images\TrainData.jpg")
        img8 = img8.resize((100,100))
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1= Button (bg_img, image=self.photoimg8, cursor="hand2",command=self.train_data)
        b1.place(x=190, y=350, width=100, height=100)

        b1_1= Button (bg_img, text="Train Data", cursor="hand2",command=self.train_data, font=("times new roman", 15, "bold"), bg="#43fef6", fg="#0b2332")
        b1_1.place(x=290, y=350, width=200, height=100)
        
        '''# DETECT FACE BUTTON
        img5 = Image.open(r"images\FaceDetection.png")
        img5 = img5.resize((220,220))
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1= Button (bg_img, image=self.photoimg5, cursor="hand2",command=self.face_recog)
        b1.place(x=500, y=70, width=220, height=220)

        b1_1= Button (bg_img, text="Face Detector", cursor="hand2",command=self.face_recog, font=("times new roman", 15, "bold"), bg="#01014C", fg="white")
        b1_1.place(x=500, y=270, width=220, height=40)'''
        
        # DETECT FACE BUTTON
        img5 = Image.open(r"images\FaceDetection.png")
        img5 = img5.resize((100,100))
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1= Button (bg_img, image=self.photoimg5, cursor="hand2",command=self.face_recog)
        b1.place(x=190, y=480, width=100, height=100)

        b1_1= Button (bg_img, text="Face Detector", cursor="hand2",command=self.face_recog, font=("times new roman", 15, "bold"), bg="#43fef6", fg="#0b2332")
        b1_1.place(x=290, y=480, width=200, height=100)
        
        '''# ATTANDANCE BUTTON
        img6 = Image.open(r"images\AttendanceRecord.png")
        img6 = img6.resize((220,220))
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1= Button (bg_img, image=self.photoimg6, cursor="hand2",command=self.attendance)
        b1.place(x=800, y=70, width=220, height=220)

        b1_1= Button (bg_img, text="Attendance Record", cursor="hand2",command=self.attendance, font=("times new roman", 15, "bold"), bg="#01014C", fg="white")
        b1_1.place(x=800, y=270, width=220, height=40)'''
        
        # ATTANDANCE BUTTON
        img6 = Image.open(r"images\AttendanceRecord.png")
        img6 = img6.resize((100,100))
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1= Button (bg_img, image=self.photoimg6, cursor="hand2",command=self.attendance)
        b1.place(x=190, y=610, width=100, height=100)

        b1_1= Button (bg_img, text="Attendance Record", cursor="hand2",command=self.attendance, font=("times new roman", 15, "bold"), bg="#43fef6", fg="#0b2332")
        b1_1.place(x=290, y=610, width=200, height=100)
        
        '''# PHOTOS BUTTON
        img9 = Image.open(r"images\Photos.png")
        img9 = img9.resize((220,220))
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b1= Button (bg_img, image=self.photoimg9, cursor="hand2",command=self.open_img)
        b1.place(x=500, y=350, width=220, height=220)

        b1_1= Button (bg_img, text="Photos", cursor="hand2",command=self.open_img, font=("times new roman", 15, "bold"), bg="#01014C", fg="white")
        b1_1.place(x=500, y=550, width=220, height=40)'''
        
        # PHOTOS BUTTON
        img9 = Image.open(r"images\Photos.png")
        img9 = img9.resize((100,100))
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b1= Button (bg_img, image=self.photoimg9, cursor="hand2",command=self.open_img)
        b1.place(x=1070, y=220, width=100, height=100)

        b1_1= Button (bg_img, text="Photos", cursor="hand2",command=self.open_img, font=("times new roman", 15, "bold"), bg="#43fef6", fg="#0b2332")
        b1_1.place(x=1170, y=220, width=200, height=100)
        
        '''# DEVELOPER BUTTON
        img10 = Image.open(r"images\DeveloperInfo.png")
        img10 = img10.resize((220,220))
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b1= Button (bg_img, image=self.photoimg10, cursor="hand2",command=self.developer)
        b1.place(x=800, y=350, width=220, height=220)

        b1_1= Button (bg_img, text="Developer Info", cursor="hand2",command=self.developer, font=("times new roman", 15, "bold"), bg="#01014C", fg="white")
        b1_1.place(x=800, y=550, width=220, height=40)'''
        
        # DEVELOPER BUTTON
        img10 = Image.open(r"images\DeveloperInfo.png")
        img10 = img10.resize((100,100))
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b1= Button (bg_img, image=self.photoimg10, cursor="hand2",command=self.developer)
        b1.place(x=1070, y=350, width=100, height=100)

        b1_1= Button (bg_img, text="Developer Info", cursor="hand2",command=self.developer, font=("times new roman", 15, "bold"), bg="#43fef6", fg="#0b2332")
        b1_1.place(x=1170, y=350, width=200, height=100)

        '''# HELP BUTTON
        img7 = Image.open(r"images\HelpDesk.png")
        img7 = img7.resize((220,220))
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b1= Button (bg_img, image=self.photoimg7, cursor="hand2",command=self.help)
        b1.place(x=1100, y=70, width=220, height=220)

        b1_1= Button (bg_img, text="Help Desk", cursor="hand2",command=self.help, font=("times new roman", 15, "bold"), bg="#01014C", fg="white")
        b1_1.place(x=1100, y=270, width=220, height=40)'''
        
        # HELP BUTTON
        img7 = Image.open(r"images\HelpDesk.png")
        img7 = img7.resize((100,100))
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b1= Button (bg_img, image=self.photoimg7, cursor="hand2",command=self.help)
        b1.place(x=1070, y=480, width=100, height=100)

        b1_1= Button (bg_img, text="Help Desk", cursor="hand2",command=self.help, font=("times new roman", 15, "bold"), bg="#43fef6", fg="#0b2332")
        b1_1.place(x=1170, y=480, width=200, height=100)

        '''# EXIT BUTTON
        img11 = Image.open(r"images\LogOut.png")
        img11 = img11.resize((220,220))
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b1= Button (bg_img, image=self.photoimg11, cursor="hand2",command=self.iExit)
        b1.place(x=1100, y=350, width=220, height=220)

        b1_1= Button (bg_img, text="Logout", cursor="hand2",command=self.iExit, font=("times new roman", 15, "bold"), bg="#01014C", fg="white")
        b1_1.place(x=1100, y=550, width=220, height=40)'''
        
        # EXIT BUTTON
        img11 = Image.open(r"images\LogOut.png")
        img11 = img11.resize((100,100))
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b1= Button (bg_img, image=self.photoimg11, cursor="hand2",command=self.iExit)
        b1.place(x=1070, y=610, width=100, height=100)

        b1_1= Button (bg_img, text="Logout", cursor="hand2",command=self.iExit, font=("times new roman", 15, "bold"), bg="#43fef6", fg="#0b2332")
        b1_1.place(x=1170, y=610, width=200, height=100)
        
        

    def open_img(self):
        os.startfile("data")

    def iExit(self):
        self.iExit=messagebox.askyesno("Face Recognition","Do you want Log out?",parent  = self.root)
        if self.iExit > 0:
            self.root.destroy()
        else:
            return
            
            


        # ====================== Function Buttons ============================
    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)


    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)
        
    def face_recog(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_Recognition(self.new_window)
        
    def developer(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)
        
    def help(self):
        self.new_window=Toplevel(self.root)
        self.app=Help(self.new_window)

    def attendance(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)        

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
    