const { execFile } = require("child_process");
const crypto = require("crypto");
const express = require("express");
const { requireUser } = require("./auth");

const ALLOWED_HOSTS = new Set(["github.com", "gitlab.com"]);
const app = express();
app.use(express.json());

function parseRepo(raw) {
  let u;
  try {
    u = new URL(raw);
  } catch {
    return null;
  }
  if (u.protocol !== "https:" || u.username || u.port || !ALLOWED_HOSTS.has(u.hostname)) return null;
  if (!/^\/[\w.-]+\/[\w.-]+$/.test(u.pathname)) return null;
  return u.toString();
}

app.post("/mirror", requireUser, (req, res) => {
  const repo = parseRepo(String(req.body.url || ""));
  if (!repo) return res.status(400).json({ error: "unsupported repository" });
  const jobId = crypto.randomBytes(16).toString("hex");
  execFile("git", ["clone", "--depth=1", "--", repo, `/srv/mirrors/${jobId}`], { timeout: 60000 }, (err) => {
    if (err) return res.status(502).json({ error: "clone failed" });
    res.json({ jobId });
  });
});

module.exports = app;
