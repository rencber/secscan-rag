const crypto = require('crypto');
const express = require('express');
const cookieParser = require('cookie-parser');
const app = express();
app.use(express.json());
app.use(cookieParser());

const defaults = { theme: 'light', locale: 'en', notifications: { email: true } };
const users = new Map();

function deepAssign(target, src) {
  for (const key of Object.keys(src)) {
    if (src[key] && typeof src[key] === 'object') {
      if (!target[key]) target[key] = {};
      deepAssign(target[key], src[key]);
    } else {
      target[key] = src[key];
    }
  }
  return target;
}

function requireUser(req, res, next) {
  const u = users.get(req.cookies.sid);
  if (!u) return res.status(401).end();
  req.user = u;
  next();
}

app.post('/login', (req, res) => {
  const sid = crypto.randomUUID();
  users.set(sid, { name: req.body.name, prefs: deepAssign({}, defaults) });
  res.cookie('sid', sid, { httpOnly: true, secure: true, sameSite: 'lax' });
  res.json({ ok: true });
});

app.put('/prefs', requireUser, (req, res) => {
  deepAssign(req.user.prefs, req.body);
  res.json(req.user.prefs);
});

app.delete('/admin/users/:sid', (req, res) => {
  users.delete(req.params.sid);
  res.status(204).end();
});

app.listen(3000);
