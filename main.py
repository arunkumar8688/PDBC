import mysql.connector

dbC = mysql.connector.connect(
    host = "localhost",
    user = "root",
    database = "d12_pdbc",
    password = "Arun@18082000"
)

tableCreationQuery = """
create table if not exists employees(
    id int primary key,
    name varchar(50),
    age int,
    email varchar(50) not null unique,
    salary decimal(10,2) not null
    )
"""

print("DB Connected Successfully.....")

cursor__=dbC.cursor()

cursor__.execute(tableCreationQuery)

while True :
    print("1 . Add Employee ")
    print("2 . Read Employee ")
    print("3 . Update Employee ")
    print("4 . Delete Employee ")
    print("5 . Exit ")

    o = int(input("Enter Your Choice :-- "))

    if o == 1 :
        i = int(input("Enter ID Here :-- "))
        n = input("Enter Name Here :-- ")
        a = int(input("Enter Age Here :-- "))
        e = input("Enter E-mail Here :-- ")
        s = float(input("Enter Salary Here :-- "))
        queryInsertingEmp = "insert into employees(id,name,age,email,salary) values (%s,%s,%s,%s,%s)"
        data = (i,n,a,e,s)
        cursor__.execute(queryInsertingEmp,data)
        dbC.commit()
        print("Employee Added Successfully.....")
    
    elif o == 2 :
        queryReadingEmp = "select * from employees"
        cursor__.execute(queryReadingEmp)
        data =  cursor__.fetchall()
        for i in data :
            print(i[1],i[2],i[3],i[4])
        
    elif o == 3 :
        queryReadingEmp = "select * from employees"
        cursor__.execute(queryReadingEmp)
        data = cursor__.fetchall()
        for i in data : 
            print(i[0],i[1],i[2],i[3],i[4])

        id = int(input("Enter Emp ID To Update The Details Of Emp :-- "))
        idTobeUpdated = int(input("Enter ID Here To Update :-- "))
        ag = int(input("Enter Age Here :-- "))
        sal = float(input("Enter Salary Here :-- "))

        queryUpdateEmp = "update employees set salary = %s, age = %s, id = %s where id = %s"
        data = (sal,ag,idTobeUpdated,id)
        cursor__.execute(queryUpdateEmp,data)
        dbC.commit()


        print("Employee Updated Successfully.....")

    elif o == 4:
        queryReadingEmp = "select * from employees"
        cursor__.execute(queryReadingEmp)
        data = cursor__.fetchall()
        for i in data : 
            print(i[0],i[1],i[2],i[3],i[4])

        print("Choose ID To Delete Emp : ")
        id = int(input("Enter ID To Delete Emp :-- "))
        queryDeleteEmp = "delete from employees where id = %s"
        data = (id, )
        cursor__.execute(queryDeleteEmp,data)
        dbC.commit()

        print("Employee Deleted Successfully.....")

    else : 
        break;