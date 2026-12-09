import { Request, Response, NextFunction } from "express";
import jwt from "jsonwebtoken";

interface TenantClaims {
  tenantId: string;
  scopes: string[];
  exp: number;
}

const SIGNING_KEY = process.env.WEBHOOK_SIGNING_KEY as string;

export function requireTenant(req: Request, res: Response, next: NextFunction) {
  const header = req.headers.authorization ?? "";
  const token = header.startsWith("Bearer ") ? header.slice(7) : "";
  if (!token || !SIGNING_KEY) {
    return res.status(401).json({ error: "unauthorized" });
  }
  const claims = jwt.decode(token) as TenantClaims | null;
  if (!claims || claims.exp * 1000 < Date.now()) {
    return res.status(401).json({ error: "expired" });
  }
  if (!claims.scopes?.includes("webhooks:write")) {
    return res.status(403).json({ error: "forbidden" });
  }
  (req as any).tenantId = claims.tenantId;
  next();
}
