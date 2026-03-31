import sqlite3

# Connecting to sqlite database
connection_obj = sqlite3.connect('geek.db')

# cursor object
cursor_obj = connection_obj.cursor()

connection_obj.execute("""CREATE TABLE IF NOT EXISTS GEEK(
  Email varchar(255),
  First_Name varchar(50),
  Last_Name varchar(50),
  Score int
  );""")

connection_obj.execute(
    """INSERT INTO GEEK (Email,First_Name,Last_Name,Score) VALUES ("geekk1@gmail.com","Geek1","Lastname",25)""")
connection_obj.execute(
    """INSERT INTO GEEK (Email,First_Name,Last_Name,Score) VALUES ("geekk2@gmail.com","Geek2","Lastname",15)""")
connection_obj.execute(
    """INSERT INTO GEEK (Email,First_Name,Last_Name,Score) VALUES ("geekk3@gmail.com","Geek3","Lastname",36)""")
connection_obj.execute(
    """INSERT INTO GEEK (Email,First_Name,Last_Name,Score) VALUES ("geekk4@gmail.com","Geek4","Lastname",27)""")
connection_obj.execute(
    """INSERT INTO GEEK (Email,First_Name,Last_Name,Score) VALUES ("geekk5@gmail.com","Geek5","Lastname",40)""")
connection_obj.execute(
    """INSERT INTO GEEK (Email,First_Name,Last_Name,Score) VALUES ("geekk6@gmail.com","Geek6","Lastname",36)""")
connection_obj.execute(
    """INSERT INTO GEEK (Email,First_Name,Last_Name,Score) VALUES ("geekk7@gmail.com","Geek7","Lastname",27)""")

connection_obj.commit()

# Close the connection
connection_obj.close()