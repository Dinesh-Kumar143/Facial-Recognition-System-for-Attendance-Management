from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np
from time import strftime
from datetime import datetime

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.width= self.root.winfo_screenwidth()               
        self.height= self.root.winfo_screenheight()               
        self.root.geometry("%dx%d" % (self.width, self.height))
        self.root.title("Face Recognition System")
        
        self.db_pass = "Ar12345#"
        
        # ---------------- BACKGROUND IMAGE ----------------
        img_top = Image.open("images/BG2.png")
        img_top = img_top.resize((self.width, int(self.height * 0.92)), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=0, width=self.width, height=int(self.height * 0.92))
        
        # ---------------- TITLE ----------------
        title_lbl = Label(
            self.root,
            text="FACE RECOGNITION",
            font=("times new roman", int(self.height * 0.03), "bold"),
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
        
        # ----------------------------- button ----------------------------------------
        b1_1=Button(self.root,text="RECOGNIZE FACE", cursor="hand2",command=self.face_recog,font=("times new roman", 16,"bold"),bg="darkgreen",fg="white")
        b1_1.place(x=self.width*0.425, y=self.height *
                   0.65, width=self.width * 0.15, height=self.height * 0.055)
        
    def mark_attendance(self, i, r, n, d):
        now = datetime.now()
        current_date = now.strftime("%d-%m-%Y")
        path = f"attendance_Data/attendance_{current_date}.csv"

        # Ensure the directory exists
        os.makedirs(os.path.dirname(path), exist_ok=True)  # Create the directory if it doesn't exist

        # Open the CSV file safely (append mode to add new entries without overwriting existing ones)
        with open(path, "a+", newline="\n") as f:
            # Read existing data
            f.seek(0)  # Go to the beginning of the file
            myDataList = f.readlines()
            name_list = [line.split(",")[0] for line in myDataList]  # Extract the first column (e.g., Student ID)

            # Check if this data is already recorded
            if (i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list):
                dtString = now.strftime("%I:%M:%S %p")
                d1 = now.strftime("%d-%m-%Y")
                f.write(f"{i},{r},{n},{d},{dtString},{d1},Present\n")

        # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ FACE RECOGNITION ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)    
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []
                
            for (x, y, w, h) in features:
                # Draw rectangle around detected face
                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)

                # Predict face ID
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                print(int(predict))
                confidence = 100 - int(predict)   # Lower predict = better match
                
                if confidence > 60:   # threshold for recognition
                    # Fetch student details from database
                    try:
                        conn = mysql.connector.connect(
                            host="localhost",
                            username="root",
                            password=self.db_pass,
                            database="face_recognizer"
                        )
                        my_cursor = conn.cursor()
                        sql_query = "SELECT Student_name, Roll, Student_id, Dep FROM student WHERE Student_id = %s"
                        my_cursor.execute(sql_query, (id,))
                        data = my_cursor.fetchone()
                        conn.close()

                        if data:
                            n, r, i, d = data
                            # Display info on frame
                            cv2.putText(img, f"Student ID: {i}", (x, y-80), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Roll: {r}", (x, y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Name: {n}", (x, y-30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Department: {d}", (x, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            
                            # Mark attendance
                            self.mark_attendance(i, r, n, d)
                        else:
                            cv2.putText(img, "Data not found", (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)
                    
                    except Exception as e:
                        print("Database error:", str(e))
                
                else:
                    # If confidence is too low → unknown face
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Person", (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
      
                coord = [x, y, w, h]
                        
            return coord
            

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
            return img
            

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer.create()
        clf.read("classifier.xml")
            
        # 0 for built-in camera, 1 for external
        video_cap = cv2.VideoCapture(0)
            
        while True:
            ret, img = video_cap.read()
            if not ret:
                break
            img = cv2.flip(img, 1)  # 🔥 Fix mirror effect
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face Recognition", img)
                
            if cv2.waitKey(1) == 13:  # Press Enter to exit
                break

        video_cap.release()
        cv2.destroyAllWindows()
    
if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
