const express = require("express");
const util = require("util");
const { exec } = require("child_process");
const { requireUser } = require("./auth");

const run = util.promisify(exec);
const app = express();
app.use(express.json());
app.use(requireUser);

class Job {
  constructor(payload, user) {
    this.channel = payload.channel || "general";
    this.text = String(payload.text || "").slice(0, 280);
    this.sender = user.handle;
  }

  toArgs() {
    const msg = this.text.replace(/"/g, '\\"');
    return `--channel ${this.channel} --from ${this.sender} --message "${msg}"`;
  }
}

async function dispatch(job) {
  const { stdout } = await run(`/usr/local/bin/notify ${job.toArgs()}`, { timeout: 5000 });
  return stdout.trim();
}

app.post("/notify", async (req, res) => {
  try {
    const id = await dispatch(new Job(req.body, req.user));
    res.json({ ok: true, id });
  } catch (e) {
    res.status(500).json({ ok: false });
  }
});

app.listen(8080);
