import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(os.getenv("DATABASE_URL")) as conn:   # open connection
    rows = conn.execute("SELECT COUNT(*) FROM orders").fetchall()  # run SQL
    print("Orders in table:", rows)