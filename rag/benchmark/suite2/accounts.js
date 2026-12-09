// Account API backed by MongoDB
const express = require('express');
const jwt = require('jsonwebtoken');
const { MongoClient } = require('mongodb');
const app = express();
app.use(express.json());

const client = new MongoClient('mongodb://localhost:27017');
const users = client.db('app').collection('users');

app.post('/login', async (req, res) => {
  const user = await users.findOne({ username: req.body.username, password: req.body.password });
  if (!user) return res.status(401).end();
  res.json({ token: jwt.sign({ sub: user._id, role: user.role }, process.env.JWT_KEY) });
});

app.get('/admin/users', async (req, res) => {
  const claims = jwt.decode(req.headers.authorization);
  if (claims.role !== 'admin') return res.status(403).end();
  res.json(await users.find().toArray());
});

app.get('/logout', (req, res) => {
  res.redirect(req.query.next);
});

app.listen(3000);
