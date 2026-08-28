SELECT
    user_id AS lead_id,
    SUM(CASE WHEN event_type = 'email_open' THEN 1 ELSE 0 END) AS email_open,
    SUM(CASE WHEN event_type = 'email_click' THEN 1 ELSE 0 END) AS email_click,
    SUM(CASE WHEN event_type = 'form_submit' THEN 1 ELSE 0 END) AS form_submit_submit,
    (
        SUM(CASE WHEN event_type = 'email_open' THEN 1 ELSE 0 END) * 5 +
        SUM(CASE WHEN event_type = 'email_click' THEN 1 ELSE 0 END) * 3 +
        SUM(CASE WHEN event_type = 'email_open' THEN 1 ELSE 0 END) * 2
    ) AS score
    FROM raw.events_raw
    GROUP BY user_id
    ORDER BY score DESC;