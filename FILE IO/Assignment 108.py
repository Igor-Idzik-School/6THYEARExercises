f = open("Names.txt","a");
userName = input("Please enter your name: ");
f.write(userName);
f.close();
f = open("Names.txt","r");
print(f.read());
f.close();