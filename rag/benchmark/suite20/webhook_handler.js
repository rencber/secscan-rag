const { execFile } = require("child_process");
const { promisify } = require("util");
const crypto = require("crypto");

const run = promisify(execFile);
const ALLOWED_HOSTS = new Set(["hooks.slack.com", "api.pagerduty.com"]);

function checkTarget(raw) {
  const url = new URL(raw);
  if (url.protocol !== "https:" || !ALLOWED_HOSTS.has(url.hostname) || url.port) {
    throw new Error("target not allowed");
  }
  return url;
}

exports.handler = async (event) => {
  const body = JSON.parse(event.body || "{}");
  const target = checkTarget(body.target);
  const ref = String(body.ref || "");
  if (!/^[0-9a-f]{7,40}$/.test(ref)) {
    return { statusCode: 400, body: "bad ref" };
  }
  const { stdout } = await run("git", ["log", "-1", "--format=%s", ref, "--"], { cwd: "/opt/repo" });
  const res = await fetch(target, {
    method: "POST",
    redirect: "error",
    headers: { "content-type": "application/json", "x-request-id": crypto.randomUUID() },
    body: JSON.stringify({ text: stdout.trim() }),
  });
  return { statusCode: res.ok ? 202 : 502, body: "" };
};
