#Assignment 110;

f = open("Names.txt","r");
print(f.read());
f.close();

print("")

nameRem = input("Enter a name to be removed: ");
f = open("Names.txt","r");
f2 = open("Names2.txt","w");
for line in f:
    if line != nameRem:
        f2.write(line);
f.close();
f2.close();
