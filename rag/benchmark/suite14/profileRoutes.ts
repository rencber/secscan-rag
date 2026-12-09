import { Router, Request, Response } from "express";
import { requireSession } from "./auth";
import { Users } from "./repo";

const router = Router();

router.post("/settings/profile", requireSession, async (req: Request, res: Response) => {
  const user = await Users.findById(req.session.userId);
  if (!user) {
    return res.status(404).json({ error: "not found" });
  }
  const changes = { ...req.body, updatedAt: new Date() };
  Object.assign(user, changes);
  await Users.save(user);
  res.json({ id: user.id, displayName: user.displayName });
});

function nextLocation(req: Request): string {
  const target = (req.query.next as string) || "/dashboard";
  return target;
}

router.get("/login/complete", requireSession, (req: Request, res: Response) => {
  res.redirect(302, nextLocation(req));
});

export default router;
