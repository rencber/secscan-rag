const express = require("express");
const { execFile } = require("child_process");
const path = require("path");
const escapeHtml = require("escape-html");

const router = express.Router();
const UPLOADS = path.resolve("/var/app/uploads");
const SAFE_NAME = /^[a-z0-9_]{1,64}\.(png|jpe?g)$/;
const NEXT_PAGES = new Set(["/gallery", "/account", "/"]);

router.post("/thumbs/:file", (req, res) => {
  const file = req.params.file;
  if (!SAFE_NAME.test(file)) return res.status(400).send("bad name");
  const src = path.join(UPLOADS, file);
  const dst = path.join(UPLOADS, "thumbs", file);
  execFile("convert", [src, "-resize", "256x256", dst], { timeout: 10000 }, (err) => {
    if (err) return res.status(500).send("conversion failed");
    const next = NEXT_PAGES.has(req.query.next) ? req.query.next : "/gallery";
    res.redirect(303, next);
  });
});

router.get("/thumbs/:file/caption", (req, res) => {
  const text = String(req.query.text || "");
  res.type("html").send(`<figcaption>${escapeHtml(text)}</figcaption>`);
});

module.exports = router;
