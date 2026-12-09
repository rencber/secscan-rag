// Document converter service
const express = require('express');
const path = require('path');
const fs = require('fs');
const vm = require('vm');
const { exec } = require('child_process');
const app = express();
app.use(express.json());

const DOCS = '/srv/docs';

app.get('/docs/*', (req, res) => {
  fs.createReadStream(path.join(DOCS, req.params[0])).pipe(res);
});

app.post('/convert', (req, res) => {
  exec(`libreoffice --headless --convert-to pdf ${req.body.file}`, { cwd: DOCS }, (err, out) => {
    res.json({ ok: !err, out });
  });
});

app.post('/calc', (req, res) => {
  const result = vm.runInNewContext(req.body.formula, { Math });
  res.json({ result });
});

app.listen(8081);
