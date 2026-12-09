// Orders API. Reviewed: no known vulnerabilities (false-positive control).
const express = require('express');
const jwt = require('jsonwebtoken');
const { execFile } = require('child_process');
const app = express();
app.use(express.json());

function auth(req, res, next) {
  try {
    req.user = jwt.verify(req.get('Authorization') || '', process.env.JWT_KEY, { algorithms: ['HS256'] });
    next();
  } catch {
    res.status(401).end();
  }
}

app.get('/orders/:id', auth, async (req, res) => {
  const order = await db.orders.findOne({ id: String(req.params.id), owner: req.user.sub });
  if (!order) return res.status(404).end();
  res.json(order);
});

app.post('/orders/:id/label', auth, (req, res) => {
  const id = String(req.params.id);
  if (!/^[0-9a-f]{24}$/.test(id)) return res.status(400).end();
  execFile('/usr/local/bin/make-label', ['--', id], (err, out) => res.type('pdf').send(out));
});

app.listen(3000);
