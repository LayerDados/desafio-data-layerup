import { Pool } from 'pg';

const pool = new Pool({
  connectionString: process.env.DATABASE_URL || 'postgresql://desafio:desafio@localhost:5432/layerup',
});

export default pool;