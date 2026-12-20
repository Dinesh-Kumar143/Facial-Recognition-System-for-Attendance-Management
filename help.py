# from tkinter import *
# from tkinter import ttk
# from PIL import Image,ImageTk
# from tkinter import messagebox
# import mysql.connector
# import cv2

# class Help:
#     def __init__(self,root):
#         self.root=root
#         self.width= self.root.winfo_screenwidth()               
#         self.height= self.root.winfo_screenheight()               
#         self.root.geometry("%dx%d" % (self.width, self.height))
#         self.root.title("Face recognition system")

#         title_lbl=Label(self.root,text="HELP DESK",font=("times new roman",35,"bold"),bg="white",fg="blue")
#         title_lbl.place(x=0,y=0,width=1530,height=45)
        
#         # Back Button Functionality
#         def go_back():
#             self.root.destroy()

#         # Back Button
#         back_btn_img = Image.open(r"images\R.png")
#         back_btn_img = back_btn_img.resize((50, 40), Image.LANCZOS)
#         self.back_btn_photo = ImageTk.PhotoImage(back_btn_img)
#         back_btn = Button(self.root, image=self.back_btn_photo, command=go_back, bd=0, bg="white")
#         back_btn.place(x=10, y=2)
        

#         img_top=Image.open(r"images\1_5TRuG7tG0KrZJXKoFtHlSg.jpeg")
#         img_top=img_top.resize((1530,800),Image.LANCZOS)
#         self.photoimg_top=ImageTk.PhotoImage(img_top)

#         f_lbl=Label(self.root,image=self.photoimg_top)
#         f_lbl.place(x=0,y=55,width=1530,height=800)

#         dep_label=Label(f_lbl,text="bscsaiproject@gmail.com",font=("times new roman",13,"bold"),bg="black",fg="white")
#         dep_label.place(x=620,y=220)




# if __name__ == "__main__":
#     root=Tk()
#     obj=Help(root)
#     root.mainloop()

from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import webbrowser
import os


