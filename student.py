from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2

class Student:
    def __init__(self, root):
        self.root = root
        self.width= self.root.winfo_screenwidth()               
        self.height= self.root.winfo_screenheight()               
        self.root.geometry("%dx%d" % (self.width, self.height))
        self.root.title("face Recognition System")
         
        #=====================varibles=================
        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar() 
        self.var_semester=StringVar()
        self.var_std_id=StringVar() 
        # self.var_std_id=int() 
        # self.var_std_id="" 
        self.var_std_name=StringVar()
        self.var_div=StringVar()
        self.var_roll=StringVar()
        self.var_gender=StringVar()
        self.var_dob=StringVar()
        self.var_email=StringVar()
        self.var_phone=StringVar()
        self.var_address=StringVar()
        self.var_teacher=StringVar()
        self.var_radio1 = StringVar()     
        
        self.Db_pass = 'Ar12345#'

        # -------------------------------------------------------------------------------
        # --------------------------BACKGROUND IMAGE-------------------------------------
        # -------------------------------------------------------------------------------
        img3 = Image.open(r"images\BG2.png")
        img3 = img3.resize((self.width, self.height - int(self.height * 0.08)))  # relative scaling (~800px at 864)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=0, width=self.width, height=self.height - int(self.height * 0.08))

        # -------------------------------------------------------------------------------
        # --------------------------------- TITLE ---------------------------------------
        # -------------------------------------------------------------------------------
        title_h = int(self.height * 0.05)   # ~45px at 864 height
        title_y = int(self.height * 0.24)   # ~210px at 864 height

        title_lbl = Label(
            self.root,
            text="STUDENT DATA MANAGEMENT",
            font=("times new roman", int(self.height * 0.04), "bold"),  # ~35px at 864 height
            bg="#7B0000", fg="white"
        )
        title_lbl.place(x=0, y=title_y, width=self.width, height=title_h)

        # Back Button Functionality
        def go_back():
            self.root.destroy()

        # Back Button
        back_btn_w = int(self.width * 0.033)   # ~50px at 1536 width
        back_btn_h = int(self.height * 0.046)  # ~40px at 864 height
        back_btn_x = int(self.width * 0.007)   # ~10px at 1536 width
        back_btn_y = title_y + int(self.height * 0.004)  # ~213px at 864 height

        back_btn_img = Image.open(r"images\R.png")
        back_btn_img = back_btn_img.resize((back_btn_w, back_btn_h), Image.LANCZOS)
        self.back_btn_photo = ImageTk.PhotoImage(back_btn_img)
        back_btn = Button(self.root, image=self.back_btn_photo, command=go_back, bd=0, bg="#7B0000", activebackground="#7B0000", cursor="hand2")
        back_btn.place(x=back_btn_x, y=back_btn_y)

        # Main Frame
        main_frame_h = int(self.height * 0.52)   # ~450px at 864 height
        main_frame_y = title_y + title_h + int(self.height * 0.0)  # ~280px at 864 height

        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=0, y=main_frame_y, width=self.width, height=main_frame_h)


        # -------------------------------------------------------------------------------
        # ----------------------------- LEFT LABEL FRAME --------------------------------
        # -------------------------------------------------------------------------------
        left_frame_w = int(self.width * 0.49)   # ~750px at 1536 width
        left_frame_h = int(self.height * 0.5)   # ~430px at 864 height

        Left_frame = LabelFrame(
            main_frame,
            bd=2, bg="white", relief=RIDGE,
            text="Student Details",
            font=("times new roman", int(self.height * 0.015), "bold")  # ~13px
        )
        Left_frame.place(x=int(self.width * 0.006), y=0, width=left_frame_w, height=left_frame_h)

        # ----------------------------- CURRENT COURSE --------------------------------
        current_course_frame = LabelFrame(
            Left_frame,
            bd=2, bg="white", relief=RIDGE,
            text="Course Information",
            font=("times new roman", int(self.height * 0.015), "bold")  # ~13px
        )
        current_course_frame.place(x=int(self.width * 0.003), y=0,
                                width=left_frame_w - int(self.width * 0.025),
                                height=int(self.height * 0.105))  # ~90px

        # ----------------------------- DEPARTMENT --------------------------------
        label_font = ("times new roman", int(self.height * 0.013), "bold")  # ~11px
        combo_width = int(self.width * 0.01)   # ~15 at 1536 width

        dep_label = Label(current_course_frame, text="Department", font=label_font, bg="white")
        dep_label.grid(row=0, column=0, padx=int(self.width * 0.007), sticky=W)

        dep_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_dep,
            font=label_font,
            state="readonly",
            width=combo_width
        )
        dep_combo["values"] = ("Select Department", "Computer", "Civil", "Mechanical", "Pharmacy", "Microbiology", "School Of Law")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=int(self.width * 0.002), pady=int(self.height * 0.006), sticky=W)

        # ----------------------------- COURSE --------------------------------
        course_label = Label(current_course_frame, text="Course", font=label_font, bg="white")
        course_label.grid(row=0, column=2, padx=int(self.width * 0.007), sticky=W)

        course_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_course,
            font=label_font,
            state="readonly",
            width=combo_width
        )
        course_combo["values"] = ("Select Course", "CS", "SE", "AI", "CYBER SECURITY", "NETWORKING")
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=int(self.width * 0.002), pady=int(self.height * 0.006), sticky=W)

        # ----------------------------- YEAR ------------------------------
        year_label = Label(current_course_frame, text="Year", font=label_font, bg="white")
        year_label.grid(row=1, column=0, padx=int(self.width * 0.007), sticky=W)

        year_entry = ttk.Entry(current_course_frame, textvariable=self.var_year, width=int(combo_width * 1.3), font=label_font)
        year_entry.grid(row=1, column=1, padx=int(self.width * 0.002), pady=int(self.height * 0.006), sticky=W)

        # ----------------------------- SEMESTER ------------------------------
        semester_label = Label(current_course_frame, text="Semester", font=label_font, bg="white")
        semester_label.grid(row=1, column=2, padx=int(self.width * 0.007), sticky=W)

        semester_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_semester,
            font=label_font,
            state="readonly",
            width=combo_width
        )
        semester_combo["values"] = (
            "Select Semester",
            "Semester-1", "Semester-2", "Semester-3", "Semester-4",
            "Semester-5", "Semester-6", "Semester-7", "Semester-8"
        )
        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=int(self.width * 0.002), pady=int(self.height * 0.006), sticky=W)


        # ----------------------- CLASS STUDENT INFORMATION -----------------------------
        # -------------------------------------------------------------------------------
        class_frame_y = int(self.height * 0.116)   # ~100px at 864
        class_frame_h = int(self.height * 0.347)   # ~300px at 864

        class_student_frame = LabelFrame(
            Left_frame,
            bd=2, bg="white", relief=RIDGE,
            text="Student Information",
            font=("times new roman", int(self.height * 0.015), "bold")  # ~13px
        )
        class_student_frame.place(
            x=int(self.width * 0.003),
            y=class_frame_y,
            width=left_frame_w - int(self.width * 0.025),
            height=class_frame_h
        )

        # Common font + entry widths
        label_font = ("times new roman", int(self.height * 0.013), "bold")  # ~11px
        entry_w = int(self.width * 0.013)   # ~20 at 1536
        combo_w = int(self.width * 0.0085)  # ~13 at 1536

        # ------------------------------- STUDENT ID ------------------------------------
        studentId_label = Label(class_student_frame, text="StudentID:", font=label_font, bg="white")
        studentId_label.grid(row=0, column=0, padx=int(self.width * 0.003), sticky=W)

        studentID_entry = ttk.Entry(class_student_frame, textvariable=self.var_std_id, width=entry_w, font=label_font)
        studentID_entry.grid(row=0, column=1, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)

        # ------------------------------- STUDENT NAME ----------------------------------
        studentName_label = Label(class_student_frame, text="Student Name:", font=label_font, bg="white")
        studentName_label.grid(row=0, column=2, padx=int(self.width * 0.003), sticky=W)

        studentName_entry = ttk.Entry(class_student_frame, textvariable=self.var_std_name, width=entry_w, font=label_font)
        studentName_entry.grid(row=0, column=3, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)

        # ------------------------------- CLASS DIVISION --------------------------------
        class_div_label = Label(class_student_frame, text="Class Division:", font=label_font, bg="white")
        class_div_label.grid(row=1, column=0, padx=int(self.width * 0.003), sticky=W)

        div_combo = ttk.Combobox(class_student_frame, textvariable=self.var_div, font=label_font, state="readonly", width=combo_w)
        div_combo["values"] = ("A", "B", "C")
        div_combo.current(0)
        div_combo.grid(row=1, column=1, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)

        # ---------------------------------- ROLL NO ----------------------------------
        roll_no_label = Label(class_student_frame, text="Roll No:", font=label_font, bg="white")
        roll_no_label.grid(row=1, column=2, padx=int(self.width * 0.003), sticky=W)

        roll_no_entry = ttk.Entry(class_student_frame, textvariable=self.var_roll, width=entry_w, font=label_font)
        roll_no_entry.grid(row=1, column=3, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)

        # --------------------------------- GENDER --------------------------------------
        gender_label = Label(class_student_frame, text="Gender:", font=label_font, bg="white")
        gender_label.grid(row=2, column=0, padx=int(self.width * 0.003), sticky=W)

        gender_combo = ttk.Combobox(class_student_frame, textvariable=self.var_gender, font=label_font, state="readonly", width=combo_w)
        gender_combo["values"] = ("Male", "Female", "Other")
        gender_combo.current(0)
        gender_combo.grid(row=2, column=1, padx=int(self.width * 0.002), pady=int(self.height * 0.006), sticky=W)

        # ------------------------------------ DOB ------------------------------------
        dob_label = Label(class_student_frame, text="DOB:", font=label_font, bg="white")
        dob_label.grid(row=2, column=2, padx=int(self.width * 0.003), sticky=W)

        dob_entry = ttk.Entry(class_student_frame, textvariable=self.var_dob, width=entry_w, font=label_font)
        dob_entry.grid(row=2, column=3, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)

        # ----------------------------------- EMAIL ------------------------------------
        email_label = Label(class_student_frame, text="Email:", font=label_font, bg="white")
        email_label.grid(row=3, column=0, padx=int(self.width * 0.003), sticky=W)

        email_entry = ttk.Entry(class_student_frame, textvariable=self.var_email, width=entry_w, font=label_font)
        email_entry.grid(row=3, column=1, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)

        # --------------------------------- PHONE NO --------------------------------------
        phone_label = Label(class_student_frame, text="Phone No:", font=label_font, bg="white")
        phone_label.grid(row=3, column=2, padx=int(self.width * 0.003), sticky=W)

        phone_entry = ttk.Entry(class_student_frame, textvariable=self.var_phone, width=entry_w, font=label_font)
        phone_entry.grid(row=3, column=3, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)

        # ----------------------------------- ADDRESS ------------------------------------
        address_label = Label(class_student_frame, text="Address", font=label_font, bg="white")
        address_label.grid(row=4, column=0, padx=int(self.width * 0.003), sticky=W)

        address_entry = ttk.Entry(class_student_frame, textvariable=self.var_address, width=entry_w, font=label_font)
        address_entry.grid(row=4, column=1, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)

        # --------------------------------- TEACHER --------------------------------------
        teacher_label = Label(class_student_frame, text="Teacher:", font=label_font, bg="white")
        teacher_label.grid(row=4, column=2, padx=int(self.width * 0.003), sticky=W)

        teacher_entry = ttk.Entry(class_student_frame, textvariable=self.var_teacher, width=entry_w, font=label_font)
        teacher_entry.grid(row=4, column=3, padx=int(self.width * 0.003), pady=int(self.height * 0.006), sticky=W)


        # -------------------------------------------------------------------------------
        # -------------------------------- RADIO BUTTONS --------------------------------
        # -------------------------------------------------------------------------------
        self.var_radio1 = StringVar()

        radio_font = ("times new roman", int(self.height * 0.013), "bold")  # ~11px at 864 height

        radiobtn1 = ttk.Radiobutton(
            class_student_frame,
            variable=self.var_radio1,
            text="Take photo sample",
            value="yes",
            cursor= "hand2"
        )
        radiobtn1.grid(row=6, column=0, padx=int(self.width * 0.005), pady=int(self.height * 0.005))

        radiobtn2 = ttk.Radiobutton(
            class_student_frame,
            variable=self.var_radio1,
            text="NO photo sample",
            value="no",
            cursor= "hand2"
        )
        radiobtn2.grid(row=6, column=1, padx=int(self.width * 0.005), pady=int(self.height * 0.005))

        # ------------------------------ BUTTON FRAME -----------------------------------
        btn_frame_h = int(self.height * 0.046)   # ~40px at 864 height
        btn_frame_w = int(self.width * 0.49)     # ~750px at 1536 width
        btn_frame_y = int(self.height * 0.23)    # ~200px at 864 height

        btn_frame = Frame(class_student_frame, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=btn_frame_y, width=btn_frame_w, height=btn_frame_h)

        btn_w = int(self.width * 0.011)   # width scaling (~17–20 at 1536 width)

        save_btn = Button(btn_frame, text="Save", command=self.add_data,
            width=btn_w, font=radio_font, bg="#1b5e20", fg="white", cursor="hand2")
        save_btn.grid(row=0, column=0, padx=int(self.width * 0.003))

        update_btn = Button(btn_frame, text="Update", command=self.update_data,
            width=btn_w+3, font=radio_font, bg="#0d47a1", fg="white", cursor="hand2")
        update_btn.grid(row=0, column=1, padx=int(self.width * 0.003))

        delete_btn = Button(btn_frame, text="Delete", command=self.delete_data,
            width=btn_w+3, font=radio_font, bg="#b71c1c", fg="white", cursor="hand2")
        delete_btn.grid(row=0, column=2, padx=int(self.width * 0.003))

        reset_btn = Button(btn_frame, text="Reset", command=self.reset_data,
            width=btn_w+3, font=radio_font, bg="#e65100", fg="white", cursor="hand2")
        reset_btn.grid(row=0, column=3, padx=int(self.width * 0.003))

        # ------------------------------ SECOND BUTTON FRAME -----------------------------
        btn_frame1_y = btn_frame_y + btn_frame_h  # ~240px at 864 height

        btn_frame1 = Frame(class_student_frame, bd=2, relief=RIDGE)
        btn_frame1.place(x=0, y=btn_frame1_y, width=btn_frame_w, height=btn_frame_h)

        take_photo_btn = Button(
            btn_frame1,
            command=self.generate_dataset,
            text="Take Photo Sample",
            width=int(self.width * 0.052),   # ~80 at 1536 width
            font=radio_font,
            bg="#4a148c", fg="white",
            cursor="hand2"
        )
        take_photo_btn.grid(row=0, column=0, padx=int(self.width * 0.003))



        # -------------------------------------------------------------------------------
        # ----------------------------- RIGHT LABEL FRAME -------------------------------
        # -------------------------------------------------------------------------------
        right_frame_w = int(self.width * 0.49)   # ~750px at 1536 width
        right_frame_h = int(self.height * 0.49)  # ~420px at 864 height
        right_frame_x = int(self.width * 0.49)   # ~750px at 1536 width
        right_frame_y = int(self.height * 0.012) # ~10px at 864 height

        Right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE)
        Right_frame.place(x=right_frame_x, y=right_frame_y, width=right_frame_w, height=right_frame_h)

        # ====================== TABLE FRAME =====================
        table_frame_x = int(self.width * 0.003)   # ~5px
        table_frame_y = int(self.height * 0.023)  # ~20px
        table_frame_w = right_frame_w - int(self.width * 0.025)   # ~730px
        table_frame_h = right_frame_h - int(self.height * 0.035)  # ~390px

        table_frame = Frame(Right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=table_frame_x, y=table_frame_y, width=table_frame_w, height=table_frame_h)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(
            table_frame,
            column=("dep", "course", "year", "sem", "id", "name", "div", "roll", "gender", "dob", "email", "phone", "address", "teacher", "photo"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        # ====================== HEADINGS =====================
        self.student_table.heading("dep", text="Department")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="Semester")
        self.student_table.heading("id", text="StudentId")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("roll", text="Roll")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("div", text="Division")
        self.student_table.heading("dob", text="DOB")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("phone", text="Phone")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("teacher", text="Teacher")
        self.student_table.heading("photo", text="PhotoSampleStatus")
        self.student_table["show"] = "headings"

        # ====================== COLUMNS =====================
        col_w = int(self.width * 0.065)  # ~100px at 1536 width
        self.student_table.column("dep", width=col_w)
        self.student_table.column("course", width=col_w)
        self.student_table.column("year", width=col_w)
        self.student_table.column("sem", width=col_w)
        self.student_table.column("id", width=col_w)
        self.student_table.column("name", width=col_w)
        self.student_table.column("roll", width=col_w)
        self.student_table.column("gender", width=col_w)
        self.student_table.column("div", width=col_w)
        self.student_table.column("dob", width=col_w)
        self.student_table.column("email", width=col_w)
        self.student_table.column("phone", width=col_w)
        self.student_table.column("address", width=col_w)
        self.student_table.column("teacher", width=col_w)
        self.student_table.column("photo", width=col_w)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_curser)
        self.fetch_data()

    # ======================= Search System =======================
    def add_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
           try:
            conn = mysql.connector.connect(host="localhost", username="root", password=self.Db_pass, database="face_recognizer")
            my_cursor = conn.cursor()
            my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                self.var_dep.get(),
                self.var_course.get(),
                self.var_year.get(),
                self.var_semester.get(),
                self.var_std_id.get(),
                self.var_std_name.get(),
                self.var_div.get(),
                self.var_roll.get(),
                self.var_gender.get(),
                self.var_dob.get(),
                self.var_email.get(),
                self.var_phone.get(),
                self.var_address.get(),
                self.var_teacher.get(),
                self.var_radio1.get()
                ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Success", "Student details has been added successfully", parent=self.root)
           except Exception as es:
            messagebox.showerror("Error", f"Due to : {str(es)}", parent=self.root)
  

    # ============================fetch data===========================          
    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password=self.Db_pass, database="face_recognizer")
        my_cursor = conn.cursor()
        my_cursor.execute("Select * from student")
        data = my_cursor.fetchall()

        if len(data) != 0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("", "end", values=i)

        conn.commit()
        conn.close()

    # ====================== get cursor======================     
    def get_curser(self,event=""):
        cursor_focus = self.student_table.focus()         
        content = self.student_table.item(cursor_focus)      
        data = content["values"]
        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_semester.set(data[3])
        self.var_year.set(data[2])
        self.var_std_id.set(data[4])
        self.var_std_name.set(data[5])
        self.var_div.set(data[6])
        self.var_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_address.set(data[12])
        self.var_teacher.set(data[13])
        self.var_radio1.set(data[14])
        
            

    #================================Update Function============================
    def update_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                Update= messagebox.askyesno("Update","Do you want to update this student details",parent=self.root)
                if Update>0:
                   conn=mysql.connector.connect(host="localhost",username="root",password=self.Db_pass,database="face_recognizer")
                   my_cursor=conn.cursor()
                   my_cursor.execute("update student set Dep=%s, course=%s, Yr=%s, Semester=%s, Division=%s, Roll=%s, Gender=%s, Dob=%s,Email=%s, Phone=%s, Address=%s, Teacher=%s, PhotoSample=%s where Student_id=%s", (
                       
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                        self.var_std_id.get() 
                   ))
                                   
                else:
                   if not Update:
                       return
                messagebox.showinfo("Success","Student details succesfully update completed",parent=self.root)
                conn.commit()   
                self.fetch_data()
                conn.close()       
                                        
            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)         
                
