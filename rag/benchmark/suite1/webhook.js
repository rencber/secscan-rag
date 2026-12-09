// Webhook relay service
const express = require('express');
const { execFile } = require('child_process');
const crypto = require('crypto');
const app = express();
app.use(express.json());

const SECRET = process.env.WEBHOOK_SECRET;

app.post('/hooks/:id', async (req, res) => {
  const sig = req.get('X-Signature') || '';
  const expected = crypto.createHmac('sha256', SECRET).update(JSON.stringify(req.body)).digest('hex');
  if (sig !== expected) return res.status(401).end();
  const target = req.body.callback;
  const r = await fetch(target, { method: 'POST', body: JSON.stringify(req.body) });
  res.status(r.status).end();
});

app.get('/search', (req, res) => {
  const q = req.query.q;
  const re = new RegExp('^(' + q + ')+$');
  res.json({ match: re.test(req.query.text) });
});

app.post('/archive', (req, res) => {
  execFile('tar', ['czf', '/backups/out.tgz', req.body.path], (err) => {
    res.json({ ok: !err });
  });
});

app.listen(4000);
