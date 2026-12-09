import express, { Request, Response } from 'express';
import { Pool } from 'pg';
import { execFile } from 'child_process';

const pool = new Pool();
const app = express();

const SORTABLE = new Set(['created_at', 'total', 'status']);

function buildQuery(customer: string, sort: string): { text: string; values: string[] } {
  const column = SORTABLE.has(sort) ? sort : 'created_at';
  const text = 'SELECT id, total, status FROM orders WHERE customer_id = $1 ORDER BY ' + column + ' DESC';
  return { text, values: [customer] };
}

app.get('/orders', async (req: Request, res: Response) => {
  const q = buildQuery(String(req.query.customer ?? ''), String(req.query.sort ?? ''));
  const result = await pool.query(q.text, q.values);
  res.json(result.rows);
});

app.get('/orders/:id/label', (req: Request, res: Response) => {
  const id = req.params.id;
  if (!/^[0-9]{1,12}$/.test(id)) {
    return res.status(400).send('bad id');
  }
  execFile('/usr/local/bin/print-label', ['--order', id], (err, stdout) => {
    if (err) return res.status(500).send('failed');
    res.type('text/plain').send(stdout);
  });
});

app.listen(8080);
