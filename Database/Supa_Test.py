import os
from dotenv import load_dotenv
from supabase import create_client, Client
import pandas as pd

#Supabase docs: https://supabase.com/docs/reference/python/eq

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

result = supabase.table("students").select("*").execute()
data = result.data
df_students = pd.DataFrame(data)

print(df_students.head())
print(df_students.info())