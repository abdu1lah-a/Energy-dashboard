# Nova Scotia Energy Consumption Dashboard ⚡

This project analyzes and visualizes Nova Scotia’s hourly energy consumption data (2024).  
Built with **Python, SQL, and Power BI**.

## 🚀 Features
- ETL pipeline using **Python (pandas)** to clean and transform raw CSV data.
- Stored in **PostgreSQL** with a well-defined schema.
- Interactive **Power BI dashboard** with:
  - Cards: Total Load, Peak Load, Average Load, Min Load
  - Hourly load trend visualization
  - Monthly peak demand comparison
  - Drill-down by Year → Quarter → Month → Day

## 📊 Dashboard Preview
![Dashboard Screenshot](Pictures/Dashboard.png)

👉 **[View the Live Dashboard](https://app.powerbi.com/groups/me/reports/9a8e2d6b-2406-4587-ad47-822d5a7d60c0/d07b5edc73b5eba96355?experience=power-bi)**  

## 🛠️ Tech Stack
- Python (pandas, SQLAlchemy)
- PostgreSQL
- Power BI

## 📂 Repo Structure
- `etl_energy.py` → Data cleaning & transformation
- `Energy.pbix` → Power BI report
