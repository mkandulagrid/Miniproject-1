from database import engine
from sqlalchemy import text

try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT current_user, current_database();"))
        row = result.fetchone()
        print(f"✅ Connected! User: {row[0]}, Database: {row[1]}")
except Exception as e:
    print(f"❌ Connection failed: {e}")