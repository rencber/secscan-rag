// Repository browser API
const express = require('express');
const crypto = require('crypto');
const { execSync } = require('child_process');
const app = express();
app.use(express.json());

const users = new Map();

app.get('/repos/:name/log', (req, res) => {
  const out = execSync('git -C /srv/repos/' + req.params.name + ' log --oneline -n 20');
  res.type('text').send(out);
});

app.post('/register', (req, res) => {
  const hash = crypto.createHash('md5').update(req.body.password).digest('hex');
  users.set(req.body.username, { hash });
  res.status(201).end();
});

app.post('/login', (req, res) => {
  const u = users.get(req.body.username);
  if (!u) return res.status(401).end();
  res.cookie('sid', crypto.randomBytes(16).toString('hex'));
  res.end();
});

app.listen(8084);