class Help:
    def __init__(self, root):
        self.root = root
        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.root.geometry("%dx%d" % (self.width, self.height))
        self.root.title("Help Desk - Facial Recognition System")

        # ---------------- BACKGROUND ----------------
        bg_img = Image.open(os.path.join("images", "BG2.png"))
        bg_img = bg_img.resize((self.width, self.height), Image.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_img)

        bg_lbl = Label(self.root, image=self.bg_photo)
        bg_lbl.place(x=0, y=0, width=self.width, height=self.height)

        # ---------------- TITLE (Adjusted Lower) ----------------
        title_lbl = Label(
            self.root,
            text="HELP DESK",
            font=("times new roman", int(self.height * 0.04), "bold"),
            bg="#7B0000",
            fg="white"
        )
        title_lbl.place(x=0, y=int(self.height * 0.23), width=self.width, height=int(self.height * 0.052))

        # ---------------- BACK BUTTON ----------------
        def go_back():
            self.root.destroy()

        back_btn_img = Image.open("images/R.png")
        back_btn_img = back_btn_img.resize((int(self.width * 0.032), int(self.height * 0.046)), Image.LANCZOS)
        self.back_btn_photo = ImageTk.PhotoImage(back_btn_img)
        back_btn = Button(self.root, image=self.back_btn_photo, command=go_back, bd=0, bg="#7B0000", activebackground="#7B0000", cursor="hand2")
        back_btn.place(x=int(self.width * 0.006), y=int(self.height * 0.2325))

        # ---------------- SCROLLABLE FRAME (Adjusted Lower) ----------------
        container = Frame(self.root, bg="#0a3d62")
        container.place(
            x=int(self.width * 0.08),
            y=int(self.height * 0.30),   # starts just below title bar
            width=int(self.width * 0.84),
            height=int(self.height * 0.58)   # fits neatly, leaving space at bottom
        )

        canvas = Canvas(container, bg="#0a3d62", highlightthickness=0)
        vsb = Scrollbar(container, orient="vertical", command=canvas.yview)
        hsb = Scrollbar(container, orient="horizontal", command=canvas.xview)
        self.scrollable_frame = Frame(canvas, bg="#0a3d62")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        canvas.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        hsb.pack(side="bottom", fill="x")

        # ---------------- HELP CONTENT ----------------
        self.populate_help_content()

    def populate_help_content(self):
        """Populate the scrollable help section with full guide."""
        frame = self.scrollable_frame

        section_title = Label(frame, text="User Guide - Facial Recognition Attendance System",
                              font=("times new roman", 24, "bold"), bg="#0a3d62", fg="#43fef6")
        section_title.pack(pady=20)

        guide_text = (
            "📌 Step 1: Student Registration (student.py)\n"
            "   → Go to 'Student Details' in the main menu.\n"
            "   → Add new student with ID, Name, Department, and other details.\n"
            "   → Capture dataset images for training.\n\n"

            "📌 Step 2: Training the Model (train.py)\n"
            "   → Once dataset is ready, go to 'Train Data'.\n"
            "   → The system will process images and create a trained model using LBPH algorithm.\n\n"

            "📌 Step 3: Face Recognition & Attendance (face_recognition.py)\n"
            "   → Open 'Face Detector' from main menu.\n"
            "   → System scans faces in real time and marks attendance if recognized.\n"
            "   → Attendance gets automatically stored in database.\n\n"

            "📌 Step 4: Attendance Management (attendance.py)\n"
            "   → Import existing attendance records.\n"
            "   → Export data as CSV for reports.\n"
            "   → Reset or update records if needed.\n\n"

            "📌 Step 5: Developer Info (developer.py)\n"
            "   → Displays details of the developer.\n\n"

            "📌 Step 6: Help Desk (help.py)\n"
            "   → Provides user guide, troubleshooting, and contact info.\n\n"
        )

        guide_lbl = Label(frame, text=guide_text,
                          font=("times new roman", 16), justify=LEFT,
                          bg="#0a3d62", fg="white", anchor="w")
        guide_lbl.pack(padx=20, pady=10, anchor="w")

        # ---------------- TROUBLESHOOTING ----------------
        troubleshoot_title = Label(frame, text="⚠️ Troubleshooting",
                                   font=("times new roman", 20, "bold"),
                                   bg="#0a3d62", fg="#43fef6")
        troubleshoot_title.pack(pady=15, anchor="w", padx=20)

        troubleshoot_text = (
            "1. Camera not detected:\n   → Ensure webcam is connected and drivers are installed.\n\n"
            "2. Faces not recognized:\n   → Train model again with clear face images.\n\n"
            "3. Database connection error:\n   → Check if MySQL server is running.\n\n"
            "4. Attendance not saving:\n   → Verify write permissions for CSV file.\n\n"
        )

        troubleshoot_lbl = Label(frame, text=troubleshoot_text,
                                 font=("times new roman", 15),
                                 justify=LEFT, bg="#0a3d62", fg="white", anchor="w")
        troubleshoot_lbl.pack(padx=20, anchor="w")

        # ---------------- CONTACT ----------------
        contact_title = Label(frame, text="📧 Contact",
                              font=("times new roman", 20, "bold"),
                              bg="#0a3d62", fg="#43fef6")
        contact_title.pack(pady=15, anchor="w", padx=20)

        email_lbl = Label(frame, text="bscsaiproject@gmail.com",
                          fg="white", cursor="hand2",
                          font=("times new roman", 15, "underline"),
                          bg="#0a3d62")
        email_lbl.pack(anchor="w", padx=40)
        email_lbl.bind("<Button-1>", lambda e: webbrowser.open("mailto:bscsaiproject@gmail.com"))

        github_lbl = Label(frame, text="GitHub Repository",
                           fg="white", cursor="hand2",
                           font=("times new roman", 15, "underline"),
                           bg="#0a3d62")
        github_lbl.pack(anchor="w", padx=40)
        github_lbl.bind("<Button-1>", lambda e: webbrowser.open("https://github.com/araza2003"))


if __name__ == "__main__":
    root = Tk()
    obj = Help(root)
    root.mainloop()

