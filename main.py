from database import initialize_database
from auth import initialize_users, login
from ticket import *
from export import export_csv

initialize_database()
initialize_users()

if login():
    while True:
        print("\n1.Create 2.View 3.Search 4.Update 5.Assign 6.Close 7.Delete 8.Export 9.Exit")
        c=input("Choice: ")
        if c=="1": create_ticket()
        elif c=="2": view_tickets()
        elif c=="3": search_ticket()
        elif c=="4": update_ticket()
        elif c=="5": assign_ticket()
        elif c=="6": close_ticket()
        elif c=="7": delete_ticket()
        elif c=="8": export_csv()
        elif c=="9": break
