#Program 1 Question 139;
import sqlite3;
with sqlite3.connect("PhoneBook.db") as db:
    cursor = db.cursor();

def print_data():
    for x in cursor.fetchall():
        print(x);

cursor.execute("""CREATE TABLE IF NOT EXISTS Names(
ID integer PRIMARY KEY,
FirstName text NOT NULL,
Surname text NOT NULL,
PhoneNumber text NOT NULL)""");

cursor.execute("""INSERT INTO Names(ID,FirstName,Surname,PhoneNumber)
VALUES
("1","Simon","Howels","01223 349752"),
("2","Karen","Phillips","01954 295773"),
("3","Darren","Smith","01583 749012"),
("4","Anne","Jones","01323 567322"),
("5","Mark","Smith","01223 855534")
""");
db.commit();

cursor.execute("SELECT * FROM Names");
print_data();