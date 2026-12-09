// Per-tenant settings store
const express = require('express');
const app = express();
app.use(express.json());

const tenants = {};

function setPath(obj, path, value) {
  const keys = path.split('.');
  let cur = obj;
  for (let i = 0; i < keys.length - 1; i++) {
    if (!(keys[i] in cur)) cur[keys[i]] = {};
    cur = cur[keys[i]];
  }
  cur[keys[keys.length - 1]] = value;
}

app.patch('/tenants/:id/settings', (req, res) => {
  const t = tenants[req.params.id] || (tenants[req.params.id] = {});
  setPath(t, req.body.path, req.body.value);
  res.json(t);
});

app.listen(5000);
