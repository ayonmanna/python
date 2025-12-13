import mysql.connector
dataBase = mysql.connector.connect(
  host ="localhost",
  user ="root",
  passwd ="W2002@gopal#"
)
cursorob=dataBase.cursor()
cursorob.execute("CREATE DATABASE mckv")
print("hi")
