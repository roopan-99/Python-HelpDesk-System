import sqlite3
DB="helpdesk.db"
def conn(): return sqlite3.connect(DB)
def initialize_database():
    c=conn();cur=c.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS tickets(
ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
customer_name TEXT,issue_type TEXT,description TEXT,
priority TEXT,status TEXT DEFAULT 'Open',
assigned_to TEXT DEFAULT 'Not Assigned',
created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS users(
user_id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT UNIQUE,password TEXT,role TEXT)""")
    c.commit();c.close()
def execute_query(q,v=()):
    c=conn();c.execute(q,v);c.commit();c.close()
def fetch_all(q,v=()):
    c=conn();r=c.execute(q,v).fetchall();c.close();return r
def fetch_one(q,v=()):
    c=conn();r=c.execute(q,v).fetchone();c.close();return r
