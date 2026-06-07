from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk,ImageEnhance
from tkinter import messagebox
import mysql.connector

class examportal:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Exam Portal")
        
        #-----------variable---------------
        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_name=StringVar()
        self.var_back=StringVar()
        self.var_semester=StringVar()
        self.var_std_id=StringVar()
        self.var_section=StringVar()
        self.var_email=StringVar()
        self.var_backsub=StringVar()
        self.var_rollno=StringVar()

        #backgroundimage
        img1=Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\mainblock.png")
        img1=img1.resize((1530,790),Image.Resampling.LANCZOS)
        enhancer=ImageEnhance.Brightness(img1)
        lightened_image=enhancer.enhance(0.4)
        self.photoimg=ImageTk.PhotoImage(lightened_image)

        bg_label=Label(self.root,image=self.photoimg)
        bg_label.place(x=0,y=0,width=1530,height=790)

        #title
        title_lbl=Label(root,text="EXAM PORTAL",font=("times new roman",35,"bold"),fg="black")
        title_lbl.place(x=0,y=50,width=1530,height=45)

        #mainframe
        main_frame=Frame(bg_label,bd=6,bg="white")
        main_frame.place(x=15,y=110,width=1500,height=650)
        
        #left labelframe
        left_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text="STUDENT EXAM DETAIL", font =("times new roman",25,"bold"))
        left_frame.place(x=10,y=5,width=710,height=620)

        img_left=Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\mainblock.png")
        img_left=img_left.resize((690,120),Image.Resampling.LANCZOS)
        enhancer=ImageEnhance.Brightness(img_left)
        lightened_image=enhancer.enhance(1.0)
        self.photoimg1=ImageTk.PhotoImage(lightened_image)

        f_label=Label(left_frame,image=self.photoimg1)
        f_label.place(x=10,y=10,width=690,height=150)

        # course details
        course_details_frame=LabelFrame(left_frame,bd=2,relief=RIDGE,text="COURSE DETAILS",font=("times new roman",18,"bold"))
        course_details_frame.place(x=10,y=160,width=690,height=130)

        #department
        dep_label=Label(course_details_frame,text="Department",font=("times new roman",12,"bold"))
        dep_label.grid(row=0,column=0,padx=10)

        dep_combo=ttk.Combobox(course_details_frame,textvariable=self.var_dep,font=("times new roman",12,"bold"),width=25,state="readonly")
        dep_combo["values"]=("select department","Computer Science and Engineering","Mechanical Engineering","Civil Engineering","Electrical Engineering")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=10)

        #course
        course_label=Label(course_details_frame,text="Course",font=("times new roman",12,"bold"))
        course_label.grid(row=0,column=2,padx=20)

        course_combo=ttk.Combobox(course_details_frame,textvariable=self.var_course,font=("times new roman",12,"bold"),width=25,state="readonly")
        course_combo["values"]=("select course"," Bachelors of technology","Diploma","BSc","Master of technology")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=10,pady=10)

        #semester
        sem_label=Label(course_details_frame,text="Semester",font=("times new roman",12,"bold"))
        sem_label.grid(row=1,column=0,padx=10)

        sem_combo=ttk.Combobox(course_details_frame,textvariable=self.var_semester,font=("times new roman",12,"bold"),width=25,state="readonly")
        sem_combo["values"]=("select semester","1","2","3","4","5","6","7","8")
        sem_combo.current(0)
        sem_combo.grid(row=1,column=1,padx=2,pady=10)

        #back
        back_label= back_label=Label(course_details_frame,text="Backlog",font=("times new roman",12,"bold"))
        back_label.grid(row=1,column=2,padx=20)

        back_combo=ttk.Combobox(course_details_frame,textvariable=self.var_back,font=("times new roman",12,"bold"),width=25,state="readonly")
        back_combo["values"]=("select backlog","Yes","No")
        back_combo.current(0)
        back_combo.grid(row=1,column=3,padx=10,pady=10)

        # student details
        student_details_frame=LabelFrame(left_frame,bd=2,relief=RIDGE,text="STUDENT DETAILS",font=("times new roman",18,"bold"))
        student_details_frame.place(x=10,y=290,width=690,height=290)

        #student id
        std_id_label=Label(student_details_frame,text="Student ID",font=("times new roman",12,"bold"))
        std_id_label.grid(row=0,column=0,padx=10)

        std_id_entry=ttk.Entry(student_details_frame,textvariable=self.var_std_id,font=("times new roman",12,"bold"),width=25)
        std_id_entry.grid(row=0,column=1,padx=2,pady=10)

        #name
        name_label=Label(student_details_frame,text="Name",font=("times new roman",12,"bold"))
        name_label.grid(row=0,column=2,padx=20)

        name_entry=ttk.Entry(student_details_frame,textvariable=self.var_name,font=("times new roman",12,"bold"),width=25)
        name_entry.grid(row=0,column=3,padx=10,pady=10)

        #section
        section_label=Label(student_details_frame,text="Section",font=("times new roman",12,"bold"))
        section_label.grid(row=1,column=0,padx=10)

        section_combo=ttk.Combobox(student_details_frame,textvariable=self.var_section,font=("times new roman",12,"bold"),width=25,state="readonly")
        section_combo["values"]=("select section","A","B","C","D")
        section_combo.current(0)
        section_combo.grid(row=1,column=1,padx=2,pady=10)

        #email
        email_label=Label(student_details_frame,text="Email",font=("times new roman",12,"bold"))
        email_label.grid(row=1,column=2,padx=20)

        email_entry=ttk.Entry(student_details_frame,textvariable=self.var_email,font=("times new roman",12,"bold"),width=25)
        email_entry.grid(row=1,column=3,padx=10,pady=10)

        #back subject
        backsub_label=Label(student_details_frame,text="Back Subject",font=("times new roman",12,"bold"))
        backsub_label.grid(row=2,column=0,padx=10)

        backsub_entry=ttk.Entry(student_details_frame,textvariable=self.var_backsub,font=("times new roman",12,"bold"),width=25)
        backsub_entry.grid(row=2,column=1,padx=2,pady=10)

        #roll number
        rollno_label=Label(student_details_frame,text="Roll Number",font=("times new roman",12,"bold"))
        rollno_label.grid(row=2,column=2,padx=20)

        rollno_entry=ttk.Entry(student_details_frame,textvariable=self.var_rollno,font=("times new roman",12,"bold"),width=25)
        rollno_entry.grid(row=2,column=3,padx=10,pady=10)

        #right labelframe
        right_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text="STUDENT EXAM DETAILS", font =("times new roman",25,"bold"))
        right_frame.place(x=750,y=5,width=720,height=610)

        img_right=Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img_right=img_right.resize((690,120),Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img_right)
        lightened_image1 = enhancer.enhance(1.0)
        self.photoimg2=ImageTk.PhotoImage(lightened_image1)

        f_label=Label(right_frame,image=self.photoimg2)
        f_label.place(x=10,y=10,width=690,height=150)

        #button frame
        button_frame=Frame(student_details_frame,bd=2,relief=RIDGE)
        button_frame.place(x=0,y=180,width=690,height=69)

        #save button
        save_button=Button(button_frame,text="Save",command=self.add_data,width=18,font=("times new roman",12,"bold"))
        save_button.grid(row=0,column=0)

        #update button
        update_button=Button(button_frame,text="Update",command=self.update_data,width=18,font=("times new roman",12,"bold"))
        update_button.grid(row=0,column=1)

        #delete button
        delete_button=Button(button_frame,text="Delete",command=self.delete_data,width=18,font=("times new roman",12,"bold"))
        delete_button.grid(row=0,column=2)

        #reset button
        reset_button=Button(button_frame,text="Reset",command=self.reset_data,width=18,font=("times new roman",12,"bold"))
        reset_button.grid(row=0,column=3)

        #search frame
        search_frame=LabelFrame(right_frame,bd=2,relief=RIDGE,text="SEARCH STUDENT",font=("times new roman",18,"bold"))
        search_frame.place(x=10,y=160,width=690,height=70)

        search_label=Label(search_frame,text="SEARCH BY ",font=("times new roman",12,"bold"))
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)
        
        self.search_combo=ttk.Combobox(search_frame,font=("times new roman",12,"bold"),width=15,state="readonly")
        self.search_combo["values"]=("select","Name","Student ID","Course")
        self.search_combo.current(0)
        self.search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        self.entry_btn=ttk.Entry(search_frame,text="Search",width=14,font=("times new roman",12,"bold"))
        self.entry_btn.grid(row=0,column=2,padx=5,pady=5)

        search_btn=Button(search_frame,text="Search",command=self.search_data,width=14,font=("times new roman",12,"bold"))
        search_btn.grid(row=0,column=3,padx=5,pady=5)

       
        #table frame
        table_frame=Frame(right_frame,bd=2,relief=RIDGE)
        table_frame.place(x=10,y=240,width=690,height=300)

        #scroll bar
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        #table
        self.student_table=ttk.Treeview(table_frame,columns=("dep","course","semester","back","std_id","name","section","email","backsub","rollno"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("dep",text="Department")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("semester",text="Semester")
        self.student_table.heading("back",text="Backlog")
        self.student_table.heading("std_id",text="Student ID")
        self.student_table.heading("name",text="Name")
        self.student_table.heading("section",text="Section")
        self.student_table.heading("email",text="Email")
        self.student_table.heading("backsub",text="Back Subject")
        self.student_table.heading("rollno",text="Roll Number")

        self.student_table["show"]="headings"

        self.student_table.pack(fill=BOTH,expand=1)

        self.fetch_data()

    def add_data(self):
        if self.var_dep.get()=="" or self.var_course.get()=="" or self.var_semester.get()=="" or self.var_back.get()=="" or self.var_std_id.get()=="" or self.var_name.get()=="" or self.var_section.get()=="" or self.var_email.get()=="" or self.var_backsub.get()=="" or self.var_rollno.get()=="":
            messagebox.showerror("Error","All fields are required")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Shreya@2024",database="examportal")
            my_cursor=conn.cursor()
            my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                        self.var_dep.get(),
                                                                                        self.var_course.get(),
                                                                                        self.var_semester.get(),
                                                                                        self.var_back.get(),
                                                                                        self.var_std_id.get(),
                                                                                        self.var_name.get(),
                                                                                        self.var_section.get(),
                                                                                        self.var_email.get(),
                                                                                        self.var_backsub.get(),
                                                                                        self.var_rollno.get()
                                                                                        ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Success","Student has been added successfully")

    def update_data(self):
        if self.var_dep.get()=="" or self.var_course.get()=="" or self.var_semester.get()=="" or self.var_back.get()=="" or self.var_std_id.get()=="" or self.var_name.get()=="" or self.var_section.get()=="" or self.var_email.get()=="" or self.var_backsub.get()=="" or self.var_rollno.get()=="":
            messagebox.showerror("Error","All fields are required")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Shreya@2024",database="examportal")
            my_cursor=conn.cursor()
            my_cursor.execute("update student set Department=%s,Course=%s,Semester=%s,Backlog=%s,Name=%s,Section=%s,Email=%s,Back_Subject=%s,Roll_Number=%s where Student_ID=%s",(
                                                                                        self.var_dep.get(),
                                                                                        self.var_course.get(),
                                                                                        self.var_semester.get(),
                                                                                        self.var_back.get(),
                                                                                        self.var_name.get(),
                                                                                        self.var_section.get(),
                                                                                        self.var_email.get(),
                                                                                        self.var_backsub.get(),
                                                                                        self.var_rollno.get(),
                                                                                        self.var_std_id.get()
                                                                                        ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Success","Student has been updated successfully")

    def delete_data(self):
        if self.var_std_id.get()=="":
            messagebox.showerror("Error","Student ID is required")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Shreya@2024",database="examportal")
            my_cursor=conn.cursor()
            sql="delete from student where Student_ID=%s"
            val=(self.var_std_id.get(),)
            my_cursor.execute(sql,val)
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Success","Student has been deleted successfully")

    def reset_data(self):
        self.var_dep.set("")
        self.var_course.set("")
        self.var_semester.set("")
        self.var_back.set("")
        self.var_std_id.set("")
        self.var_name.set("")
        self.var_section.set("")
        self.var_email.set("")
        self.var_backsub.set("")
        self.var_rollno.set("")

    def search_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="Shreya@2024", database="examportal")
        my_cursor = conn.cursor()

        search_by = self.search_combo.get()
        search_value = self.entry_btn.get()

        if search_by == "select":
            messagebox.showerror("Error", "Please select a search field")
        elif search_value == "":
            messagebox.showerror("Error", "Please enter a search value")
        else:
            if search_by == "Name":
                my_cursor.execute("SELECT * FROM student WHERE LOWER(Name) LIKE %s", ('%' + search_value.lower() + '%',))
            elif search_by == "Student ID":
                my_cursor.execute("SELECT * FROM student WHERE Student_ID LIKE %s", ('%' + search_value + '%',))
            elif search_by == "Course":
                my_cursor.execute("SELECT * FROM student WHERE Course LIKE %s", ('%' + search_value + '%',))

            rows = my_cursor.fetchall()
            if len(rows) == 0:
                messagebox.showerror("Error", "No student found")
            else:
                self.student_table.delete(*self.student_table.get_children())
                for i in rows:
                    self.student_table.insert("", END, values=i)
        conn.close()

    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Shreya@2024",database="examportal")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in rows:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()

if __name__=="__main__":
    root=Tk()
    obj=examportal(root)
    root.mainloop()

