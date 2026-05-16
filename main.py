from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import psycopg2
import os

print("DB URL:", os.environ.get("DATABASE_URL", "NOT FOUND"))

app = FastAPI(title="DataPulse - Employee Analytics")

# Mount static files (HTML dashboard)
app.mount("/static", StaticFiles(directory="static"), name="static")

def get_conn():
    return psycopg2.connect(os.environ["DATABASE_URL"])

# ─── Serve dashboard ───────────────────────────────────────────────────────────
@app.get("/")
def dashboard():
    return FileResponse("static/index.html")

# ─── API endpoint 1: Overall summary ──────────────────────────────────────────
@app.get("/api/summary")
def summary():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            COUNT(*)                                        AS total_employees,
            ROUND(AVG(salary)::numeric, 2)                 AS avg_salary,
            COUNT(*) FILTER (WHERE status = 'Left')        AS attrition_count,
            ROUND(
                COUNT(*) FILTER (WHERE status = 'Left') * 100.0 / COUNT(*), 1
            )                                               AS attrition_rate
        FROM employees
    """)
    row = cur.fetchone()
    conn.close()
    return {
        "total_employees": row[0],
        "avg_salary":      float(row[1]),
        "attrition_count": row[2],
        "attrition_rate":  float(row[3])
    }

# ─── API endpoint 2: Department-wise stats ────────────────────────────────────
@app.get("/api/departments")
def departments():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            department,
            COUNT(*)                           AS headcount,
            ROUND(AVG(salary)::numeric, 2)     AS avg_salary,
            MAX(salary)                        AS max_salary,
            COUNT(*) FILTER (WHERE status = 'Left') AS attrition
        FROM employees
        GROUP BY department
        ORDER BY headcount DESC
    """)
    rows = cur.fetchall()
    conn.close()
    return [
        {
            "department": r[0],
            "headcount":  r[1],
            "avg_salary": float(r[2]),
            "max_salary": float(r[3]),
            "attrition":  r[4]
        }
        for r in rows
    ]

# ─── API endpoint 3: Top 5 earners ────────────────────────────────────────────
@app.get("/api/top-earners")
def top_earners():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT name, department, salary,
               RANK() OVER (ORDER BY salary DESC) AS rank
        FROM employees
        WHERE status = 'Active'
        ORDER BY salary DESC
        LIMIT 5
    """)
    rows = cur.fetchall()
    conn.close()
    return [
        {"rank": r[3], "name": r[0], "department": r[1], "salary": float(r[2])}
        for r in rows
    ]

# ─── API endpoint 4: Yearly hiring trend ──────────────────────────────────────
@app.get("/api/hiring-trend")
def hiring_trend():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            EXTRACT(YEAR FROM join_date)::int AS year,
            COUNT(*)                          AS hires
        FROM employees
        GROUP BY year
        ORDER BY year
    """)
    rows = cur.fetchall()
    conn.close()
    return [{"year": r[0], "hires": r[1]} for r in rows]
