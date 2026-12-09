const express = require("express");
const axios = require("axios");

const router = express.Router();
const MAX_BYTES = 2 * 1024 * 1024;

async function loadImage(src) {
  const resp = await axios.get(src, {
    responseType: "arraybuffer",
    maxContentLength: MAX_BYTES,
    timeout: 4000,
  });
  return resp;
}

router.get("/avatar/preview", async (req, res) => {
  const src = String(req.query.src || "");
  if (!/^https?:\/\//i.test(src)) {
    return res.status(400).send("bad url");
  }
  try {
    const upstream = await loadImage(src);
    res.set("Content-Type", upstream.headers["content-type"] || "image/png");
    res.send(Buffer.from(upstream.data));
  } catch (err) {
    res.status(502).send(`<p>Could not load image from <b>${src}</b></p>`);
  }
});

module.exports = router;
