from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageEnhance
from tkinter import messagebox
import cv2
import os
import numpy as np

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x600+0+0")
        self.root.title("FACE ATTENDANCE TRAINING")

        # Background Image
        img = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img = img.resize((800, 600), Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img)
        lightened_image = enhancer.enhance(0.5)
        self.photoimg = ImageTk.PhotoImage(lightened_image)

        bg_label = Label(self.root, image=self.photoimg)
        bg_label.place(x=0, y=0, width=800, height=600)

        # Title
        title_lbl = Label(self.root, text="TRAIN FACE DATASET", font=("times new roman", 25, "bold"), bg="white", fg="black")
        title_lbl.place(x=0, y=20, width=800, height=50)

        # Entry for Student ID
        self.sid_var = StringVar()
        sid_lbl = Label(self.root, text="Enter Student ID:", font=("times new roman", 15, "bold"), bg="white")
        sid_lbl.place(x=150, y=100)
        sid_entry = ttk.Entry(self.root, textvariable=self.sid_var, width=20, font=("times new roman", 15, "bold"))
        sid_entry.place(x=350, y=100)

        # Buttons
        capture_btn = Button(self.root, text="Capture Faces", command=self.capture_faces, font=("times new roman", 15, "bold"), bg="green", fg="white")
        capture_btn.place(x=150, y=180, width=200, height=50)

        train_btn = Button(self.root, text="Train Classifier", command=self.train_classifier, font=("times new roman", 15, "bold"), bg="blue", fg="white")
        train_btn.place(x=400, y=180, width=200, height=50)

    # ================= Capture Faces =================
    def capture_faces(self):
        sid = self.sid_var.get()
        if not sid.isdigit():
            messagebox.showerror("Error", "Please enter a valid numeric Student ID")
            return

        face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Could not access the camera")
            return

        count = 0
        os.makedirs("dataset", exist_ok=True)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

            for (x, y, w, h) in faces:
                count += 1
                face_img = gray[y:y+h, x:x+w]
                cv2.imwrite(f"dataset/User.{sid}.{count}.jpg", face_img)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

            cv2.putText(frame, f"Images Captured: {count}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
            cv2.imshow("Capturing Faces", frame)

            if cv2.waitKey(1) == 13 or count >= 50:  # Press Enter or 50 images
                break

        cap.release()
        cv2.destroyAllWindows()
        messagebox.showinfo("Info", f"Captured {count} images for Student ID {sid}")

    # ================= Train Classifier =================
    def train_classifier(self):
        data_dir = "dataset"
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", "Dataset folder does not exist!")
            return

        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]
        faces = []
        ids = []

        for image in path:
            img = cv2.imread(image, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue
            id = int(os.path.split(image)[1].split('.')[1])
            faces.append(img)
            ids.append(id)

        if len(faces) == 0:
            messagebox.showwarning("Warning", "No face images found for training")
            return

        ids = np.array(ids)
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        messagebox.showinfo("Result", "Training completed successfully!")
        cv2.destroyAllWindows()

# ================= Main =================
if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
