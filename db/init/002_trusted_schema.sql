CREATE SCHEMA IF NOT EXISTS trusted;

CREATE TABLE IF NOT EXISTS trusted.events_cleaned (
    event_id    VARCHAR(50),
    user_id     VARCHAR(50),
    email       VARCHAR(255),
    event_type  VARCHAR(100),
    ocurred_at  TIMESTAMPTZ NOT NULL,
    campaign    VARCHAR(100),
    ingested_at TIMESTAMPTZ,
    source      VARCHAR(50),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    
    CONSTRAINT pk_event_id PRIMARY KEY (event_id)
);

CREATE INDEX IF NOT EXISTS idx_events_user_id ON trusted.events_cleaned(user_id)
CREATE INDEX IF NOT EXISTS idx_events_type ON trusted.events_cleaned(Event_type)