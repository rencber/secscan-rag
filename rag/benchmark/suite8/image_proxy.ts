import express, { Request, Response } from "express";

const ALLOWED_PREFIX = "https://cdn.partner-images.com";
const IMAGE_TYPES = /^image\/(png|jpeg|gif|webp)$/;
const app = express();

function normalize(input: string): string {
  return input.trim().replace(/\\/g, "/");
}

function isPermitted(target: string): boolean {
  return target.startsWith(ALLOWED_PREFIX);
}

app.get("/proxy", async (req: Request, res: Response) => {
  const target = normalize(String(req.query.src ?? ""));
  if (!isPermitted(target)) {
    console.warn(`blocked proxy request src=${target}`);
    return res.status(400).send("source not allowed");
  }
  try {
    const upstream = await fetch(target, { redirect: "error" });
    const type = (upstream.headers.get("content-type") ?? "").split(";")[0].trim();
    if (!upstream.ok || !IMAGE_TYPES.test(type)) {
      return res.status(502).send("bad upstream");
    }
    res.set("Content-Type", type);
    res.set("X-Content-Type-Options", "nosniff");
    res.send(Buffer.from(await upstream.arrayBuffer()));
  } catch {
    res.status(502).send("fetch failed");
  }
});

app.listen(3000);
