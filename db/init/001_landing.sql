-- Tabela de aterrissagem (landing). Este é o único contrato de schema que
-- entregamos pronto: é a fronteira entre a fonte externa e o que é seu.
--
-- Tudo a jusante disso -- staging, modelo de lead, score -- é modelagem sua.
-- Versione suas migrações neste diretório, numeradas em sequência.

CREATE SCHEMA IF NOT EXISTS raw;

CREATE TABLE IF NOT EXISTS raw.events_raw (
    event_id     TEXT,
    user_id      TEXT,
    email        TEXT,
    event_type   TEXT,
    occurred_at  TEXT,   -- propositalmente TEXT: chega em formatos heterogêneos
    campaign     TEXT,
    ingested_at  TEXT,
    source       TEXT,
    loaded_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
