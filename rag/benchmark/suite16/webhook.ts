import Koa from "koa";
import Router from "@koa/router";
import bodyParser from "koa-bodyparser";

interface HookConfig {
  target: string;
  events: string[];
}

const app = new Koa();
const router = new Router();
const hooks = new Map<string, HookConfig>();

function normalize(body: any): HookConfig {
  return {
    target: String(body?.callback ?? "").trim(),
    events: Array.isArray(body?.events) ? body.events : ["*"],
  };
}

router.post("/integrations/:id/test", async (ctx) => {
  const cfg = normalize(ctx.request.body);
  if (!/^https?:\/\//i.test(cfg.target)) ctx.throw(400, "unsupported scheme");
  hooks.set(ctx.params.id, cfg);
  const res = await fetch(cfg.target, { method: "POST", body: JSON.stringify({ ping: true }) });
  ctx.body = { status: res.status, preview: (await res.text()).slice(0, 500) };
});

router.get("/sso/done", async (ctx) => {
  const next = ctx.query.return_to as string | undefined;
  ctx.cookies.set("sso_seen", "1", { httpOnly: true, sameSite: "lax" });
  ctx.redirect(next || "/dashboard");
});

app.use(bodyParser());
app.use(router.routes()).use(router.allowedMethods());
app.listen(3000);
