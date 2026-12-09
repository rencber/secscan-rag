import express, { Request, Response } from "express";
import { db } from "./db";

interface HookConfig {
  target: string;
  secret: string;
  filter?: string;
}

const router = express.Router();

function toConfig(body: any): HookConfig {
  return { target: String(body.target ?? ""), secret: String(body.secret ?? ""), filter: body.filter };
}

router.post("/hooks/:id/test", async (req: Request, res: Response) => {
  const hook = await db.hooks.findOne({ id: req.params.id, ownerId: req.user.id });
  if (!hook) return res.status(404).end();
  const cfg = toConfig({ ...hook, ...req.body });
  if (!/^https?:\/\//.test(cfg.target)) return res.status(400).json({ error: "scheme" });
  const sample = await db.events.latest(req.user.id);
  if (cfg.filter && !new RegExp(cfg.filter).test(sample.name)) {
    return res.json({ skipped: true });
  }
  const resp = await fetch(cfg.target, {
    method: "POST",
    headers: { "X-Hook-Secret": cfg.secret, "Content-Type": "application/json" },
    body: JSON.stringify(sample),
  });
  const text = await resp.text();
  res.json({ status: resp.status, body: text.slice(0, 2000) });
});

export default router;
