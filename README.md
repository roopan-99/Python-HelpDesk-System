# Help Desk Ticket Management System

A Python-based Help Desk Ticket Management System developed to simulate a basic IT Service Desk workflow. The application allows users to create, update, assign, search, and close support tickets while storing data in an SQL database.

## Features

- User Login Authentication
- Create Support Tickets
- View All Tickets
- Search Tickets by Ticket ID
- Update Ticket Details
- Assign Tickets to Support Engineers
- Close Support Tickets
- Delete Tickets
- Export Ticket Data to CSV
- SQLite Database Integration
- Input Validation and Basic Exception Handling
- Modular Python Code Structure

## Technologies Used

- Python
- SQLite
- SQL
- CSV Module

## Project Structure


HelpDesk-Ticket-Management-System/
│── main.py
│── database.py
│── auth.py
│── ticket.py
│── export.py
│── schema.sql
│── README.md


## Database

The application uses SQLite to store ticket information.

### Tickets Table

- Ticket ID
- Customer Name
- Issue Type
- Description
- Priority
- Status
- Assigned To
- Created Date
- Updated Date

## Workflow

1. Login to the application.
2. Create a new support ticket.
3. Assign the ticket to a support engineer.
4. Update ticket information when required.
5. Close the ticket after resolution.
6. Export ticket details to CSV.

## Learning Outcomes

- Python Programming
- SQL CRUD Operations
- SQLite Database Connectivity
- Modular Programming
- File Handling
- Basic IT Service Desk Workflow

## Future Improvements

- Password Encryption
- Search by Customer Name
- SLA Tracking
- Email Notifications
- Dashboard Reports
- Role-Based Access Control

## Author

*Mogan Roopan Krishna*


---

⭐ If you found this project useful, feel free to star the repository.
