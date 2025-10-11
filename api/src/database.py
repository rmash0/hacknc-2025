import os 
from supabase import create_client, Client

url: str | None = os.environ.get("https://cevnktpilfcvoamtyzab.supabase.co")
key: str | None = os.environ.get("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNldm5rdHBpbGZjdm9hbXR5emFiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjAxMzgxOTgsImV4cCI6MjA3NTcxNDE5OH0._oVzZOFrfz-jDze9Gs7RZ0KB1UhjmHVwJfdYxYBFiZ4")

if (url != None and key != None):
    supabase: Client | None = create_client(url, key)
else:
    supabase: Client | None = None
