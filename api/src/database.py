import os 
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url: str | None = os.environ.get("SUPABASE_URL")
key: str | None = os.environ.get("SUPABASE_KEY")

if (url != None and key != None):
    supabase: Client | None = create_client(url, key)
else:
    supabase: Client | None = None
