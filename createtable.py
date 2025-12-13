import mysql.connector
dataBase=mysql.connector.connect(
    host="localhost",
    user="root",
    password="W2002@gopal#",
    database="mckv"
)
crtobj=dataBase.cursor()
# create a table name student record
student_record="""CREATE TABLE STUDENT(
                  NAME VARCHAR(20) NOT NULL,
                  BRANCH VARCHAR(10),
                  ROLL INT NOT NULL)"""
crtobj.execute(student_record)
dataBase.close()
print("l")
