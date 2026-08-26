CREATE SCHEMA IF NOT EXISTS staging;

CREATE TABLE IF NOT EXISTS staging.events (
    event_hash TEXT PRIMARY KEY,
    event_id TEXT,
    user_id TEXT,
    email TEXT,
    event_type TEXT,
    occurred_at TIMESTAMPTZ,
    campaign TEXT,
    ingested_at TIMESTAMPTZ,
    source TEXT,
    loaded_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_events_user_id
    ON staging.events (user_id);

CREATE INDEX IF NOT EXISTS idx_events_campaign
    ON staging.events (campaign);

CREATE INDEX IF NOT EXISTS idx_events_occurred_at
    ON staging.events (occurred_at);