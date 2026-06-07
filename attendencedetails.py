from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageEnhance
from tkinter import messagebox
import mysql.connector
import csv
import os
from tkinter import filedialog

mydata = []

class attendencedetails:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Attendence Details")

        self.var_sid=StringVar()
        self.var_name=StringVar()
        self.var_course=StringVar()
        self.var_dep=StringVar()
        self.var_time=StringVar()
        self.var_date=StringVar()
        self.var_attendence=StringVar()
        

        # Background image
        img = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img = img.resize((1530, 790), Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img)
        lightened_image = enhancer.enhance(0.4)
        self.photoimg = ImageTk.PhotoImage(lightened_image)

        bg_label = Label(self.root, image=self.photoimg)
        bg_label.place(x=0, y=0, width=1530, height=790)

        # Title
        title_lbl = Label(root, text="ATTENDENCE DETAILS", font=("times new roman", 35, "bold"), fg="black")
        title_lbl.place(x=0, y=50, width=1530, height=45)

        main_frame = Frame(bg_label, bd=6, bg="white")
        main_frame.place(x=15, y=116, width=1500, height=650)

        # Left LabelFrame
        left_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="STUDENT ATTENDENCE DETAIL", font=("times new roman", 25, "bold"))
        left_frame.place(x=10, y=5, width=710, height=620)

        img_left = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img_left = img_left.resize((690, 120), Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img_left)
        lightened_image = enhancer.enhance(1.0)
        self.photoimg1 = ImageTk.PhotoImage(lightened_image)

        f_label = Label(left_frame, image=self.photoimg1)
        f_label.place(x=10, y=10, width=690, height=150)

        # Attendance Frame
        self.attendence_frame = LabelFrame(left_frame, bd=2, relief=RIDGE, text="ATTENDENCE", font=("times new roman", 18, "bold"))
        self.attendence_frame.place(x=10, y=160, width=690, height=330)

        # Student ID
        self.sid_label = Label(self.attendence_frame, text="Student ID", font=("times new roman", 12, "bold"))
        self.sid_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)
        self.sid_entry = ttk.Entry(self.attendence_frame, width=20,textvariable=self.var_sid, font=("times new roman", 12, "bold"))
        self.sid_entry.grid(row=0, column=1, padx=10, pady=5, sticky=W)

    
        self.name_label = Label(self.attendence_frame, text="roll no", font=("times new roman", 12, "bold"))
        self.name_label.grid(row=0, column=2, padx=10)
        self.name_entry = ttk.Entry(self.attendence_frame, width=20, textvariable=self.var_name,font=("times new roman", 12, "bold"))
        self.name_entry.grid(row=0, column=3, padx=10, pady=5, sticky=W)

        # Department
        self.dep_label = Label(self.attendence_frame, text="Department", font=("times new roman", 12, "bold"))
        self.dep_label.grid(row=1, column=0, padx=10)
        self.dep_entry = ttk.Entry(self.attendence_frame, width=20, textvariable=self.var_dep,font=("times new roman", 12, "bold"))
        self.dep_entry.grid(row=1, column=1, padx=10, pady=5, sticky=W)

        # course
        self.course_label = Label(self.attendence_frame, text="name",font=("times new roman", 12, "bold"))
        self.course_label.grid(row=1, column=2, padx=20)
        self.course_entry = ttk.Entry(self.attendence_frame, width=20, textvariable=self.var_course, font=("times new roman", 12, "bold"))
        self.course_entry.grid(row=1, column=3, padx=10, pady=5, sticky=W)

        # Date
        self.date_label = Label(self.attendence_frame, text="Date", font=("times new roman", 12, "bold"))
        self.date_label.grid(row=2, column=0, padx=10)
        self.date_entry = ttk.Entry(self.attendence_frame, width=20,textvariable=self.var_date, font=("times new roman", 12, "bold"))
        self.date_entry.grid(row=2, column=1, padx=10, pady=5, sticky=W)

        # Time
        self.time_label = Label(self.attendence_frame, text="Time", font=("times new roman", 12, "bold"))
        self.time_label.grid(row=2, column=2, padx=10)
        self.time_entry = ttk.Entry(self.attendence_frame, width=20,textvariable=self.var_time, font=("times new roman", 12, "bold"))
        self.time_entry.grid(row=2, column=3, padx=10, pady=5, sticky=W)

        # Attendance
        self.attendence_label = Label(self.attendence_frame, text="Attendence", font=("times new roman", 12, "bold"))
        self.attendence_label.grid(row=4, column=0, padx=20)

        self.attendence_combo = ttk.Combobox(self.attendence_frame, font=("times new roman", 12, "bold"),textvariable=self.var_attendence, width=25, state="readonly")
        self.attendence_combo["values"] = ("Status", "Present", "Absent")
        self.attendence_combo.current(0)
        self.attendence_combo.grid(row=4, column=1, padx=10, pady=10)

        # Button Frame
        self.btn_frame = Frame(self.attendence_frame, bd=2, relief=RIDGE, bg="white")
        self.btn_frame.place(x=0, y=230, width=680, height=69)

        self.imports_btn = Button(self.btn_frame, text="Import Attendence", command=self.importcsv, width=18, font=("times new roman", 12, "bold"))
        self.imports_btn.grid(row=0, column=0)

        self.export_btn = Button(self.btn_frame, text="Export Attendence", command=self.exportcsv, width=18, font=("times new roman", 12, "bold"))
        self.export_btn.grid(row=0, column=1)

        self.reset_btn = Button(self.btn_frame, text="Reset", command=self.reset, width=18, font=("times new roman", 12, "bold"))
        self.reset_btn.grid(row=0, column=2)

        self.update_btn = Button(self.btn_frame, text="Update", command=self.update_attendance, width=18, font=("times new roman", 12, "bold"))
        self.update_btn.grid(row=0, column=3)

        # Right Frame
        right_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="ATTENDENCE DETAILS", font=("times new roman", 25, "bold"))
        right_frame.place(x=750, y=10, width=720, height=610)

        img_right = Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img_right = img_right.resize((690, 120), Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img_right)
        lightened_image1 = enhancer.enhance(1.0)
        self.photoimg2 = ImageTk.PhotoImage(lightened_image1)

        f_label = Label(right_frame, image=self.photoimg2)
        f_label.place(x=10, y=10, width=690, height=150)

        TABLE_frame = LabelFrame(right_frame, bd=2, relief=RIDGE, text="ATTENDENCE", font=("times new roman", 18, "bold"))
        TABLE_frame.place(x=5, y=165, width=690, height=380)

        # Scrollbars
        scroll_x = ttk.Scrollbar(TABLE_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(TABLE_frame, orient=VERTICAL)

        self.attendencereport = ttk.Treeview(TABLE_frame, columns=("id", "rollno", "name", "dep", "time", "date", "attendence"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.attendencereport.xview)
        scroll_y.config(command=self.attendencereport.yview)

        self.attendencereport.heading("id", text="Student ID")
        self.attendencereport.heading("rollno", text="rollno")
        self.attendencereport.heading("name", text="Name")
        self.attendencereport.heading("dep", text="Department")
        self.attendencereport.heading("time", text="Time")
        self.attendencereport.heading("date", text="Date")
        self.attendencereport.heading("attendence", text="Attendence")
        
        self.attendencereport["show"] = "headings"

        self.attendencereport.column("id", width=100)
        self.attendencereport.column("rollno", width=100)
        self.attendencereport.column("name", width=100)
        self.attendencereport.column("dep", width=100)
        self.attendencereport.column("time", width=100)
        self.attendencereport.column("date", width=100)
        self.attendencereport.column("attendence", width=100)

        self.attendencereport.pack(fill=BOTH, expand=1)
        self.attendencereport.bind("<ButtonRelease>",self.get_cursor)

    def fetch_data(self, rows):
        self.attendencereport.delete(*self.attendencereport.get_children())
        for i in rows:
            self.attendencereport.insert("", END, values=i)

    def importcsv(self):
        global mydata
        try:
            fin = filedialog.askopenfilename(
                initialdir=os.getcwd(),
                title="Open CSV",
                filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),
                parent=self.root
            )
            if not fin:
                return
            with open(fin) as myfile:
                csvread = csv.reader(myfile, delimiter=",")
                mydata = list(csvread)
                self.fetch_data(mydata)
        except Exception as e:
            messagebox.showerror("Error", f"Unable to import CSV file. Error: {str(e)}", parent=self.root)

    def exportcsv(self):
        try:
            if not mydata:
                messagebox.showwarning("No Data", "No data to export", parent=self.root)
                return
            fin = filedialog.asksaveasfilename(
                initialdir=os.getcwd(),
                title="Save CSV",
                defaultextension=".csv",
                filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),
                parent=self.root
            )
            if not fin:
                return
            with open(fin, mode="w", newline="") as myfile:
                csvwriter = csv.writer(myfile)
                csvwriter.writerows(mydata)
            messagebox.showinfo("Export Successful", f"Data exported to {fin}", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Unable to export CSV file. Error: {str(e)}", parent=self.root)

    def reset(self):
        self.sid_entry.delete(0, END)
        self.name_entry.delete(0, END)
        self.dep_entry.delete(0, END)
        self.course_entry.delete(0, END)
        self.date_entry.delete(0, END)
        self.time_entry.delete(0, END)
        self.attendence_combo.current(0)
        self.fetch_data([])


    def get_cursor(self,event=""):
        cursorfocus=self.attendencereport.focus()
        content=self.attendencereport.item(cursorfocus)
        data=content["values"]

        self.var_sid.set(data[0]),
        self.var_name.set(data[1]),
        self.var_course.set(data[2]),
        self.var_dep.set(data[3]),
        self.var_time.set(data[4]),
        self.var_date.set(data[5]),
        self.var_attendence.set(data[6])
        


    def update_attendance(self):
        try:
            selected_item = self.attendencereport.selection()
            if not selected_item:
                messagebox.showwarning("No Selection", "Please select a record to update.", parent=self.root)
                return

            new_attendance = self.attendence_combo.get()
            if new_attendance == "Status":
                messagebox.showerror("Invalid Selection", "Please select a valid attendance status.", parent=self.root)
                return

            current_values = self.attendencereport.item(selected_item, "values")
            updated_values = (
                current_values[0],  # Student ID
                current_values[1],  # Name
                current_values[2],  # Department
                current_values[3],  # Course
                current_values[4],  # Date
                current_values[5],  # Time
                new_attendance       # Updated Attendance
            )
            self.attendencereport.item(selected_item, values=updated_values)

            # Update the `mydata` list
            row_index = self.attendencereport.index(selected_item)
            if 0 <= row_index < len(mydata):
                mydata[row_index] = updated_values
            else:
                messagebox.showwarning("Data Error", "Unable to update record in data list.", parent=self.root)

            messagebox.showinfo("Update Successful", "Attendance updated successfully.", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while updating attendance: {str(e)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = attendencedetails(root)
    root.mainloop()
