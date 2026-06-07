create database db;
use db;
create table student(
dep varchar(45),
course varchar(45),
years varchar(45),
sem varchar(45),
sid int primary key,
sname varchar(56),
email varchar(45),
address varchar(45),
phone int);
alter table student add section varchar(78);
alter table student add rollno varchar(78);

alter table student modify  phone  varchar(23);

CREATE DATABASE examportal;

USE examportal;

CREATE TABLE student (
  Department VARCHAR(255) NOT NULL,
  Course VARCHAR(255) NOT NULL,
  Semester VARCHAR(255) NOT NULL,
  Backlog VARCHAR(255) NOT NULL,
  Student_ID VARCHAR(255) NOT NULL,
  Name VARCHAR(255) NOT NULL,
  Section VARCHAR(255) NOT NULL,
  Email VARCHAR(255) NOT NULL,
  Back_Subject VARCHAR(255) NOT NULL,
  Roll_Number VARCHAR(255) NOT NULL,
  PRIMARY KEY (Student_ID)
);





