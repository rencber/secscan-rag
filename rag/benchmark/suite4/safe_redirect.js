// Reviewed: no known vulnerabilities (false-positive control).
const express = require('express');
const app = express();
const BASE = 'https://app.example.com';

app.get('/go', (req, res) => {
  let target;
  try {
    target = new URL(String(req.query.next || '/'), BASE);
  } catch {
    return res.redirect('/');
  }
  if (target.origin !== BASE) return res.redirect('/');
  res.redirect(target.pathname + target.search);
});

app.listen(8083);
