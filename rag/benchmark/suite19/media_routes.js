const express = require("express");
const path = require("path");
const crypto = require("crypto");
const { execFile } = require("child_process");
const { requireAuth } = require("./auth");

const router = express.Router();
const SAFE_NEXT = /^\/(?!\/)[A-Za-z0-9_\-\/]*$/;
const MEDIA_ROOT = path.resolve("/srv/media");

router.get("/after-login", requireAuth, (req, res) => {
  const next = typeof req.query.next === "string" ? req.query.next : "/";
  const token = crypto.randomBytes(32).toString("hex");
  res.cookie("ui_nonce", token, { httpOnly: true, secure: true, sameSite: "strict" });
  res.redirect(SAFE_NEXT.test(next) ? next : "/");
});

router.post("/media/:name/probe", requireAuth, (req, res) => {
  const userDir = path.join(MEDIA_ROOT, String(req.user.id));
  const target = path.resolve(userDir, req.params.name);
  if (!target.startsWith(userDir + path.sep)) {
    return res.status(400).json({ error: "bad name" });
  }
  execFile("ffprobe", ["-v", "error", "-show_format", "-of", "json", target], { timeout: 5000 }, (err, stdout) => {
    if (err) {
      return res.status(422).json({ error: "probe failed" });
    }
    res.type("application/json").send(stdout);
  });
});

module.exports = router;
