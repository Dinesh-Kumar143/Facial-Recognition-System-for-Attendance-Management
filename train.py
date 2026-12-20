from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import cv2.face
import mysql.connector
import cv2
import os
import numpy as np
import shutil

class Train:
    def __init__(self, root):
        self.root = root
        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.root.geometry("%dx%d" % (self.width, self.height))
        self.root.title("Face Recognition System")
        title_h = int(self.height * 0.05)   # ~45px at 864 height
        title_y = int(self.height * 0.24)

        img3 = Image.open(r"images\BG2.png")
        img3 = img3.resize((self.width, self.height - int(self.height * 0.07)))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_label = Label(self.root, image=self.photoimg3)
        bg_label.place(x=0, y=0, width=self.width,
                       height=self.height - int(self.height * 0.07))

        title_lbl = Label(
            self.root,
            text="TRAIN DATA SET",
            font=("times new roman", int(self.height * 0.03),
                  "bold"),  # ~35px at 864 height
            bg="#7B0000", fg="white",
        )
        title_lbl.place(x=0, y=title_y-(30), width=self.width, height=title_h)

        # Back Button Functionality

        def go_back():
            self.root.destroy()

         # Back Button
        back_btn_w = int(self.width * 0.033)   # ~50px at 1536 width
        back_btn_h = int(self.height * 0.046)  # ~40px at 864 height
        back_btn_x = int(self.width * 0.007)   # ~10px at 1536 width
        back_btn_y = title_y + int(self.height * 0.004)  # ~213px at 864 height

        back_btn_img = Image.open(r"images\R.png")
        back_btn_img = back_btn_img.resize(
            (back_btn_w, back_btn_h), Image.LANCZOS)
        self.back_btn_photo = ImageTk.PhotoImage(back_btn_img)

        back_btn = Button(self.root, image=self.back_btn_photo,
                          command=go_back, bd=0, bg="#7B0000", activebackground="#7B0000")
        back_btn.place(x=back_btn_x, y=back_btn_y-32)

        # # Button
        b1_1 = Button(self.root, text="TRAIN DATA", cursor="hand2", font=(
            "times new roman", 20, "bold"), bg="#002518", fg="white", command=self.train_classifier)
        b1_1.place(x=self.width*0.425, y=self.height *
                   0.65, width=self.width * 0.15, height=self.height * 0.055)

    def train_classifier(self):
        style = ttk.Style()
        # important, otherwise some OS themes override your color
        style.theme_use("default")
        # Custom progress bar style
        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor="white",     # background of the bar (empty part)
            background="#40FF00",      # progress fill color
            thickness=20
        )

        data_dir = "data"
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        # Floating overlay window
        top = Toplevel(self.root)

        top.geometry(
            f"{int(self.width*0.3)}x{int(self.height*0.15)}+{int(self.width*0.35)}+{int(self.height*0.75)}"
        )
        top.overrideredirect(True)   # remove borders
        top.configure(bg="black")
        top.wm_attributes("-transparentcolor", "black")

        # Canvas for text + bar
        canvas = Canvas(top, bg="black", highlightthickness=0)
        canvas.pack(fill=BOTH, expand=True)

        # Add status text
        text_id = canvas.create_text(
            int(self.width*0.15),
            int(self.height*0.03),
            text="Loading...",
            font=("times new roman", 15),
            fill="white"
        )

        # Progress Bar (determinate)
        progress = ttk.Progressbar(
            canvas,
            orient=HORIZONTAL,
            mode="determinate",
            length=int(self.width * 0.25),
            maximum=len(path),
            style="Custom.Horizontal.TProgressbar"
        )
        canvas.create_window(
            int(self.width*0.15),
            int(self.height*0.08),
            window=progress
        )

        self.root.update_idletasks()

        faces = []
        ids = []

        # Step 1: Loading Images with progress bar
        canvas.itemconfig(text_id, text="Loading Images...")
        self.root.update()

        for i, image in enumerate(path, start=1):
            img = Image.open(image).convert('L')   # Gray scale image
            imageNp = np.array(img, 'uint8')
            id = int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)

            # update progress bar
            progress['value'] = i
            self.root.update_idletasks()

            #cv2.waitKey(1) == 13

        ids = np.array(ids)

        # Step 2: Training
        canvas.itemconfig(text_id, text="Training Dataset...")
        progress['value'] = 1   # reset for training progress (optional)
        # fake single-step since training is one process
        progress['maximum'] = 1
        self.root.update()

        # ================== Train the classifier and save ===================
        clf = cv2.face.LBPHFaceRecognizer.create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()

        # Training done → mark complete
        progress['value'] = 1
        canvas.itemconfig(text_id, text="✅ Training Completed!")
        self.root.update()

        # Auto close after 2 sec
        self.root.after(800, top.destroy)


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
