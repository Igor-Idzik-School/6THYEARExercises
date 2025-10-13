#Program 2 Q140
#Initialize SQL DB and imports
import sqlite3;
import os;
with sqlite3.connect("PhoneBook.db") as db:
    cursor = db.cursor();

#Functions
    
#Reset Function at the end of each choice;
def reset():
    mk = input("Press Enter to return");
    os.system("cls");
    print("\n");
    choice = "invalid";
    return choice;

#Function for choice 1; which prints each line from the db
def view():
    cursor.execute("SELECT * FROM Names");
    for x in cursor.fetchall():
        print(x);        

#Function for choice 2; which lets you add a new line of data into the database
def addLine(fname,sname,pnum):
    cursor.execute("SELECT max(ID) FROM Names");
    maxID = str((cursor.fetchone()[0]) + 1);
    cursor.execute("""INSERT INTO Names(ID,FirstName,Surname,PhoneNumber)
    VALUES (?,?,?,?)""",(maxID,fname,sname,pnum));
    db.commit();

#Function for choice 3; which lets you find surnames;
def search(sname):
    cursor.execute("SELECT * FROM Names WHERE Surname=?",[sname])
    for line in cursor.fetchall():
        print(line);

#Function for choice 4; which lets you remove a line of data from the database via ID input
def remLine(lineDel):
    cursor.execute("DELETE FROM Names WHERE ID=?",[lineDel]);
    
#Application Loop
choice = "invalid"
while choice == "invalid":
    choice = input("Main Menu\n 1) View Phone Book \n 2) Add to phone book \n 3) Search for surname \n 4) Delete person from phone book \n 5) Quit \n\nEnter your selection: ");
    match choice:
        case "1":
            view();
            choice = reset();
            
        case "2":
            print("Adding to Phone Book!");
            fname = input("Please enter the first name of the person to add: ");
            sname = input("Please enter the surname of the person to add: ");
            pnum  = input("Please enter the phone number of the person to add: ");
            addLine(fname,sname,pnum);
            print("Updating Complete");
            choice = reset();
            
        case "3":
            print("Searching!");
            sname = input("Please enter the surname you wish to search for: ");
            search(sname);
            choice = reset();
            
        case "4":
            lineDel = input("Please enter the ID of the line you wish to remove: ");
            remLine(lineDel);
            print("Deleting Complete");
            choice = reset();
            
        case "5":
            print("Goodbye!");
            quit();
            
        case _:
            print("Invalid Choice!");
            choice = "invalid";
db.commit();
        
            
        
        
    