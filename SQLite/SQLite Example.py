#sqlite3 example
import sqlite3;
with sqlite3.connect("company.db") as db:
    cursor = db.cursor();

def print_data():
    for x in cursor.fetchall():
        print(x);

#Create database;
cursor.execute("""CREATE TABLE IF NOT EXISTS employees(
id integer PRIMARY KEY,
name text NOT NULL,
dept text NOT NULL,
salary integer)""");

#Insert New Data from code;
cursor.execute("""INSERT INTO employees(id,name,dept,salary) VALUES("1","Bob","Sales","25000")""");
db.commit();

#Inser New Data from input;
newID = input("Enter ID number: ");
newName = input("Enter name: ");
newDept = input("Enter department: ");
newSalary = input("Enter salary: ");
cursor.execute("""INSERT INTO employees(id,name,dept,salary) VALUES(?,?,?,?)""",(newID,newName,newDept,newSalary));
db.commit();

#Print all data in a line;
cursor.execute("SELECT * FROM employees");
print(cursor.fetchall());

#Print data separately;
for x in cursor.fetchall():
    print(x);

#Print data ordered by name:
cursor.execute("SELECT * FROM employees ORDER BY name");
print("Name");
print_data();

#Selects data where the salary is over 20000;
cursor.execute("SELECT * FROM employees WHERE salary > 20000");
print("Salary");
print_data();

#Selects data where the department is "Sales";
cursor.execute("SELECT * FROM employees WHERE dept='Sales'");
print("Department");
print_data();

#Selects ID,Name and Salary;
cursor.execute("SELECT id,name,salary FROM employees");
print("ID,NAME AND SALARY");
print_data();

#Selects input;
whichDept = input("Enter a department: ");
cursor.execute("SELECT * FROM employees WHERE dept=?",[whichDept]);
print_data();
    
#Update a value via id;
cursor.execute("UPDATE employees SET name = 'Tony' WHERE id=1");
db.commit();
print_data();

#Delete Employee via id;
cursor.execute("DELETE FROM employees WHERE id=1")
print_data();