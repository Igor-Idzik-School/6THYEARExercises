#Search Hotels Program
#Index for DB
#0  - ID
index_ID = 0;
#1  - Name
index_name = 1;
#2  - Location
index_location = 2;
#3  - Country
index_country = 3;
#4  - Region
index_region = 4;
#5  - Company
index_company = 5;
#6  - Score
index_score = 6;
#7  - Rank
index_rank = 7;
#8  - Rooms
index_rooms = 8;
#9  - Theme
index_theme = 9;
#10 - Year
index_year = 10;
#11 - 2021
index_2021 = 11;
#12 - Past_Rank
index_pastrank = 12;

#Initialize DB
import sqlite3;
with sqlite3.connect("top_hotels.db") as db:
    cursor = db.cursor();

def default_search(user_in,index,mode):
    cursor.execute("SELECT * FROM hotels");
    names = [];
    ranks = [];
    themes = [];
    amount = 0;
    for line in cursor.fetchall():
        if mode == 1:
            if user_in.lower() in line[index].lower():
                amount += 1;
                names.append(line[index_name]);
                ranks.append(line[index_rank]);
                themes.append(line[index_theme]);
        elif mode == 2:
            if line[index] >= user_in:
                amount += 1;
                names.append(line[index_name]);
                ranks.append(line[index_rank]);
                themes.append(line[index_theme]);
        elif mode == 3:
            if line[index] in range(user_in[0],user_in[1]+1):
                amount += 1;
                names.append(line[index_name]);
                ranks.append(line[index_rank]);
                themes.append(line[index_theme]);
                
        
                
            
    print(amount,"Hotels found!\n");
    for i in range(amount):
        print("Name:",names[i]);
        print("Rank:",ranks[i]);
        print("Theme:",themes[i]);
        print()
   
def country_search():
    mode = 1;
    print("Searching by Country");
    country = input("Enter country to search by: ");
    default_search(country,index_country,mode);

def region_search():
    mode = 1;
    print("Searching by Region");
    region = input("Enter region to search by: ");
    default_search(region,index_region,mode);

def minroom_search():
    mode = 2;
    print("Searching by minimum number of Rooms ");
    rooms = int(input("Enter the minimum number of rooms to search by: "));
    default_search(rooms,index_rooms,mode);

def name_search():
    mode = 1;
    print("Searching by Name");
    name = input("Please enter the name or part of a name of a hotel: ");
    default_search(name,index_name,mode);

def rank_search():
    mode = 3;
    print("Searching by Rank");
    rank_min = int(input("Please enter the minimum range of the ranks: "));
    rank_max = int(input("Please enter the maximum range of the ranks: "));
    rank_range = [rank_min,rank_max];
    default_search(rank_range,index_rank,mode);


choice = "invalid"
while choice == "invalid":
    choice = input("Main Menu\nSearch By:\n 1) Country  \n 2) Region \n 3) Min No. Rooms \n 4) Name or Part of Name \n 5) Rank in Range \n 6) Quit \n\nEnter your selection: ");
    match choice:
        case "1":
            country_search();
        case "2":
            region_search();
        case "3":
            minroom_search();
        case "4":
            name_search();
        case "5":
            rank_search();
        case "6":
            quit;
            
        
            
        case _:
            print("Invalid Choice!");
            choice = "invalid";
db.commit();