#===============Delete Function====================
    def delete_data(self):
        if self.var_std_id.get()=="":
            messagebox.showerror("Error,Student id must be required",parent=self.root)                      
        else:
            try:
                delete = messagebox.askyesno("Student Delete Page","Do you want to delete this student",parent=self.root)
                if delete > 0:
                    conn = mysql.connector.connect(host="localhost",user="root", password = self.Db_pass,database="face_recognizer")
                    my_cursor = conn.cursor()
                    # sql = "delete from student where Student_id = %s"
                    # val = (self.var_std_id.get(),)
                    my_cursor.execute("delete from student where Student_id = %s"%self.var_std_id.get())
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete","Successfully deleted student details",parent = self.root)
            except Exception as es:
                    messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)    

    #==========================reset data===============
    def reset_data(self):
        self.var_dep.set("SELECT department"),
        self.var_course.set("SELECT course"),
        self.var_year.set(""),
        self.var_semester.set("SELECT semester"),
        self.var_std_id.set(""),
        self.var_std_name.set(""),
        self.var_div.set("SELECT divison"),
        self.var_roll.set(""),
        self.var_gender.set("Male"),
        self.var_dob.set(""),
        self.var_email.set(""),
        self.var_phone.set(""),
        self.var_address.set(""),
        self.var_teacher.set(""),
        self.var_radio1.set(""),
                               

        # ========================== GENERATE DATA SAMPLES OR TAKE PHOTO SAMPLES ===========================
            
    def generate_dataset(self):
        print("Inside generate_dataset function")
        
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
            try:
                print("Trying to connect to the database")
                conn = mysql.connector.connect(host="localhost", username="root", password=self.Db_pass, database="face_recognizer")
                print("Database connected successfully")
                
                my_cursor = conn.cursor()
                my_cursor.execute("Select * from student")
                myresult= my_cursor.fetchall()
                # id=0
                id=self.var_std_id.get()
                print(id)
                # id = (id[-3] +id[-2] +id[-1] ) 
                i = 1
                for x in myresult:
                    if i == id:
                    # id+=1
                        my_cursor.execute("update student set Dep=%s, course=%s, Yr=%s, Semester=%s, Division=%s, Roll=%s, Gender=%s, Dob=%s,Email=%s, Phone=%s, Address=%s, Teacher=%s, PhotoSample=%s where Student_id=%s", (
                            self.var_dep.get(),
                            self.var_course.get(),
                            self.var_year.get(),
                            self.var_semester.get(),
                            self.var_div.get(),
                            self.var_roll.get(),
                            self.var_gender.get(),
                            self.var_dob.get(),
                            self.var_email.get(),
                            self.var_phone.get(),
                            self.var_address.get(),
                            self.var_teacher.get(),
                            self.var_radio1.get(),
                            self.var_std_id.get()==id
                        ))
                    print("Database update successful")
                    
                conn.commit()
                self.reset_data()
                conn.close()

                print("Starting webcam capture")

                # Load predefined data on face frontals from OpenCV
                face_classifier = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    for (x, y, w, h) in faces:
                        face_cropped = img[y:y+h, x:x+w]
                        return face_cropped

                cap = cv2.VideoCapture(0)
                img_id = 0
                # std_id = self.var_std_id
                # print(std_id)
                while True:
                    ret, my_frame = cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id += 1
                        face = cv2.resize(face_cropped(my_frame), (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        # file_name_path = "data/user." + str(id) + "." + str(img_id) + ".jpg"
                        file_name_path = "data/user." + id + "." + str(img_id) + ".jpg"
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                        cv2.imshow("Cropped Face", face)

                    if cv2.waitKey(1) == 13 or int(img_id) == 100:
                        break

                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result", "Generating data sets completed!!!")

            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

                                
                            
if __name__ == "__main__":
    root = Tk() 
    obj = Student(root)
    root.mainloop()