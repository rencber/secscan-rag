const express = require("express");
const { execFile } = require("child_process");
const escapeHtml = require("escape-html");

const app = express();
const REPO = "/srv/repos/main";

app.get("/history", (req, res) => {
  const ref = String(req.query.ref || "main");
  const n = Math.min(Math.max(parseInt(req.query.n, 10) || 20, 1), 200);
  if (!/^[A-Za-z0-9._\/-]{1,100}$/.test(ref) || ref.startsWith("-")) {
    return res.status(400).send("bad ref");
  }
  execFile("git", ["-C", REPO, "log", "--oneline", "-n", String(n), ref, "--"], (err, stdout) => {
    if (err) return res.status(404).send("not found");
    const items = stdout.split("\n").filter(Boolean).map((l) => `<li>${escapeHtml(l)}</li>`);
    res.send(`<h1>${escapeHtml(ref)}</h1><ul>${items.join("")}</ul>`);
  });
});

app.get("/done", (req, res) => {
  const next = String(req.query.next || "/");
  const safe = next.startsWith("/") && !next.startsWith("//") && !next.includes("\\") ? next : "/";
  res.cookie("seen_history", "1", { httpOnly: true, secure: true, sameSite: "strict" });
  res.redirect(safe);
});

module.exports = app;
