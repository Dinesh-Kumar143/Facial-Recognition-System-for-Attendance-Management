from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import random
from time import strftime 
from datetime import datetime
import time
import datetime 
import mysql.connector
from main import Face_Recognition_System
import os

# Get the path of the current script
script_path = os.path.dirname(os.path.abspath(__file__))

def main():
    win = Tk()
    app = Login_window(win)
    win.mainloop()

class Login_window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.width= self.root.winfo_screenwidth()               
        self.height= self.root.winfo_screenheight()               
        self.root.geometry("%dx%d" % (self.width, self.height))

        # ------------------------- BACKGROUND IMAGE -------------------------
        img10 = Image.open(os.path.join(script_path, r"images\BG2.png"))
        img10 = img10.resize((self.width, self.height - int(self.height * 0.07)), Image.LANCZOS)  # ~64px relative
        self.photoimage10 = ImageTk.PhotoImage(img10)
        bg_lbl1 = Label(self.root, image=self.photoimage10)
        bg_lbl1.place(x=0, y=0, width=self.width, height=self.height - int(self.height * 0.07))

        # ------------------------- LOGIN FRAME -------------------------
        frame_w = int(self.width * 0.25)   # ~380px at 1536 width
        frame_h = int(self.height * 0.52)  # ~450px at 864 height
        frame_x = int(self.width * 0.38)   # ~580px at 1536 width
        frame_y = int(self.height * 0.29)  # ~250px at 864 height

        frame = Frame(self.root, bg="#43fef6")
        frame.place(x=frame_x, y=frame_y, width=frame_w, height=frame_h)

        
        # Exit Button Functionality
        def exit():
            self.root.destroy()

        # ------------------------- EXIT BUTTON -------------------------
        btn_size = int(self.width * 0.065)   # ~100px at 1536 width
        exit_btn_img = Image.open(r"images\EXIT.png").resize((btn_size, btn_size), Image.LANCZOS)
        self.exit_btn_photo = ImageTk.PhotoImage(exit_btn_img)

        exit_btn_x = int(self.width * 0.88)   # ~1350px at 1536 width
        exit_btn_y = int(self.height * 0.75)  # ~650px at 864 height

        exit_btn = Button(self.root, image=self.exit_btn_photo, command=exit, bd=0, bg="#E4EBFF", cursor="hand2")
        exit_btn.place(x=exit_btn_x, y=exit_btn_y, width=btn_size, height=btn_size)

        # ------------------------- LOGIN LABEL -------------------------
        font_size = int(self.height * 0.023)  # ~20px at 864 height
        register_lbl = Label(frame, text="Login Here",
                            font=("times new roman", font_size, "bold"),
                            fg="#0b2332", bg="#43fef6")
        register_lbl.place(x=int(self.width * 0.078),  # ~120px at 1536 width
                        y=int(self.height * 0.023)) # ~20px at 864 height

        # ------------------------- LOGIN ICON -------------------------
        icon_size = int(self.width * 0.058)   # ~90px at 1536 width
        img1 = Image.open(os.path.join(script_path, r"images\LoginIconAppl.png")).resize((icon_size, icon_size), Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)

        lblimg1_x = int(self.width * 0.47)   # ~725px at 1536 width
        lblimg1_y = int(self.height * 0.36)  # ~310px at 864 height

        lblimg1 = Label(image=self.photoimage1, bg="#43fef6", borderwidth=0)
        lblimg1.place(x=lblimg1_x, y=lblimg1_y, width=icon_size, height=icon_size)

        # ------------------------- USERNAME LABEL & ENTRY -------------------------
        label_font_size = int(self.height * 0.017)   # ~15px at 864 height
        entry_font_size = int(self.height * 0.017)

        label_x = int(self.width * 0.046)   # ~70px
        label_y_user = int(self.height * 0.174)  # ~150px
        entry_x = int(self.width * 0.026)   # ~40px
        entry_y_user = int(self.height * 0.208)  # ~180px
        entry_w = int(self.width * 0.195)   # ~300px
        entry_h = int(self.height * 0.035)  # ~30px at 864 height (reduced)

        username = Label(frame, text="Id",
                        font=("times new roman", label_font_size, "bold"),
                        fg="#0b2332", bg="#43fef6")
        username.place(x=label_x, y=label_y_user)

        self.txtuser = ttk.Entry(frame, font=("times new roman", entry_font_size, "bold"))
        self.txtuser.place(x=entry_x, y=entry_y_user, width=entry_w, height=entry_h)

        # ------------------------- PASSWORD LABEL & ENTRY -------------------------
        label_y_pass = int(self.height * 0.255)   # ~220px
        entry_y_pass = int(self.height * 0.289)   # ~250px

        password = Label(frame, text="Password",
                        font=("times new roman", label_font_size, "bold"),
                        fg="#0b2332", bg="#43fef6")
        password.place(x=label_x, y=label_y_pass)

        self.txtpass = ttk.Entry(frame, font=("times new roman", entry_font_size, "bold"))
        self.txtpass.place(x=entry_x, y=entry_y_pass, width=entry_w, height=entry_h)

        # ------------------------- ICON IMAGES -------------------------
        icon_size = int(self.width * 0.016)   # ~25px at 1536 width
        icon_x = int(self.width * 0.405)       # ~620px at 1536 width
        icon_y_user = int(self.height * 0.463)  # ~400px at 864 height
        icon_y_pass = int(self.height * 0.544)  # ~470px at 864 height

        # Username icon
        img2 = Image.open(os.path.join(script_path, r"images\LoginIconAppl.png"))
        img2 = img2.resize((icon_size, icon_size), Image.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img2)
        lblimage1 = Label(image=self.photoimage2, bg="#43fef6", borderwidth=0)
        lblimage1.place(x=icon_x, y=icon_y_user, width=icon_size, height=icon_size)

        # Password icon
        img3 = Image.open(os.path.join(script_path, r"images\lock-512.png"))
        img3 = img3.resize((icon_size, icon_size), Image.LANCZOS)
        self.photoimage3 = ImageTk.PhotoImage(img3)
        lblimage2 = Label(image=self.photoimage3, bg="#43fef6", borderwidth=0)
        lblimage2.place(x=icon_x, y=icon_y_pass, width=icon_size, height=icon_size)

        # ------------------------- BUTTONS -------------------------
        btn_font_size = int(self.height * 0.017)   # ~15px at 864 height
        small_btn_font_size = int(self.height * 0.012)  # ~10px at 864 height

        loginbtn = Button(frame, command=self.login,
                        text='Login',
                        font=("times new roman", btn_font_size, "bold"),
                        bd=3, relief=RIDGE, fg='white', bg="#01014C",
                        activeforeground="#0b2332", activebackground='red', cursor="hand2")
        loginbtn.place(x=int(self.width * 0.078), y=int(self.height * 0.359),
                    width=int(self.width * 0.091), height=int(self.height * 0.040))

        registerbtn = Button(frame, text='New User Register',
                            command=self.register_window,
                            font=("times new roman", small_btn_font_size, "bold"),
                            borderwidth=0, relief=RIDGE, fg='#0b2332', bg="#43fef6",
                            activeforeground="#0b2332", activebackground='red', cursor="hand2")
        registerbtn.place(x=int(self.width * 0.085), y=int(self.height * 0.411),
                        width=int(self.width * 0.072))

        forgetbtn = Button(frame, text='Forget Password',
                        command=self.forgot_password_window,
                        font=("times new roman", small_btn_font_size, "bold"),
                        borderwidth=0, relief=RIDGE, fg='#0b2332', bg="#43fef6",
                        activeforeground="#0b2332", activebackground='red', cursor="hand2")
        forgetbtn.place(x=int(self.width * 0.085), y=int(self.height * 0.44),
                        width=int(self.width * 0.062))
    
    # ------------------------- FUNCTIONS -------------------------
    
    # --------------------- Register Window-------------------------------
    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)
    
    #--------------------- Login Function-------------------------------    
    def login(self):
        if self.txtuser.get()== "" or self.txtpass.get()=="":
            messagebox.showerror("Error","All fields required")
        
        else:
            conn = mysql.connector.connect(host = "localhost",user = "root",password = "Ar12345#",database = "login_Data")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from register where Id = %s and Password = %s", (
                self.txtuser.get(),self.txtpass.get()
            ))
            
            row = my_cursor.fetchone()
            if row == None:
                messagebox.showerror("Error","Invalid Id and password")
            else:
                open_main = messagebox.askyesno("yesNo","Access only admin")
                if open_main == 1:
                    # messagebox.showinfo(title="WELCOME! TO THE PORTAL.")
                    self.new_window=Toplevel(self.root)
                    self.app=Face_Recognition_System(self.new_window)
                else:
                    if open_main == 0:
                        return
            conn.commit()
            conn.close()
            
    #---------------------Reset Password-------------------------------
    def reset_pass(self):
        if self.combo_security_Q.get()=="Select":
            messagebox.showerror("Error","Select the Security Question",parent=self.root2)
        elif self.S_Answer_entry.get()=="":
            messagebox.showerror("Error","Please enter the answer",parent=self.root2)
        elif self.S_Answer_new_password.get()=="":
            messagebox.showerror("Error","Please enter the new password",parent=self.root2)
        else:
            conn = mysql.connector.connect(host = "localhost",user = "root",password = "Ar12345#",database = "login_Data")
            my_cursor = conn.cursor()
            query=("select * from register where Id=%s and SecurityQ=%s and SecurityA=%s")
            value=(self.txtuser.get(),self.combo_security_Q.get(),self.S_Answer_entry.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()
            if row == None:
                messagebox.showerror("Error","Please enter the correct Answer",parent=self.root2)
            else:
                query=("update register set Password=%s where Id=%s")
                value=(self.S_Answer_new_password.get(),self.txtuser.get())
                my_cursor.execute(query,value)

                query=("update admin set AdminPass=%s where AdminId=%s")
                value=(self.S_Answer_new_password.get(),self.txtuser.get())
                my_cursor.execute(query,value)


                conn.commit()
                conn.close()
                messagebox.showinfo("Info","Your password has been reset, Please login new password",parent=self.root2)

    #---------------------- Forget Password Window-------------------------
    def forgot_password_window(self):
        if self.txtuser.get()=="":
            messagebox.showerror("Error","Please enter the Email address to reset password")
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="Ar12345#",database="login_Data")
            my_cursor=conn.cursor()
            query=("select * from register where Id=%s")
            value=(self.txtuser.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()
            #print(row)

            if row==None:
                messagebox.showerror("Error","Please enter the valid Id")
            else:
                conn.close()
                self.root2=Toplevel()
                self.root2.title("Forget Password")
                self.root2.geometry("340x450+610+170")
            

                l=Label(self.root2,text="Forget Password",font=("times new roman",20,"bold"),fg="red")
                l.place(x=50,y=10)

                S_Question = Label(self.root2,text="Select Security Question",font=("times new roman",15,'bold'))
                S_Question.place(x = 50,y = 80)
                
                self.combo_security_Q = ttk.Combobox(self.root2,font=("times new roman",14,'bold'),state='readonly')
                self.combo_security_Q['values'] = ('Select',"Your Birth Place","Your Mother's Name",'Your Pet Name')
                self.combo_security_Q.place(x = 50,y= 110,width = 250)
                self.combo_security_Q.current(0)
                
                S_Answer = Label(self.root2,text="Security Answer",font=("times new roman",15,'bold'))
                S_Answer.place(x = 50,y = 150)
                
                self.S_Answer_entry = ttk.Entry(self.root2,font=("times new roman",14,'bold'))
                self.S_Answer_entry.place(x = 50, y = 180, width = 250)

                new_password = Label(self.root2,text="New Password",font=("times new roman",15,'bold'))
                new_password.place(x = 50,y = 220)
                
                self.S_Answer_new_password = ttk.Entry(self.root2,font=("times new roman",14,'bold'))
                self.S_Answer_new_password.place(x = 50, y = 250, width = 250)

                btn=Button(self.root2,text="Reset",command=self.reset_pass,font=("times new roman",14,'bold'),fg="white",bg="light steel blue")
                btn.place(x=135,y=290)

class Register:
    def __init__(self,root):
        self.root = root
        self.root.title("Register")
        self.width= self.root.winfo_screenwidth()               
        self.height= self.root.winfo_screenheight()               
        self.root.geometry("%dx%d" % (self.width, self.height))
        
        # Variables
        
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_Id = StringVar()
        self.var_securityQ = StringVar()
        self.var_SecurityA = StringVar()
        self.var_pass = StringVar()
        self.var_confpass = StringVar()
        self.var_Admin_Id = StringVar()
        self.var_Admin_Pass = StringVar()
        
        # ------------------------- BACKGROUND IMAGE -------------------------
        img10 = Image.open(os.path.join(script_path, r"images\BG2.png"))
        img10 = img10.resize((self.width, int(self.height * 0.93)), Image.LANCZOS)   # ~1536x800 at 864 height
        self.photoimage10 = ImageTk.PhotoImage(img10)

        bg_lbl1 = Label(self.root, image=self.photoimage10)
        bg_lbl1.place(x=0, y=0, width=self.width, height=int(self.height * 0.93))

        # ------------------------- MAIN FRAME -------------------------
        frame_w = int(self.width * 0.52)     # ~800px at 1536 width
        frame_h = int(self.height * 0.56)    # ~480px at 864 height
        frame_x = int(self.width * 0.24)     # ~370px at 1536 width
        frame_y = int(self.height * 0.289)   # ~250px at 864 height

        frame = Frame(self.root, bg="#0a3d62")
        frame.place(x=frame_x, y=frame_y, width=frame_w, height=frame_h)

        
        # -------------------------------------------------------------------------------
        # --------------------------------- TITLE ---------------------------------------
        # -------------------------------------------------------------------------------
        title_h = int(self.height * 0.05)   # ~45px at 864 height
        title_y = int(self.height * 0.26)   # ~210px at 864 height

        title_lbl = Label(
            self.root,
            text="LOGIN",
            font=("times new roman", int(self.height * 0.03), "bold"),  # ~35px at 864 height
            bg="#7B0000", fg="white"
        )
        title_lbl.place(x=0, y=title_y, width=self.width, height=title_h)
        
        # Back Button Functionality
        def go_back():
            self.root.destroy()

        # ------------------------- BACK BUTTON -------------------------
        back_btn_w = int(self.width * 0.032)    # ~50px at 1536 width
        back_btn_h = int(self.height * 0.046)   # ~40px at 864 height
        back_btn_x = int(self.width * 0.006)    # ~10px at 1536 width
        back_btn_y = int(self.height * 0.2625)    # same ratio as before

        back_btn_img = Image.open(r"images\R.png")
        back_btn_img = back_btn_img.resize((back_btn_w, back_btn_h), Image.LANCZOS)
        self.back_btn_photo = ImageTk.PhotoImage(back_btn_img)

        back_btn = Button(self.root, image=self.back_btn_photo, command=go_back, bd=0, bg="#7B0000", activebackground="#7B0000", cursor="hand2")
        back_btn.place(x=back_btn_x, y=back_btn_y, width=back_btn_w, height=back_btn_h)
        
        # ------------------------- FORM LABELS & ENTRIES -------------------------

        # scale factors (relative to frame width/height)
        label_font = ("times new roman", int(self.height * 0.018), "bold")   # ~15px
        entry_font = ("times new roman", int(self.height * 0.017), "bold")   # ~14px

        col1_x = int(self.width * 0.033)   # ~50px at 1536 width
        col2_x = int(self.width * 0.325)   # ~500px at 1536 width
        row_h = int(self.height * 0.046)   # ~40px spacing
        entry_w = int(self.width * 0.163)  # ~250px at 1536 width

        # 1st row
        fname = Label(frame, text="First Name", font=label_font, fg="white", bg="#0a3d62")
        fname.place(x=col1_x, y=int(self.height * 0.047))   # ~40px

        fname_entry = ttk.Entry(frame, textvariable=self.var_fname, font=entry_font)
        fname_entry.place(x=col1_x, y=int(self.height * 0.081), width=entry_w)

        lname = Label(frame, text="Last Name", font=label_font, fg="white", bg="#0a3d62")
        lname.place(x=col2_x, y=int(self.height * 0.047))

        lname_entry = ttk.Entry(frame, textvariable=self.var_lname, font=entry_font)
        lname_entry.place(x=col2_x, y=int(self.height * 0.081), width=entry_w)


        # 2nd row
        Cnumber = Label(frame, text="Contact No", font=label_font, fg="white", bg="#0a3d62")
        Cnumber.place(x=col1_x, y=int(self.height * 0.127))

        Cnumber_entry = ttk.Entry(frame, textvariable=self.var_contact, font=entry_font)
        Cnumber_entry.place(x=col1_x, y=int(self.height * 0.162), width=entry_w)

        Id = Label(frame, text="Id", font=label_font, fg="white", bg="#0a3d62")
        Id.place(x=col2_x, y=int(self.height * 0.127))

        Id_entry = ttk.Entry(frame, textvariable=self.var_Id, font=entry_font)
        Id_entry.place(x=col2_x, y=int(self.height * 0.162), width=entry_w)


        # 3rd row
        S_Question = Label(frame, text="Select Security Question", font=label_font, fg="white", bg="#0a3d62")
        S_Question.place(x=col1_x, y=int(self.height * 0.208))

        self.combo_security_Q = ttk.Combobox(
            frame, textvariable=self.var_securityQ, font=entry_font, state="readonly"
        )
        self.combo_security_Q["values"] = ("Select", "Your Birth Place", "Your Mother's Name", "Your Pet Name")
        self.combo_security_Q.place(x=col1_x, y=int(self.height * 0.243), width=entry_w)
        self.combo_security_Q.current(0)

        S_Answer = Label(frame, text="Security Answer", font=label_font, fg="white", bg="#0a3d62")
        S_Answer.place(x=col2_x, y=int(self.height * 0.208))

        self.S_Answer_entry = ttk.Entry(frame, textvariable=self.var_SecurityA, font=entry_font)
        self.S_Answer_entry.place(x=col2_x, y=int(self.height * 0.243), width=entry_w)


        # 4th row
        Password = Label(frame, text="Password", font=label_font, fg="white", bg="#0a3d62")
        Password.place(x=col1_x, y=int(self.height * 0.289))

        self.Password_entry = ttk.Entry(frame, textvariable=self.var_pass, font=entry_font)
        self.Password_entry.place(x=col1_x, y=int(self.height * 0.324), width=entry_w)

        Confirm_pass = Label(frame, text="Confirm Password", font=label_font, fg="white", bg="#0a3d62")
        Confirm_pass.place(x=col2_x, y=int(self.height * 0.289))

        Confirm_pass_entry = ttk.Entry(frame, textvariable=self.var_confpass, font=entry_font)
        Confirm_pass_entry.place(x=col2_x, y=int(self.height * 0.324), width=entry_w)


        # 5th row
        Admin_Id = Label(frame, text="Admin Id", font=label_font, fg="white", bg="#0a3d62")
        Admin_Id.place(x=col1_x, y=int(self.height * 0.370))

        Admin_entry = ttk.Entry(frame, textvariable=self.var_Admin_Id, font=entry_font)
        Admin_entry.place(x=col1_x, y=int(self.height * 0.405), width=entry_w)

        Admin_pass = Label(frame, text="Admin Password", font=label_font, fg="white", bg="#0a3d62")
        Admin_pass.place(x=col2_x, y=int(self.height * 0.370))

        Admin_pass_entry = ttk.Entry(frame, textvariable=self.var_Admin_Pass, font=entry_font)
        Admin_pass_entry.place(x=col2_x, y=int(self.height * 0.405), width=entry_w)


        # ------------------------- REGISTER BUTTON -------------------------
        registerbtn = Button(
            frame,
            command=self.register_data,
            text="Register",
            font=("times new roman", int(self.height * 0.018), "bold"),
            border=2,
            relief=RIDGE,
            fg="#0b2332",
            bg="#43fef6",
            activeforeground="white",
            activebackground="aqua",
            cursor="hand2"
        )
        registerbtn.place(
            x=int(self.width * 0.212),   # ~325px at 1536 width
            y=int(self.height * 0.475),  # ~410px at 864 height
            width=int(self.width * 0.097),  # ~150px
            height=int(self.height * 0.041)  # ~35px
        )
            
    
    # Function
    def register_data(self):
        if self.var_fname.get() == "" or self.var_Id.get() == "" or self.var_securityQ.get() == "Select" or self.var_Id.get() == "":
            messagebox.showerror("Error","All fields are required",parent = self.root)
        
        elif (self.var_pass.get() != self.var_confpass.get()):
            messagebox.showerror("Error","Password & Confirm Password must be same",parent = self.root)
        
        elif self.var_Admin_Id.get() == "" or self.var_Admin_Pass.get() == "":
            messagebox.showerror("Error","Admin Id & Admin Password is must",parent = self.root)
        
        else:
            # admin_conn = mysql.connector.connect(host = "localhost",user = "root",password = "Narwani12345",database = "Login_Data")
            with mysql.connector.connect(host="localhost", user="root", password="Ar12345#", database="login_Data") as conn:
                    
                admin_cursor = conn.cursor()
                admin_cursor.execute("select * from admin where AdminId = %s and AdminPass = %s", (
                    self.var_Admin_Id.get(),
                    self.var_Admin_Pass.get(),
                ))
                row1 = admin_cursor.fetchone()
                if row1 == None:
                    messagebox.showerror("Error","Invalid Admin Id and password",parent = self.root)
                    return
                else:
                    # conn = mysql.connector.connect(host = "localhost",user = "root",password = "Narwani12345",database = "Login_Data")
                    my_cursor = conn.cursor()
                    query = ("Select * from register where Id = %s")
                    value = (self.var_Id.get(),)
                    my_cursor.execute(query,value)
                    row = my_cursor.fetchone()
                    if row != None:
                        messagebox.showerror("Error","User already exist, please try another Id",parent = self.root)
                        return
                    else:
                        my_cursor.execute("insert into admin values(%s,%s)",(
                            self.var_Id.get(),
                            self.var_pass.get()
                        ))
                        my_cursor.execute("insert into register values(%s,%s,%s,%s,%s,%s,%s)",(
                            self.var_Id.get(),
                            self.var_fname.get(),
                            self.var_lname.get(),
                            self.var_contact.get(),
                            self.var_securityQ.get(),
                            self.var_SecurityA.get(),
                            self.var_pass.get()
                        ))
                    
                        conn.commit()
                        conn.close()
                        messagebox.showinfo("Sucess","Register Sucessfull",parent = self.root)
                        self.root.destroy()
                
if __name__ == "__main__":
    main()


