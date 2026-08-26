CREATE SCHEMA IF NOT EXISTS serving;

CREATE TABLE IF NOT EXISTS serving.lead_scores (
    user_id TEXT PRIMARY KEY,
    email TEXT,
    email_opens INTEGER NOT NULL DEFAULT 0,
    email_clicks INTEGER NOT NULL DEFAULT 0,
    form_submits INTEGER NOT NULL DEFAULT 0,
    score INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_lead_scores_score
    ON serving.lead_scores (score DESC);

INSERT INTO serving.lead_scores (
    user_id,
    email,
    email_opens,
    email_clicks,
    form_submits,
    score
)
SELECT
    user_id,
    MAX(email) AS email,
    COUNT(*) FILTER (WHERE event_type = 'email_open') AS email_opens,
    COUNT(*) FILTER (WHERE event_type = 'email_click') AS email_clicks,
    COUNT(*) FILTER (WHERE event_type = 'form_submit') AS form_submits,
    (
        COUNT(*) FILTER (WHERE event_type = 'email_open') * 5
        + COUNT(*) FILTER (WHERE event_type = 'email_click') * 3
        + COUNT(*) FILTER (WHERE event_type = 'form_submit') * 2
    ) AS score
FROM staging.events
WHERE user_id IS NOT NULL
GROUP BY user_id
ON CONFLICT (user_id) DO UPDATE SET
    email = EXCLUDED.email,
    email_opens = EXCLUDED.email_opens,
    email_clicks = EXCLUDED.email_clicks,
    form_submits = EXCLUDED.form_submits,
    score = EXCLUDED.score;