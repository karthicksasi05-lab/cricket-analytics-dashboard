from db import get_db_connection


engine = get_db_connection()


try:
    with engine.connect() as conn:
        print("✅ Database Connected")

except Exception as e:
    print("❌ Error")
    print(e)