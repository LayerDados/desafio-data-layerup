import hashlib
import json
from datetime import datetime, timezone

import psycopg2


DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 5432,
    "database": "layerup",
    "user": "desafio",
    "password": "desafio",
}


def normalize_occurred_at(value):
    """Normaliza occurred_at para ISO 8601."""
    value = value.strip()

    if value.endswith("Z"):
        value = value[:-1] + "+00:00"

    if " " in value and "T" not in value:
        value = value.replace(" ", "T", 1)

    parsed = datetime.fromisoformat(value)

    # Para timestamps que chegam sem timezone, usamos UTC
    # para evitar inserir uma hora ambígua em TIMESTAMPTZ.
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)

    return parsed.isoformat()


def build_event_hash(line):
    """Gera SHA-256 da linha original do JSONL."""
    return hashlib.sha256(line.rstrip("\r\n").encode("utf-8")).hexdigest()


conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()

# Lê todo o arquivo primeiro para permitir a reconciliação por e-mail.
with open("data/events_raw.jsonl", "r", encoding="utf-8") as file:
    lines = file.readlines()

events = [json.loads(line) for line in lines]

# Mapeia e-mail -> user_id conhecido.
email_to_user_id = {}

for event in events:
    user_id = event.get("user_id")
    email = event.get("email")

    if user_id and email:
        email_to_user_id[email] = user_id

inserted = 0
skipped_duplicate = 0
skipped_unidentified = 0

seen_hashes = set()

for line, event in zip(lines, events):
    event_hash = build_event_hash(line)

    # Deduplicação pelo conteúdo original da linha.
    if event_hash in seen_hashes:
        skipped_duplicate += 1
        continue

    seen_hashes.add(event_hash)

    user_id = event.get("user_id")
    email = event.get("email")

    # Recupera o user_id pelo e-mail quando possível.
    if not user_id and email:
        user_id = email_to_user_id.get(email)

    # Sem user_id e sem possibilidade de recuperação:
    # permanece fora da camada analítica.
    if not user_id:
        skipped_unidentified += 1
        continue

    occurred_at = normalize_occurred_at(event["occurred_at"])

    ingested_at = event.get("ingested_at")
    if ingested_at:
        if ingested_at.endswith("Z"):
            ingested_at = ingested_at[:-1] + "+00:00"

        if " " in ingested_at and "T" not in ingested_at:
            ingested_at = ingested_at.replace(" ", "T", 1)

        parsed_ingested_at = datetime.fromisoformat(ingested_at)

        if parsed_ingested_at.tzinfo is None:
            parsed_ingested_at = parsed_ingested_at.replace(
                tzinfo=timezone.utc
            )

        ingested_at = parsed_ingested_at.isoformat()

    cur.execute(
        """
        INSERT INTO staging.events (
            event_hash,
            event_id,
            user_id,
            email,
            event_type,
            occurred_at,
            campaign,
            ingested_at,
            source
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (event_hash) DO NOTHING
        """,
        (
            event_hash,
            event["event_id"],
            user_id,
            email,
            event["event_type"],
            occurred_at,
            event["campaign"],
            ingested_at,
            event["source"],
        ),
    )

    if cur.rowcount == 1:
        inserted += 1
    else:
        skipped_duplicate += 1

conn.commit()

cur.close()
conn.close()

print(f"Carga concluída.")
print(f"Registros inseridos na staging: {inserted}")
print(f"Duplicidades ignoradas: {skipped_duplicate}")
print(f"Eventos sem identidade: {skipped_unidentified}")