// User preferences and profile API
const express = require('express');
const app = express();
app.use(express.json());

const defaults = { theme: 'light', lang: 'en' };
const users = new Map();

function deepMerge(target, source) {
  for (const key in source) {
    if (source[key] && typeof source[key] === 'object') {
      if (!target[key]) target[key] = {};
      deepMerge(target[key], source[key]);
    } else {
      target[key] = source[key];
    }
  }
  return target;
}

app.post('/prefs', (req, res) => {
  const prefs = deepMerge({}, req.body);
  res.json(Object.assign({}, defaults, prefs));
});

app.put('/me', (req, res) => {
  const user = users.get(req.user.id);
  Object.assign(user, req.body);
  users.set(user.id, user);
  res.json(user);
});

app.listen(8082);
