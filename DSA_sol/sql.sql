create database if not exists college;
use college;

create table if not exists lists(
rollno int primary key,
name varchar(50),
marks int not null,
grade varchar(5),
city varchar(20)
);

INSERT INTO lists
(rollno, name, marks, grade, city)
VALUES
(101, "anil", 78, "C", "Pune"),
(102, "bhumika", 93, "A", "Mumbai"),
(103, "chetan", 85, "B", "Mumbai"),
(104, "dhruv", 96, "A", "Delhi"),
(105, "emanuel", 12, "F", "Delhi"),
(106, "farah", 82, "B", "Delhi");

select * from lists;
select name , marks from lists;
select distinct grade from lists; 
select * from lists where marks > 90;
select * from lists where city = "Delhi" and  marks %2 = 0;
select * from lists where city = "Delhi" or marks %2 = 0;
select * from lists where city = "Delhi" and marks between 20 and 90;
select * from lists where city in ("delhi" , "pune");
select * from lists where city not in ("delhi" , "pune");
select * from lists limit 2;
select * from lists  where city in ("Delhi") limit 2;
select * from lists order by marks ASC limit 1; 
select * from lists order by city DESC;
select max(marks) from lists ;
select avg(marks) from lists ;
select count(city) from lists;
select city , count(name) from lists group by city;
select city , count(name) from lists group by city limit 2;
Insert into lists
values
(107,"Sanskar",35,"D","Delhi");
select city ,avg(marks) from lists group by city;
select city ,avg(marks) from lists group by city order by avg(marks) DESC;
select grade,count(name) from lists group by grade order by grade ;
select city, count(name) from lists group by city having max(marks) > 90;
select name from lists where city = ("Delhi") and grade = "A";
select city from lists where grade = "A" group by city having max(marks) > 10;

SET sql_safe_updates = 0;
update lists
set grade = "O"
where grade = "A";


select * from lists;