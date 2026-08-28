import pandas as pd
from sqlalchemy import create_engine

df = pd.read_json("data/events_raw.jsonl", lines=True, dtype=str)
engine = create_engine("postgresql://desafio:desafio@postgres:5432/layerup")

df.to_sql("events_raw", con=engine, schema="raw", if_exists="append", index=False)

print("ingestão concluída com sucesso!")