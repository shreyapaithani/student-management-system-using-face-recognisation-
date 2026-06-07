from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk,ImageEnhance
from tkinter import messagebox
import mysql.connector
import cv2

class Student :
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Portal")
        #-----------variable---------------

        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_name=StringVar()
        self.var_year=StringVar()
        self.var_semester=StringVar()
        self.var_std_id=StringVar()
        self.var_section=StringVar()
        self.var_email=StringVar()
        self.var_phoneno=StringVar()
        self.var_address=StringVar()
        self.var_rollno=StringVar()
        



        #background image
        img=Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img=img.resize((1530,790),Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img)
        lightened_image = enhancer.enhance(0.4)
        self.photoimg=ImageTk.PhotoImage(lightened_image)
        
        bg_label=Label(self.root,image=self.photoimg)
        bg_label.place(x=0,y=0,width=1530,height=790)

        #title
        title_lbl=Label(root,text="STUDENT DETAILS ",font=("times new roman",35," bold"),fg="black")
        title_lbl.place(x=0,y=50,width=1530,height=45)


        main_frame=Frame(bg_label,bd=6,bg="white")
        main_frame.place(x=15,y=116,width=1500,height=650)

        #left labelframe
        left_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text="STUDENT DETAIL",font=("times new roman",25,"bold"))
        left_frame.place(x=10,y=5,width=710,height=620)

        img_left=Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img_left=img_left.resize((690,120),Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img_left)
        lightened_image = enhancer.enhance(1.0)
        self.photoimg1=ImageTk.PhotoImage(lightened_image)

        f_label=Label(left_frame,image=self.photoimg1)
        f_label.place(x=10,y=10,width=690,height=150)

        #current course
        current_course_frame=LabelFrame(left_frame,bd=2,relief=RIDGE,text="CURRENT COURSE",font=("times new roman",18,"bold"))
        current_course_frame.place(x=10,y=160,width=690,height=130)

        #department
        dep_label=Label(current_course_frame,text="Department",font=("times new roman",12,"bold"))
        dep_label.grid(row=0,column=0,padx=10)

        dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman",12,"bold"),width=25,state="readonly")
        dep_combo["values"]=("select department","Computer Science and Engineering","Mechanical Engineering","Civil Engineering","Electrical Engineering")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=10)

        #course
        course_label=Label(current_course_frame,text="Course",font=("times new roman",12,"bold"))
        course_label.grid(row=0,column=2,padx=20)

        course_combo=ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman",12,"bold"),width=25,state="readonly")
        course_combo["values"]=("select course"," Bachelors of technology","Diploma","BSc","Master of technology")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=10,pady=10)
        
        #year
        year_label=Label(current_course_frame,text="Year",font=("times new roman",12,"bold"))
        year_label.grid(row=1,column=0,padx=10)

        year_combo=ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman",12,"bold"),width=25,state="readonly")
        year_combo["values"]=("select year","First","Second","Third","Fourth")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=2,pady=10)

        #semester
        sem_label=Label(current_course_frame,text="Semester",font=("times new roman",12,"bold"))
        sem_label.grid(row=1,column=2,padx=20)

        sem_combo=ttk.Combobox(current_course_frame,textvariable=self.var_semester,font=("times new roman",12,"bold"),width=25,state="readonly")
        sem_combo["values"]=("select semester","1","2","3","4","5","6","7","8")
        sem_combo.current(0)
        sem_combo.grid(row=1,column=3,padx=10,pady=10)


        #class student info
        student_frame=LabelFrame(left_frame,bd=2,relief=RIDGE,text="STUDENT INFORMATION",font=("times new roman",18,"bold"))
        student_frame.place(x=10,y=290,width=690,height=290)

        #student id
        sid_label=Label(student_frame,text="Student ID",font=("times new roman",12,"bold"))
        sid_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)
        sid_entry=ttk.Entry(student_frame,textvariable=self.var_std_id,width=20,font=("times new roman",12,"bold"))
        sid_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        #name
        sname_label=Label(student_frame,text="Student Name",font=("times new roman",12,"bold"))
        sname_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)
        sname_entry=ttk.Entry(student_frame,textvariable=self.var_name,width=20,font=("times new roman",12,"bold"))
        sname_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)
        
        #class
        section_label=Label(student_frame,text="Section",font=("times new roman",12,"bold"))
        section_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)
        section_entry=ttk.Entry(student_frame,textvariable=self.var_section,width=20,font=("times new roman",12,"bold"))
        section_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        #rollno
        rollno_label=Label(student_frame,text="Student RNo.",font=("times new roman",12,"bold"))
        rollno_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)
        rollno_entry=ttk.Entry(student_frame,textvariable=self.var_rollno,width=20,font=("times new roman",12,"bold"))
        rollno_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        #email
        email_label=Label(student_frame,text="Student Email",font=("times new roman",12,"bold"))
        email_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)
        email_entry=ttk.Entry(student_frame,textvariable=self.var_email,width=20,font=("times new roman",12,"bold"))
        email_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        #phone number
        phone_label=Label(student_frame,text="Student phone no",font=("times new roman",12,"bold"))
        phone_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)
        phone_entry=ttk.Entry(student_frame,textvariable=self.var_phoneno,width=20,font=("times new roman",12,"bold"))
        phone_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        #address
        address_label=Label(student_frame,text="Address",font=("times new roman",12,"bold"))
        address_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)
        address_entry=ttk.Entry(student_frame,textvariable=self.var_address,width=20,font=("times new roman",12,"bold"))
        address_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)
        
        

        #button frame
        btn_frame=Frame(student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place( x=0,y=180,width=680,height=69)


        save_btn=Button(btn_frame,text="Save",command=self.add_data,width=18,font=("times new roman",12,"bold"))
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=18,font=("times new roman",12,"bold"))
        update_btn.grid(row=0,column=1)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=18,font=("times new roman",12,"bold"))
        reset_btn.grid(row=0,column=2)

        delete_btn=Button(btn_frame,text="Delete",command=self.delete_data,width=18,font=("times new roman",12,"bold"))
        delete_btn.grid(row=0,column=3)


        


        #right label frame
        right_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text="STUDENT DATABASE",font=("times new roman",25,"bold"))
        right_frame.place(x=750,y=10,width=720,height=610)

        img_right=Image.open(r"C:\Users\stl14\OneDrive\Documents\face attendence system\college_image\clg.jpg")
        img_right=img_right.resize((690,120),Image.Resampling.LANCZOS)
        enhancer = ImageEnhance.Brightness(img_right)
        lightened_image1 = enhancer.enhance(1.0)
        self.photoimg2=ImageTk.PhotoImage(lightened_image1)

        f_label=Label(right_frame,image=self.photoimg2)
        f_label.place(x=10,y=10,width=690,height=150)

        #searching......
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

        search_btn=Button(search_frame,text="Search",width=14,command=self.search_data,font=("times new roman",12,"bold"))
        search_btn.grid(row=0,column=3,padx=5,pady=5)

        show_btn=Button(search_frame,text="Show All",width=14,command=self.show_all,font=("times new roman",12,"bold"))
        show_btn.grid(row=0,column=4,padx=5,pady=5)

        #-----table------
        table_frame=Frame(right_frame,bd=2,relief=RIDGE)
        table_frame.place(x=10,y=240,width=690,height=300)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,columns=("DEPT","COURSE","YEAR","SEM","STUDENT ID","NAME","EMAIL","ADDRESS","PHONE NO","SECTION","ROLL NO"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)


        self.student_table.heading("DEPT",text="Department")
        self.student_table.heading("COURSE",text="course")
        self.student_table.heading("YEAR",text="Year")
        self.student_table.heading("SEM",text="sem")
        self.student_table.heading("STUDENT ID",text="student id")
        self.student_table.heading("NAME",text="student name")
        self.student_table.heading("EMAIL",text="email")
        self.student_table.heading("ADDRESS",text="address")
        self.student_table.heading("PHONE NO",text="phone no")
        self.student_table.heading("SECTION",text="section")
        self.student_table.heading("ROLL NO",text="roll no")
        self.student_table["show"]="headings"

        self.student_table.column("DEPT",width=100)
        self.student_table.column("COURSE",width=100)
        self.student_table.column("YEAR",width=100)
        self.student_table.column("SEM",width=100)
        self.student_table.column("STUDENT ID",width=100)
        self.student_table.column("NAME",width=100)
        self.student_table.column("EMAIL",width=100)
        self.student_table.column("ADDRESS",width=100)
        self.student_table.column("PHONE NO",width=100)
        self.student_table.column("SECTION",width=100)
        self.student_table.column("ROLL NO",width=100)


        
        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()

    #--------------- save fuction------------------
    def add_data(self):
        if self.var_dep.get()=="Select Department"or self.var_name.get()==""or self.var_std_id.get()=="" :
            messagebox.showerror("Error","All feilds are necessary",parent=self.root)     
        else:
            try:
                conn=mysql.connector.connect(host ="localhost",username="root",password="Shreya@2024",database="db")
                mycursor=conn.cursor()
                mycursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                        self.var_dep.get(),
                                                                                                        self.var_course.get(),
                                                                                                        self.var_year.get(),
                                                                                                        self.var_semester.get(),
                                                                                                        self.var_std_id.get(),
                                                                                                        self.var_name.get(),
                                                                                                        self.var_email.get(),
                                                                                                        self.var_address.get(),
                                                                                                        self.var_phoneno.get(),
                                                                                                        self.var_section.get(),
                                                                                                        self.var_rollno.get()
                                                                                                       
                                                                                                        ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student details has been added",parent =self.root)         
            except Exception as es:
                messagebox.showerror("Error",f"Due to :{str(es)}",parent =self.root)         


    #---------------------------fetch from database--------------------     
    def fetch_data(self):
        conn=mysql.connector.connect(host ="localhost",username="root",password="Shreya@2024",database="db")
        mycursor=conn.cursor()
        mycursor.execute("select * from student")     
        data=mycursor.fetchall()


        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END, values=i)
            conn.commit()
        conn.close()                                                                             

