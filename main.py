from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
from student import Student
from train import Train
from developer import Developer
from face_recognition import Face_Recognition
from help import Help
from attendance import Attendance


class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.root.geometry("%dx%d" % (self.width, self.height))
        self.root.title("Facial Recognition System Software")

        # call first build
        self.build_ui()

        # fix disappearing issue on drag/resize
        self.root.bind("<Configure>", self.redraw)

    # -------------------------------------------------------------------------------
    # --------------------------BUILD UI METHOD--------------------------------------
    # -------------------------------------------------------------------------------
    def build_ui(self):
        # clear existing widgets before rebuilding
        for widget in self.root.winfo_children():
            widget.destroy()

        # -------------------------------------------------------------------------------
        # --------------------------BACKGROUND IMAGE-------------------------------------
        # -------------------------------------------------------------------------------
        img3 = Image.open(r"images\BG2.png")
        img3 = img3.resize((self.width, self.height - int(self.height * 0.07)))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_label = Label(self.root, image=self.photoimg3)
        bg_label.place(x=0, y=0, width=self.width, height=self.height - int(self.height * 0.07))

        # -------------------------------------------------------------------------------
        # --------------------------COMMON BUTTON SETTINGS-------------------------------
        # -------------------------------------------------------------------------------
        btn_w = int(self.width * 0.065)
        btn_h = int(self.height * 0.115)
        text_w = int(self.width * 0.13)
        text_h = btn_h
        gap_x = int(self.width * 0)
        font_size = int(self.height * 0.018)

        # LEFT COLUMN X positions
        left_img_x = int(self.width * 0.12)
        left_text_x = left_img_x + btn_w + gap_x

        # RIGHT COLUMN X positions
        right_img_x = int(self.width * 0.70)
        right_text_x = right_img_x + btn_w + gap_x

        # Y positions
        y1 = int(self.height * 0.25)
        y2 = int(self.height * 0.405)
        y3 = int(self.height * 0.555)
        y4 = int(self.height * 0.71)

        # -------------------------------------------------------------------------------
        # --------------------------BUTTONS (LEFT COLUMN) -------------------------------
        # -------------------------------------------------------------------------------
        # STUDENT BUTTON
        img4 = Image.open(r"images\StudentDetails.png").resize((btn_w, btn_h))
        self.photoimg4 = ImageTk.PhotoImage(img4)
        Button(self.root, image=self.photoimg4, cursor="hand2", command=self.student_details, bd=0).place(
            x=left_img_x, y=y1, width=btn_w, height=btn_h)
        Button(self.root, text="Student Details", cursor="hand2", command=self.student_details,
               font=("times new roman", font_size, "bold"), bg="#43fef6", fg="#0b2332").place(
            x=left_text_x, y=y1, width=text_w, height=text_h)

        # TRAIN BUTTON
        img8 = Image.open(r"images\TrainData.jpg").resize((btn_w, btn_h))
        self.photoimg8 = ImageTk.PhotoImage(img8)
        Button(self.root, image=self.photoimg8, cursor="hand2", command=self.train_data, bd=0).place(
            x=left_img_x, y=y2, width=btn_w, height=btn_h)
        Button(self.root, text="Train Data", cursor="hand2", command=self.train_data,
               font=("times new roman", font_size, "bold"), bg="#43fef6", fg="#0b2332").place(
            x=left_text_x, y=y2, width=text_w, height=text_h)

        # DETECT FACE BUTTON
        img5 = Image.open(r"images\FaceDetection.png").resize((btn_w, btn_h))
        self.photoimg5 = ImageTk.PhotoImage(img5)
        Button(self.root, image=self.photoimg5, cursor="hand2", command=self.face_recog, bd=0).place(
            x=left_img_x, y=y3, width=btn_w, height=btn_h)
        Button(self.root, text="Face Detector", cursor="hand2", command=self.face_recog,
               font=("times new roman", font_size, "bold"), bg="#43fef6", fg="#0b2332").place(
            x=left_text_x, y=y3, width=text_w, height=text_h)

        # ATTENDANCE BUTTON
        img6 = Image.open(r"images\AttendanceRecord.png").resize((btn_w, btn_h))
        self.photoimg6 = ImageTk.PhotoImage(img6)
        Button(self.root, image=self.photoimg6, cursor="hand2", command=self.attendance, bd=0).place(
            x=left_img_x, y=y4, width=btn_w, height=btn_h)
        Button(self.root, text="Attendance Record", cursor="hand2", command=self.attendance,
               font=("times new roman", font_size, "bold"), bg="#43fef6", fg="#0b2332").place(
            x=left_text_x, y=y4, width=text_w, height=text_h)

        # -------------------------------------------------------------------------------
        # --------------------------BUTTONS (RIGHT COLUMN) ------------------------------
        # -------------------------------------------------------------------------------
        # PHOTOS BUTTON
        img9 = Image.open(r"images\Photos.png").resize((btn_w, btn_h))
        self.photoimg9 = ImageTk.PhotoImage(img9)
        Button(self.root, image=self.photoimg9, cursor="hand2", command=self.open_img, bd=0).place(
            x=right_img_x, y=y1, width=btn_w, height=btn_h)
        Button(self.root, text="Photos", cursor="hand2", command=self.open_img,
               font=("times new roman", font_size, "bold"), bg="#43fef6", fg="#0b2332").place(
            x=right_text_x, y=y1, width=text_w, height=text_h)

        # DEVELOPER BUTTON
        img10 = Image.open(r"images\DeveloperInfo.png").resize((btn_w, btn_h))
        self.photoimg10 = ImageTk.PhotoImage(img10)
        Button(self.root, image=self.photoimg10, cursor="hand2", command=self.developer, bd=0).place(
            x=right_img_x, y=y2, width=btn_w, height=btn_h)
        Button(self.root, text="Developer Info", cursor="hand2", command=self.developer,
               font=("times new roman", font_size, "bold"), bg="#43fef6", fg="#0b2332").place(
            x=right_text_x, y=y2, width=text_w, height=text_h)

        # HELP BUTTON
        img7 = Image.open(r"images\HelpDesk.png").resize((btn_w, btn_h))
        self.photoimg7 = ImageTk.PhotoImage(img7)
        Button(self.root, image=self.photoimg7, cursor="hand2", command=self.help, bd=0).place(
            x=right_img_x, y=y3, width=btn_w, height=btn_h)
        Button(self.root, text="Help Desk", cursor="hand2", command=self.help,
               font=("times new roman", font_size, "bold"), bg="#43fef6", fg="#0b2332").place(
            x=right_text_x, y=y3, width=text_w, height=text_h)

        # EXIT BUTTON
        img11 = Image.open(r"images\LogOut.png").resize((btn_w, btn_h))
        self.photoimg11 = ImageTk.PhotoImage(img11)
        Button(self.root, image=self.photoimg11, cursor="hand2", command=self.iExit, bd=0).place(
            x=right_img_x, y=y4, width=btn_w, height=btn_h)
        Button(self.root, text="Logout", cursor="hand2", command=self.iExit,
               font=("times new roman", font_size, "bold"), bg="#43fef6", fg="#0b2332").place(
            x=right_text_x, y=y4, width=text_w, height=text_h)

    # -------------------------------------------------------------------------------
    # --------------------------REFRESH FUNCTION-------------------------------------
    # -------------------------------------------------------------------------------
    def rerender(self):
        """Rebuild the entire UI without restarting _init_"""
        self.build_ui()

    def redraw(self, event=None):
        """Ensure widgets redraw when window moves/resizes"""
        self.root.update_idletasks()

    # -------------------------------------------------------------------------------
    # --------------------------FUNCTIONS--------------------------------------------
    # -------------------------------------------------------------------------------
    def open_img(self):
        os.startfile("data")

    def iExit(self):
        exit_choice = messagebox.askyesno("Face Recognition", "Do you want to log out?", parent=self.root)
        if exit_choice:
            self.root.destroy()

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_recog(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def developer(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)

    def help(self):
        self.new_window = Toplevel(self.root)
        self.app = Help(self.new_window)

    def attendance(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()