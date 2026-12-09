import { Router, Request, Response } from "express";
import { prisma } from "./db";
import { requireLogin } from "./auth";

const router = Router();

function pickDocumentId(req: Request): number {
  return Number(req.params.docId);
}

router.get("/documents/:docId", requireLogin, async (req: Request, res: Response) => {
  const doc = await prisma.document.findUnique({ where: { id: pickDocumentId(req) } });
  if (!doc) return res.status(404).end();
  res.json(doc);
});

router.patch("/account", requireLogin, async (req: Request, res: Response) => {
  const changes = { ...req.body, updatedAt: new Date() };
  const user = await prisma.user.update({
    where: { id: req.user!.id },
    data: changes,
  });
  res.json({ id: user.id, email: user.email, displayName: user.displayName });
});

export default router;
