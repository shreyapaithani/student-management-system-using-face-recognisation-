from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageEnhance
from student import Student
import os
from traindaatset import Train
from faacerecognisation import FaceRecognition
from attendencedetails import attendencedetails
from examportals import examportal

class Face_attendence_system:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("FACE ATTENDENCE SYSTEM")

        # Background image
        img = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img = img.resize((1530, 790), Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img)
        lightened_image = enhancer.enhance(0.4)
        self.photoimg = ImageTk.PhotoImage(lightened_image)
        
        bg_label = Label(self.root, image=self.photoimg)
        bg_label.place(x=0, y=0, width=1530, height=790)

        # Title
        title_lbl = Label(self.root, text="STUDENT ATTENDENCE SYSTEM", font=("times new roman", 35, "bold"), fg="black")
        title_lbl.place(x=0, y=50, width=1530, height=45)

        # Student Detail Button
        img2 = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\student5651.jpg")
        img2 = img2.resize((230, 220), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        b1 = Button(self.root, image=self.photoimg2, command=self.student_detail, cursor="hand2")
        b1.place(x=200, y=200, width=230, height=220)

        b1_1 = Button(self.root, text="STUDENT DETAIL", command=self.student_detail, cursor="hand2",
                      font=("times new roman", 15, "bold"), bg="white", fg="black")
        b1_1.place(x=200, y=400, width=230, height=40)

        # Train Data Button
        img3 = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\face.jpg")
        img3 = img3.resize((230, 220), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        b2 = Button(self.root, image=self.photoimg3, cursor="hand2", command=self.train_data)
        b2.place(x=650, y=200, width=230, height=220)

        b2_1 = Button(self.root, text="TRAIN DATASET", cursor="hand2", command=self.train_data,
                      font=("times new roman", 15, "bold"), bg="white", fg="black")
        b2_1.place(x=650, y=400, width=230, height=40)

        # Face Recognition / Attendance Button
        img4 = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\attendence.jpg")
        img4 = img4.resize((230, 220), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        b3 = Button(self.root, image=self.photoimg4, cursor="hand2", command=self.face_data)
        b3.place(x=1100, y=200, width=230, height=220)

        b3_1 = Button(self.root, text="ATTENDENCE", cursor="hand2", command=self.face_data,
                      font=("times new roman", 15, "bold"), bg="white", fg="black")
        b3_1.place(x=1100, y=400, width=230, height=40)

        # Exam Portal Button
        img5 = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\exam.webp")
        img5 = img5.resize((230, 220), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)
        b4 = Button(self.root, image=self.photoimg5, cursor="hand2", command=self.exam_portal)
        b4.place(x=430, y=500, width=230, height=220)

        b4_1 = Button(self.root, text="EXAM PORTAL", command=self.exam_portal, cursor="hand2",
                      font=("times new roman", 15, "bold"), bg="white", fg="black")
        b4_1.place(x=430, y=700, width=230, height=40)

        # Attendance Details Button
        img6 = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\attendence.jpg")
        img6 = img6.resize((230, 220), Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)
        b5 = Button(self.root, image=self.photoimg6, cursor="hand2", command=self.attendence_details)
        b5.place(x=900, y=500, width=230, height=220)

        b5_1 = Button(self.root, text="ATTENDENCE DETAILS", cursor="hand2", command=self.attendence_details,
                      font=("times new roman", 15, "bold"), bg="white", fg="black")
        b5_1.place(x=900, y=700, width=230, height=40)

    # ================= Methods =================
    def student_detail(self):
        self.new_Window = Toplevel(self.root)
        self.app = Student(self.new_Window)

    def train_data(self):
        self.new_Window = Toplevel(self.root)
        self.app = Train(self.new_Window)

    def face_data(self):
        self.new_Window = Toplevel(self.root)
        self.app = FaceRecognition(self.new_Window)

    def exam_portal(self):
        self.new_Window = Toplevel(self.root)
        self.app = examportal(self.new_Window)

    def attendence_details(self):
        self.new_Window = Toplevel(self.root)
        self.app = attendencedetails(self.new_Window)

# ================= Main =================
if __name__ == "__main__":
    root = Tk()
    obj = Face_attendence_system(root)
    root.mainloop()
