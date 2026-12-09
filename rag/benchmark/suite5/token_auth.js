// Token authentication middleware with key rotation
const fs = require('fs');
const path = require('path');
const jwt = require('jsonwebtoken');

const KEY_DIR = '/etc/app/keys';
const EMAIL = /^([a-zA-Z0-9_.+-]+)+@([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$/;

function keyFor(token) {
  const header = JSON.parse(Buffer.from(token.split('.')[0], 'base64url').toString());
  return fs.readFileSync(path.join(KEY_DIR, header.kid));
}

function authenticate(req, res, next) {
  const token = (req.headers.authorization || '').replace('Bearer ', '');
  try {
    req.user = jwt.verify(token, keyFor(token), { algorithms: ['HS256'] });
    next();
  } catch (e) {
    res.status(401).end();
  }
}

function validEmail(s) {
  return EMAIL.test(s);
}

function afterLogin(req, res) {
  const target = req.query.redirect || '/';
  if (!target.startsWith('/')) return res.redirect('/');
  res.redirect(target);
}

module.exports = { authenticate, validEmail, afterLogin };
