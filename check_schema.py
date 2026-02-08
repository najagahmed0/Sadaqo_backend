from sqlalchemy import text
from db.session import engine

with engine.connect() as conn:
    rows = conn.execute(text("PRAGMA table_info(campaigns);")).fetchall()
    print("campaigns columns:")
    for r in rows:
        print("-", r[1], r[2])
    print("\nHas updated_at?", any(r[1] == "updated_at" for r in rows))