#-------------------------getcursor-------------------
    def get_cursor(self,event=""):
        cursorfocus=self.student_table.focus()
        content=self.student_table.item(cursorfocus)
        data=content["values"]

        self.var_dep.set(data[0]),
        self.var_course.set(data[1]),
        self.var_year.set(data[2]),
        self.var_semester.set(data[3]),
        self.var_std_id.set(data[4]),
        self.var_name.set(data[5]),
        self.var_email.set(data[6]),
        self.var_address.set(data[7]),
        self.var_phoneno.set(data[8]),
        self.var_section.set(data[9]),
        self.var_rollno.set(data[10])

#-------------------------update button----------------------------
    def update_data(self):
        if self.var_dep.get()=="Select Department"or self.var_name.get()==""or self.var_std_id.get()=="" :
            messagebox.showerror("Error","All feilds are necessary",parent=self.root)     
        else:
            try:
                update=messagebox.askyesno("update","Do you want to update student detail",parent=self.root)
                if update>0:
                    conn=mysql.connector.connect(host ="localhost",username="root",password="Shreya@2024",database="db")
                    mycursor=conn.cursor()
                    mycursor.execute("update student set dep=%s,course=%s,years=%s,sem=%s,sname=%s,email=%s,address=%s,phone=%s,sec=%s,rollno=%s where sid=%s",(
                                                                                                        self.var_dep.get(),
                                                                                                        self.var_course.get(),
                                                                                                        self.var_year.get(),
                                                                                                        self.var_semester.get(),
                                                                                                        self.var_name.get(),
                                                                                                        self.var_email.get(),
                                                                                                        self.var_address.get(),
                                                                                                        self.var_phoneno.get(),
                                                                                                       
                                                                                                        self.var_section.get(),
                                                                                                        self.var_rollno.get(),
                                                                                                        self.var_std_id.get() ))
                else:
                    if  not update:
                        return  
                messagebox.showinfo("Success","Student detail updated",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"due to{str(es)}",parent=self.root)          

