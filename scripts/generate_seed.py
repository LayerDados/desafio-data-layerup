python3#!/usr/bin/env python3
"""
Gerador do dataset bruto do desafio.

Produz `data/events_raw.jsonl` — eventos sinteticos de e-mail marketing
no formato aproximado de um export de plataforma de automacao.

Deterministico: mesma SEED => mesmo arquivo, byte a byte.
Nenhum dado real de cliente e utilizado.

Uso:
    python scripts/generate_seed.py
    python scripts/generate_seed.py --out data/events_raw.jsonl --leads 1200
"""

import argparse
import json
import os
import random
from datetime import datetime, timedelta, timezone

SEED = 20260810
BASE_TS = datetime(2026, 5, 1, 0, 0, 0, tzinfo=timezone.utc)
WINDOW_DAYS = 90

EVENT_TYPES = ["email_open", "email_click", "form_submit", "page_view"]
EVENT_WEIGHTS = [0.52, 0.24, 0.08, 0.16]

CAMPAIGNS = [
    "promocao-inverno",
    "nutricao-topo-funil",
    "webinar-integracoes",
    "reengajamento-90d",
    "lancamento-plataforma",
]

# Fracao de campanhas gravadas com mojibake (latin-1 lido como utf-8).
MOJIBAKE_RATE = 0.11
# Duplicatas exatas: linha inteira replicada, mesmo event_id.
EXACT_DUP_RATE = 0.05
# Duplicatas logicas: retry de webhook. Mesmo fato de negocio,
# event_id e ingested_at diferentes.
LOGICAL_DUP_RATE = 0.03
# Eventos sem identificacao de usuario.
NULL_USER_RATE = 0.02


def mojibake(text: str) -> str:
    """Simula texto utf-8 decodificado como latin-1 (defeito comum de export)."""
    return text.encode("utf-8").decode("latin-1")


def fmt_utc_z(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fmt_offset_brt(dt: datetime) -> str:
    local = dt.astimezone(timezone(timedelta(hours=-3)))
    return local.strftime("%Y-%m-%dT%H:%M:%S-03:00")


def fmt_naive(dt: datetime) -> str:
    """Sem timezone. O instante real e UTC, mas o registro nao diz isso."""
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


TS_FORMATTERS = [fmt_utc_z, fmt_offset_brt, fmt_naive]
TS_FORMAT_WEIGHTS = [0.45, 0.35, 0.20]


def build_events(rng: random.Random, n_leads: int) -> list:
    events = []
    counter = 0

    for lead_idx in range(n_leads):
        user_id = f"lead_{lead_idx:05d}"
        email = f"contato{lead_idx:05d}@exemplo-cliente.com.br"
        n_events = max(1, int(rng.gammavariate(2.0, 4.0)))

        for _ in range(n_events):
            counter += 1
            occurred = BASE_TS + timedelta(
                seconds=rng.randint(0, WINDOW_DAYS * 24 * 3600)
            )
            event_type = rng.choices(EVENT_TYPES, weights=EVENT_WEIGHTS, k=1)[0]
            campaign = rng.choice(CAMPAIGNS)
            if rng.random() < MOJIBAKE_RATE:
                campaign = mojibake(campaign + "-ação")

            formatter = rng.choices(
                TS_FORMATTERS, weights=TS_FORMAT_WEIGHTS, k=1
            )[0]

            record = {
                "event_id": f"evt_{counter:08d}",
                "user_id": user_id,
                "email": email,
                "event_type": event_type,
                "occurred_at": formatter(occurred),
                "campaign": campaign,
                "ingested_at": fmt_utc_z(occurred + timedelta(seconds=rng.randint(1, 90))),
                "source": "email_platform",
            }

            if rng.random() < NULL_USER_RATE:
                record["user_id"] = None

            events.append((record, occurred))

    return events


def inject_duplicates(rng: random.Random, events: list, counter_start: int) -> list:
    """Insere duplicatas exatas e logicas. Retorna a lista final embaralhada."""
    out = [rec for rec, _ in events]
    counter = counter_start

    # Duplicatas exatas: copia integral da linha.
    n_exact = int(len(events) * EXACT_DUP_RATE)
    for rec in rng.sample([r for r, _ in events], n_exact):
        out.append(json.loads(json.dumps(rec)))

    # Duplicatas logicas: retry. Mesmo user/tipo/instante, ids distintos.
    n_logical = int(len(events) * LOGICAL_DUP_RATE)
    pool = [(r, o) for r, o in events if r["user_id"] is not None]
    for rec, occurred in rng.sample(pool, n_logical):
        counter += 1
        retry = json.loads(json.dumps(rec))
        retry["event_id"] = f"evt_{counter:08d}"
        # Mesmo instante de negocio, mas gravado em outro formato de data.
        formatter = rng.choices(TS_FORMATTERS, weights=TS_FORMAT_WEIGHTS, k=1)[0]
        retry["occurred_at"] = formatter(occurred)
        retry["ingested_at"] = fmt_utc_z(occurred + timedelta(seconds=rng.randint(120, 900)))
        out.append(retry)

    rng.shuffle(out)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="data/events_raw.jsonl")
    parser.add_argument("--leads", type=int, default=1200)
    args = parser.parse_args()

    rng = random.Random(SEED)
    events = build_events(rng, args.leads)
    rows = inject_duplicates(rng, events, counter_start=len(events) + 1_000_000)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"arquivo:            {args.out}")
    print(f"leads:              {args.leads}")
    print(f"eventos de negocio: {len(events)}")
    print(f"linhas gravadas:    {len(rows)}")


if __name__ == "__main__":
    main()
