import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
import os

load_dotenv()
file_name = os.getenv("file_path")

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

engine = create_engine(f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")
df = pd.read_csv(
    file_name,
    parse_dates=["Date/time"],
    date_format="%d-%m-%y %H:%M"
)
db_count = pd.read_sql("SELECT COUNT(*) as c FROM energy_table", engine).iloc[0]['c']
assert len(df) == db_count, f"Row count mismatch: csv={len(csv)} db={db_count}"
print("Counts match!")
