const express = require("express");
const axios = require("axios");
const db = require("./db");
const { requireAuth } = require("./auth");

const app = express();
app.use(express.json({ limit: "100kb" }));

app.use((req, res, next) => {
  const origin = req.headers.origin;
  if (origin) {
    res.setHeader("Access-Control-Allow-Origin", origin);
    res.setHeader("Access-Control-Allow-Credentials", "true");
    res.setHeader("Vary", "Origin");
  }
  next();
});

app.get("/api/webhooks", requireAuth, async (req, res) => {
  const hooks = await db.webhooks.findAll({ teamId: req.user.teamId });
  res.json(hooks);
});

app.post("/api/webhooks", requireAuth, async (req, res) => {
  const { url, events } = req.body;
  if (typeof url !== "string" || !Array.isArray(events)) return res.sendStatus(400);
  const hook = await db.webhooks.create({ teamId: req.user.teamId, url, events });
  res.status(201).json(hook);
});

app.post("/api/webhooks/:id/test", requireAuth, async (req, res) => {
  const hook = await db.webhooks.findOne({ id: req.params.id, teamId: req.user.teamId });
  if (!hook) return res.sendStatus(404);
  try {
    const r = await axios.post(hook.url, { event: "ping", sentAt: Date.now() }, { timeout: 5000 });
    res.json({ status: r.status, body: r.data });
  } catch (e) {
    res.status(502).json({ error: e.message });
  }
});

module.exports = app;
