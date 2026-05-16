# DataPulse — Employee Analytics Dashboard

A full-stack analytics application built with **Python**, **ANSI SQL**, and deployed on **Cloud** (Render + Neon PostgreSQL).

## Tech Stack
| Layer | Technology |
|---|---|
| Backend | Python 3.11 + FastAPI |
| Database | PostgreSQL (Neon Cloud) with ANSI SQL |
| Frontend | Vanilla JS + Chart.js |
| Deployment | Render (Web Service) |

## ANSI SQL Features Used
- `GROUP BY` + `AVG`, `COUNT`, `MAX` — department-wise aggregation
- `FILTER (WHERE ...)` — conditional aggregation (attrition count)
- `RANK() OVER (ORDER BY salary DESC)` — window function for top earners
- `EXTRACT(YEAR FROM join_date)` — date function for hiring trend
- `CHECK` constraint — data validation on `status` column

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/datapulse
cd datapulse
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set environment variable
```bash
export DATABASE_URL="postgresql://user:password@host/dbname"
```
> Get this from [Neon](https://neon.tech) — free PostgreSQL cloud DB

### 4. Seed the database
```bash
python seed.py
```

### 5. Run locally
```bash
uvicorn main:app --reload
```
Open http://localhost:8000

## Deploy to Render
1. Push to GitHub
2. Go to [render.com](https://render.com) → New Web Service → connect repo
3. Add `DATABASE_URL` environment variable in Render dashboard
4. Deploy ✅

## API Endpoints
| Endpoint | Description |
|---|---|
| `GET /` | Dashboard UI |
| `GET /api/summary` | Total employees, avg salary, attrition rate |
| `GET /api/departments` | Dept-wise headcount, avg/max salary |
| `GET /api/top-earners` | Top 5 earners using SQL RANK() |
| `GET /api/hiring-trend` | Year-wise new hire count |
