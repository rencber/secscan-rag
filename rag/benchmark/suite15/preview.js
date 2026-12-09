const express = require('express');
const { URL } = require('url');
const escapeHtml = require('escape-html');

const app = express();
const ALLOWED_HOSTS = new Set(['cdn.example.com', 'img.example.com']);

function safeTarget(raw) {
  let u;
  try {
    u = new URL(raw);
  } catch {
    return null;
  }
  if (u.protocol !== 'https:' || !ALLOWED_HOSTS.has(u.hostname) || u.port !== '') return null;
  return u;
}

app.get('/preview', async (req, res) => {
  const target = safeTarget(String(req.query.url || ''));
  if (!target) return res.status(400).send('unsupported url');
  const r = await fetch(target.href, { redirect: 'error' });
  const text = (await r.text()).slice(0, 4000);
  const m = /<title>([^<]{0,200})<\/title>/i.exec(text);
  res.type('html').send(`<h1>${escapeHtml(m ? m[1] : target.hostname)}</h1>`);
});

app.get('/go', (req, res) => {
  const dest = String(req.query.to || '/');
  if (!dest.startsWith('/') || dest.startsWith('//') || dest.includes('\\')) return res.redirect('/');
  res.redirect(dest);
});

app.listen(3000);
