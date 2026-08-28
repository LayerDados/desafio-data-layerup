import { NextResponse } from 'next/server';
// Importe seu client do PostgreSQL (ex: pg ou pool configurado no projeto)
import pool from '@/lib/db'; 

export async function GET(request) {
  const { searchParams } = new URL(request.url);
  const campaign = searchParams.get('campaign');

  let query = `
    SELECT 
        user_id AS lead_id,
        SUM(CASE WHEN event_type = 'email_open' THEN 1 ELSE 0 END) AS email_open,
        SUM(CASE WHEN event_type = 'email_click' THEN 1 ELSE 0 END) AS email_click,
        SUM(CASE WHEN event_type = 'form_submit' THEN 1 ELSE 0 END) AS form_submit,
        (
            SUM(CASE WHEN event_type = 'email_open' THEN 1 ELSE 0 END) * 5 +
            SUM(CASE WHEN event_type = 'email_click' THEN 1 ELSE 0 END) * 3 +
            SUM(CASE WHEN event_type = 'form_submit' THEN 1 ELSE 0 END) * 2
        ) AS score
    FROM raw.events_raw
  `;

  const values = [];
  if (campaign) {
    query += ` WHERE campaign = $1`;
    values.push(campaign);
  }

  query += ` GROUP BY user_id ORDER BY score DESC LIMIT 50;`;

  try {
    const result = await pool.query(query, values);
    return NextResponse.json(result.rows);
  } catch (error) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}