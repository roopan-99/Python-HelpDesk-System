from database import *
def create_ticket():
    execute_query("INSERT INTO tickets(customer_name,issue_type,description,priority) VALUES(?,?,?,?)",
    (input("Customer:"),input("Issue:"),input("Description:"),input("Priority:")))
def view_tickets():
    [print(r) for r in fetch_all("SELECT * FROM tickets")]
def search_ticket():
    print(fetch_one("SELECT * FROM tickets WHERE ticket_id=?",(input("Ticket ID:"),)))
def update_ticket():
    execute_query("UPDATE tickets SET description=?,priority=?,updated_date=CURRENT_TIMESTAMP WHERE ticket_id=?",
    (input("Description:"),input("Priority:"),input("Ticket ID:")))
def assign_ticket():
    execute_query("UPDATE tickets SET assigned_to=?,status='In Progress',updated_date=CURRENT_TIMESTAMP WHERE ticket_id=?",
    (input("Engineer:"),input("Ticket ID:")))
def close_ticket():
    execute_query("UPDATE tickets SET status='Closed',updated_date=CURRENT_TIMESTAMP WHERE ticket_id=?",(input("Ticket ID:"),))
def delete_ticket():
    execute_query("DELETE FROM tickets WHERE ticket_id=?",(input("Ticket ID:"),))
