selection = int(input("1) Create a new file \n2) Display the file \n3) Add a new item to the file \nMake a selection 1,2 or 3: "));

print("");

if selection == 1 :
    subject = input("Please enter a school subject: ");
    f = open("Subject.txt","w");
    f.write(subject);
    f.close();
    
elif selection == 2:
    f = open("Subject.txt","r");
    print(f.read());
    f.close();
    
elif selection == 3:
    subject = input("Please enter a subject to be added to the file: ");
    f = open("Subject.txt","a");
    f.write("\n"+subject);
    f.close();
    print("");
    f = open("Subject.txt","r");
    print(f.read());
    f.close();

else:
    print("Invalid Selection");