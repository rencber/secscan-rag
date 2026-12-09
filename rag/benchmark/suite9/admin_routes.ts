import express from "express";
import crypto from "crypto";
import { execFile } from "child_process";
import { requireAdmin } from "./auth";

const router = express.Router();
const EXPORTABLE = new Set(["orders", "customers", "products"]);
const BASE = "https://app.invalid";

router.post("/admin/exports", requireAdmin, (req, res) => {
  const table = String(req.body.table ?? "");
  if (!EXPORTABLE.has(table)) {
    return res.status(400).json({ error: "unknown table" });
  }
  const id = crypto.randomBytes(16).toString("hex");
  const args = ["--data-only", "--table", table, "--file", `/var/exports/${id}.sql`, process.env.PGDATABASE ?? "app"];
  execFile("pg_dump", args, { timeout: 60_000 }, (err) => {
    if (err) console.error("export failed", id, err.code);
  });
  res.status(202).json({ id });
});

router.get("/login/continue", (req, res) => {
  const next = String(req.query.next ?? "/");
  let target = "/";
  try {
    const u = new URL(next, BASE);
    if (u.origin === BASE && !u.pathname.startsWith("//")) {
      target = u.pathname + u.search;
    }
  } catch {
    target = "/";
  }
  res.redirect(target);
});

export default router;
