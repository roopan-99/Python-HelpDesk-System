from database import *
def initialize_users():
    if not fetch_one("SELECT * FROM users WHERE username=?",("admin",)):
        execute_query("INSERT INTO users(username,password,role) VALUES(?,?,?)",("admin","admin123","Administrator"))
def login():
    u=input("Username: ");p=input("Password: ")
    return fetch_one("SELECT * FROM users WHERE username=? AND password=?",(u,p)) is not None
