from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageEnhance
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np
from time import strftime
from datetime import datetime 

class FaceRecognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("FACE RECOGNITION SYSTEM")

        # Load and enhance background image
        img = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\mainblock.png")
        img = img.resize((1530, 790), Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img)
        lightened_image = enhancer.enhance(0.4)
        self.photoimg = ImageTk.PhotoImage(lightened_image)

        bg_label = Label(self.root, image=self.photoimg)
        bg_label.place(x=0, y=0, width=1530, height=790)

        # Title
        title_lbl = Label(self.root, text="ATTENDANCE", font=("times new roman", 35, "bold"), fg="black")
        title_lbl.place(x=0, y=50, width=1530, height=45)

        # Attendance Button with Image
        img3 = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\attendence.jpg")
        img3 = img3.resize((230, 220), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        b2 = Button(self.root, command=self.face_recog, image=self.photoimg3, cursor="hand2")
        b2.place(x=600, y=180, width=350, height=350)

        b1_1 = Button(self.root, command=self.face_recog, text="ATTENDANCE", cursor="hand2", font=("times new roman", 25, "bold"), bg="white", fg="black")
        b1_1.place(x=600, y=530, width=350, height=100)


        img4=Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\attendence.jpg")
        img4=img4.resize((230,220),Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)
        b3=Button(root,image=self.photoimg4,cursor="hand2",command=self.attendence)
        b3.place(x=1100,y=200,width=230,height=220)

        b3_1=Button(root,text="ATTENDENCE DETAILS",cursor="hand2",command=self.attendence,font=("times new roman",15,"bold"),bg="white",fg="black")
        b3_1.place(x=1100,y=400,width=230,height=40)


    #=====================attendence==============================
    def mark_attendence(self,sid ,sname,rollno,dep):
        with open("attendence.csv","r+",newline="\n")as f :
            mydatalist=f.readlines()
            name_list=[]
            for line in mydatalist:
                entry =line.split((",")) 
                name_list.append(entry[0])
            if ((sid not in name_list) and (sname not in name_list) and (rollno not in name_list) and (dep not in name_list)):
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtstring=now.strftime("%H/%M/%S")
                f.writelines(f"\n{sid},{rollno},{sname},{dep},{dtstring},{d1},present")
    
    


    # ==================== Face Recognition ====================
    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbours, color, clf):
            # Convert image to grayscale for better detection
            gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_img, scaleFactor, minNeighbours)

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)
                id, predict = clf.predict(gray_img[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                # Database connection and query
                try:
                    conn = mysql.connector.connect(host="localhost", username="root", password="Shreya@2024", database="db")
                    cursor = conn.cursor()

                    cursor.execute("SELECT sid,sname, rollno, dep FROM student WHERE sid = %s", (id,))
                    result = cursor.fetchone()

                    if result:
                        sid, sname, rollno, dep = result
                        if confidence > 77:
                            cv2.putText(img, f"Id: {sid}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                            cv2.putText(img, f"Roll: {rollno}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                            cv2.putText(img, f"Name: {sname}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                            cv2.putText(img, f"Dept: {dep}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                            self.mark_attendence(sid,sname,rollno,dep)
                        else:
                            cv2.putText(img, "Unknown Face", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    else:
                        print(f"ID {id} not found in the database.")
                        cv2.putText(img, "Unknown Face", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                        
                except mysql.connector.Error as e:
                    print(f"Database error: {e}")
                finally:
                    if conn.is_connected():
                        conn.close()

        def recognize(img, clf, faceCascade):
            draw_boundary(img, faceCascade, 1.1, 10, (255, 0, 255), clf)

        # Load Haar Cascade and recognizer
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        # Start video capture
        video_cap = cv2.VideoCapture(0)
        if not video_cap.isOpened():
            print("Error: Could not access the camera")
            return

        while True:
            ret, img = video_cap.read()
            if not ret:
                print("Failed to capture video. Check your camera connection.")
                break

            recognize(img, clf, faceCascade)
            cv2.imshow("Welcome to Face Recognition", img)

            if cv2.waitKey(1) & 0xFF ==ord('q'):  # Press Enter key to exit
                break

        video_cap.release()
        cv2.destroyAllWindows()


# ==================== Main Function ====================
if __name__ == "__main__":
    root = Tk()
    obj = FaceRecognition(root)
    root.mainloop()
