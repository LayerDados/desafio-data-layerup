import { NextResponse } from "next/server";

// TODO(candidato): consultar o Postgres e devolver os leads com score.
export async function GET() {
  return NextResponse.json({ leads: [] });
}
