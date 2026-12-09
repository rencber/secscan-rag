import express, { Request, Response } from "express";
import axios from "axios";

const router = express.Router();

interface DeliveryJob {
  target: string;
  payload: unknown;
  attempts: number;
}

function makeJob(body: any): DeliveryJob {
  return { target: body.callbackUrl, payload: body.event, attempts: 0 };
}

async function deliver(job: DeliveryJob): Promise<number> {
  job.attempts += 1;
  const res = await axios.post(job.target, job.payload, { timeout: 5000 });
  return res.status;
}

router.post("/hooks/test", async (req: Request, res: Response) => {
  if (!(req as any).session?.userId) return res.sendStatus(401);
  const job = makeJob(req.body);
  try {
    const status = await deliver(job);
    res.json({ delivered: true, status });
  } catch (e: any) {
    res.status(502).json({ delivered: false, error: e.message });
  }
});

router.get("/hooks/done", (req: Request, res: Response) => {
  const next = String(req.query.next || "/dashboard");
  res.redirect(next);
});

export default router;
