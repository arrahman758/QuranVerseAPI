from sqlalchemy import create_engine
engine = create_engine("sqlite:///isdp.db")
conn = engine.connect()
result = conn.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(result.fetchall())
conn.close()
