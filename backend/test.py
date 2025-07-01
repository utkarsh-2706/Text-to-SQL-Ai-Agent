import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")  # ✅ no prefix
host = os.getenv("DB_HOST")
db_name = os.getenv("DB_NAME")

uri = f"mysql+mysqlconnector://{user}:{password}@{host}/{db_name}"
print("[DEBUG] Trying to connect using:", uri)

engine = create_engine(uri)
conn = engine.connect()
print("✅ Successfully connected to DB!")
conn.close()
