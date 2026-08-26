CREATE TABLE IF NOT EXISTS serving.lead_campaigns (
    user_id TEXT NOT NULL,
    campaign TEXT NOT NULL,
    PRIMARY KEY (user_id, campaign),
    FOREIGN KEY (user_id)
        REFERENCES serving.lead_scores (user_id)
);

CREATE INDEX IF NOT EXISTS idx_lead_campaigns_campaign
    ON serving.lead_campaigns (campaign);

INSERT INTO serving.lead_campaigns (user_id, campaign)
SELECT DISTINCT
    user_id,
    campaign
FROM staging.events
WHERE user_id IS NOT NULL
  AND campaign IS NOT NULL
  AND campaign <> ''
ON CONFLICT (user_id, campaign) DO NOTHING;