# 📊 Job Market Intelligence Pipeline

An end-to-end data engineering and analytics system that collects, processes, and analyzes job market data to derive insights on hiring trends, skill demand, and market dynamics.

This project demonstrates production-style pipeline design using **web scraping, ETL architecture, data warehousing, and Power BI (DAX)**.

---

## 🚀 Objective

Build a scalable system that answers:

- What skills are most in demand?
- Which skills are trending?
- Which companies are hiring the most?
- How does hiring activity change over time?

---

## 🏗️ Architecture

```
Job Websites (RemoteOK, etc.)
        ↓
Extraction Layer (Playwright)
        ↓
Bronze Layer (Raw JSON)
        ↓
Transformation Layer (Pandas)
        ↓
Silver Layer (Parquet)
        ↓
Load Layer (SQLAlchemy)
        ↓
PostgreSQL Data Warehouse
        ↓
Gold Layer (Analytical Tables)
        ↓
Power BI Dashboard (DAX)
```

---

## 📦 Project Structure

```
job_market_pipeline/
│
├── src/
│   ├── extract/
│   │   └── scrape_remoteok.py
│   │
│   ├── transform/
│   │   └── bronze_to_silver.py
│   │
│   ├── load/
│   │   └── load_to_postgres.py
│
├── data/
│   ├── bronze/
│   ├── silver/
│
├── README.md
```

---

## 🔄 Pipeline Layers

### 1. Extraction (Playwright)

- Scrapes dynamic job listings
- Handles JavaScript-rendered pages
- Extracts structured job data

---

### 2. Bronze Layer (Raw Data)

- Stores raw JSON files
- Append-only, no transformations

---

### 3. Silver Layer (Processed Data)

- Cleans and normalizes data
- Deduplicates using job_url
- Stores as Parquet

---

### 4. Gold Layer (Warehouse - PostgreSQL)

- fact_job_posting
- dim_skill
- bridge_job_skill

---

## 📊 Power BI + DAX

- Time-series analysis
- Skill demand tracking
- Growth metrics

---

## 🧾 Logging

Tracks pipeline execution, errors, and data quality issues.

---

## ⚙️ Setup

```bash
pip install -r requirements.txt
playwright install
```

---

## 🏁 Conclusion

End-to-end pipeline for real-world job market intelligence.
