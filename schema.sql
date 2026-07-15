CREATE TABLE tickets(
ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
customer_name TEXT,
issue_type TEXT,
description TEXT,
priority TEXT,
status TEXT,
assigned_to TEXT,
created_date TIMESTAMP,
updated_date TIMESTAMP
);