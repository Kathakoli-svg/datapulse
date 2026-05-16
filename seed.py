"""
Run this ONCE to create the table and insert sample data.
Usage: python seed.py
"""
from dotenv import load_dotenv
load_dotenv()
import psycopg2, os, random
from datetime import date, timedelta

DEPARTMENTS = ["Engineering", "Marketing", "Sales", "HR", "Finance", "Operations"]
NAMES = [
    "Arjun Sharma","Priya Patel","Rohit Das","Sneha Gupta","Amit Roy",
    "Kavya Nair","Vikram Singh","Riya Bose","Suresh Menon","Pooja Iyer",
    "Rahul Mehta","Ananya Sen","Deepak Joshi","Meera Pillai","Kiran Rao",
    "Sanjay Kumar","Divya Nair","Aakash Ghosh","Tanvi Desai","Nikhil Verma",
    "Ishaan Chawla","Shruti Kapoor","Varun Mishra","Aditi Tiwari","Pranav Sinha",
    "Neha Aggarwal","Rohan Patil","Simran Kaur","Yash Dubey","Ritu Sharma",
    "Manish Yadav","Swati Pandey","Gaurav Jain","Preeti Bansal","Tarun Khanna",
    "Nisha Malhotra","Vijay Rattan","Komal Saxena","Harsh Agrawal","Anjali Modi",
]

def seed():
    conn = psycopg2.connect(os.environ["DATABASE_URL"])
    cur = conn.cursor()

    # ── Create table ──────────────────────────────────────────────────────────
    cur.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id         SERIAL PRIMARY KEY,
            name       VARCHAR(100) NOT NULL,
            department VARCHAR(50)  NOT NULL,
            salary     NUMERIC(10,2) NOT NULL,
            join_date  DATE         NOT NULL,
            status     VARCHAR(10)  NOT NULL CHECK (status IN ('Active','Left'))
        )
    """)

    # ── Seed data ─────────────────────────────────────────────────────────────
    cur.execute("DELETE FROM employees")   # clear before re-seeding

    random.seed(42)
    records = []
    for i, name in enumerate(NAMES):
        dept   = DEPARTMENTS[i % len(DEPARTMENTS)]
        salary = round(random.uniform(30000, 120000), 2)
        days   = random.randint(0, 2000)
        join   = date(2020, 1, 1) + timedelta(days=days)
        status = "Left" if random.random() < 0.25 else "Active"
        records.append((name, dept, salary, join, status))

    cur.executemany(
        "INSERT INTO employees (name, department, salary, join_date, status) VALUES (%s,%s,%s,%s,%s)",
        records
    )

    conn.commit()
    conn.close()
    print(f"✅  Seeded {len(records)} employee records.")

if __name__ == "__main__":
    seed()
