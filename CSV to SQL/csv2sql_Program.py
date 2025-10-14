import sqlite3;
with sqlite3.connect("top_hotels.db") as db:
    cursor = db.cursor();
    
cursor.execute("""CREATE TABLE IF NOT EXISTS hotels(
id integer PRIMARY KEY,
hotel text NOT NULL,
location text NOT NULL,
country text NOT NULL,
region text NOT NULL,
company text NOT NULL,
score real NOT NULL,
rank integer NOT NULL,
rooms integer NOT NULL,
theme text NOT NULL,
year integer NOT NULL,
'2021' integer NOT NULL,
past_rank integer NOT NULL)""");
#Database Initialization 
#------------------------------------------------------------------#
#Functions
def addLine(mid,hotel,location,country,region,company,score,rank,rooms,theme,year,twtwone,past_rank):
    cursor.execute("""INSERT INTO hotels(id,hotel,location,country,region,company,score,rank,rooms,theme,year,'2021',past_rank)
    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",(mid,hotel,location,country,region,company,score,rank,rooms,theme,year,twtwone,past_rank));
    db.commit();

#Get Values from top_hotels, skip first header line, get each value and put into each
f = open("top_hotels.csv","r");
mid = -1;
for line in f:
    if mid != -1:
        sl = line.split(","); #each individual element from the columns
        hotel = sl[0];
        location = sl[1];
        country = sl[2];
        region = sl[3];
        company = sl[4];
        score = sl[5];
        rank = sl[6];
        rooms = sl[7];
        theme = sl[8];
        year = sl[9];
        twtwone = sl[10];
        past_rank = sl[11];
        
        addLine(mid,hotel,location,country,region,company,score,rank,rooms,theme,year,twtwone,past_rank);
    mid += 1;
db.commit();
f.close();

cursor.execute("SELECT * FROM hotels");
for x in cursor.fetchall():
    print(x);