#-----------------------delete button------------------------------
    def delete_data(self):
        if self.var_std_id.get()=="":
                messagebox.showerror("error","student id required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("delete","Do you want to delete student detail",parent=self.root)
                if delete>0:
                    conn=mysql.connector.connect(host ="localhost",username="root",password="Shreya@2024",database="db")
                    mycursor=conn.cursor()
                    sql="delete from student where sid=%s"
                    val=(self.var_std_id.get(),)
                    mycursor.execute(sql,val)
                else:
                    if not delete:
                        return 

                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student detail deleted",parent=self.root)


            except Exception as es:
                messagebox.showerror("Error",f"due to{str(es)}",parent=self.root)    

#------------------------------reset button--------------------------------
    def reset_data(self):
        self.var_dep.set("select department")
        self.var_course.set("select course")
        self.var_year.set("select year")
        self.var_semester.set("select sem")
        self.var_std_id.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_address.set("")
        self.var_phoneno.set("")
        self.var_section.set("")
        self.var_rollno.set("")
                
    def search_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="Shreya@2024", database="db")
        my_cursor = conn.cursor()

        search_by = self.search_combo.get()
        search_value = self.entry_btn.get()

        if search_by == "select":
            messagebox.showerror("Error", "Please select a search field")
        elif search_value == "":
            messagebox.showerror("Error", "Please enter a search value")
        else:
            if search_by == "Name":
                my_cursor.execute("SELECT * FROM student WHERE LOWER(sname) LIKE %s", ('%' + search_value.lower() + '%',))
            elif search_by == "Student ID":
                my_cursor.execute("SELECT * FROM student WHERE sid LIKE %s", ('%' + search_value + '%',))
            elif search_by == "Course":
                my_cursor.execute("SELECT * FROM student WHERE course LIKE %s", ('%' + search_value + '%',))

            rows = my_cursor.fetchall()
            if len(rows) == 0:
                messagebox.showerror("Error", "No student found")
            else:
                self.student_table.delete(*self.student_table.get_children())
                for i in rows:
                    self.student_table.insert("", END, values=i)
        conn.close()


    def show_all(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="Shreya@2024", database="db")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT * FROM student")
        rows = my_cursor.fetchall()
        self.student_table.delete(*self.student_table.get_children())
        for i in rows:
            self.student_table.insert("", END, values=i)
        conn.close()
            

   



if __name__=="__main__":
    root=Tk()
    obj=Student(root)
    root.mainloop()       