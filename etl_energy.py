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

df = df.rename(columns={"Load [MW]" : "load_mw"})
df = df.rename(columns={"HOUR" : "hour"})
df = df.rename(columns={"Date/time" : "timestamp"})
df['date'] = df['timestamp'].dt.date    
df['time'] = df['timestamp'].dt.time

df.to_sql("energy_table", engine, if_exists="replace", index=False)