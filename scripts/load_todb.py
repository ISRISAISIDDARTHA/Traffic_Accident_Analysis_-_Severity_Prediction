from pathlib import Path;
import os;
import pandas as pd;
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()
df = pd.read_csv(Path(__file__).resolve().parent.parent / "Data" / "processed" / "cleaned_accidents.csv")
db = os.getenv("DATABASE_URL"); assert db, "Set DATABASE_URL to your Supabase connection string."
df.to_sql("accidents", create_engine(db), if_exists="append", index=False); print("Uploaded to Supabase successfully!")
