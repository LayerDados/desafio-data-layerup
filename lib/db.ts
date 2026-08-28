import { Pool } from "pg";

const pool = new Pool({
  host: process.env.DB_HOST ?? "127.0.0.1",
  port: Number(process.env.DB_PORT ?? 5432),
  database: process.env.DB_NAME ?? "layerup",
  user: process.env.DB_USER ?? "desafio",
  password: process.env.DB_PASSWORD ?? "desafio",
});

export default pool;