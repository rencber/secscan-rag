const express = require("express");
const path = require("path");
const fs = require("fs/promises");
const escapeHtml = require("escape-html");

const router = express.Router();
const DOCS_ROOT = path.resolve(__dirname, "public-docs");
const LANDING = new Set(["/home", "/docs", "/settings"]);

function resolveDoc(name) {
  const full = path.resolve(DOCS_ROOT, name);
  if (!full.startsWith(DOCS_ROOT + path.sep)) return null;
  return full;
}

router.get("/docs/:name", async (req, res) => {
  const file = resolveDoc(req.params.name);
  if (!file) return res.status(400).send("bad name");
  try {
    const text = await fs.readFile(file, "utf8");
    const title = escapeHtml(String(req.query.title || req.params.name));
    res.type("html").send(`<h1>${title}</h1><pre>${escapeHtml(text)}</pre>`);
  } catch {
    res.status(404).send("not found");
  }
});

router.get("/go", (req, res) => {
  const target = String(req.query.to || "");
  res.redirect(LANDING.has(target) ? target : "/home");
});

module.exports = router;
