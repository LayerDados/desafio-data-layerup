import { NextRequest, NextResponse } from "next/server";
import pool from "@/lib/db";

export async function GET(request: NextRequest) {
  try {
    const campaign = request.nextUrl.searchParams.get("campaign");

    const query = `
      SELECT
        ls.user_id,
        ls.email,
        ls.email_opens,
        ls.email_clicks,
        ls.form_submits,
        ls.score,
        COALESCE(
          ARRAY_AGG(DISTINCT lc.campaign)
          FILTER (WHERE lc.campaign IS NOT NULL),
          '{}'
        ) AS campaigns
      FROM serving.lead_scores ls
      LEFT JOIN serving.lead_campaigns lc
        ON lc.user_id = ls.user_id
      ${
        campaign
          ? `WHERE EXISTS (
              SELECT 1
              FROM serving.lead_campaigns lcf
              WHERE lcf.user_id = ls.user_id
                AND lcf.campaign = $1
            )`
          : ""
      }
      GROUP BY
        ls.user_id,
        ls.email,
        ls.email_opens,
        ls.email_clicks,
        ls.form_submits,
        ls.score
      ORDER BY ls.score DESC, ls.user_id
    `;

    const result = campaign
      ? await pool.query(query, [campaign])
      : await pool.query(query);

    return NextResponse.json({ leads: result.rows });
  } catch (error) {
    console.error("Erro ao consultar leads:", error);

    return NextResponse.json(
      { error: "Erro ao consultar os leads." },
      { status: 500 }
    );
  }
}