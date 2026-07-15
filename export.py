import csv
from database import fetch_all
def export_csv():
    rows=fetch_all("SELECT * FROM tickets")
    with open("tickets.csv","w",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow(["ID","Customer","Issue","Description","Priority","Status","Assigned","Created","Updated"])
        w.writerows(rows)
    print("Exported.")
