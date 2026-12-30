#!/usr/bin/env node
/* Schritt 2: Szene bildgenau rendern (Chromium + ffmpeg, keine GPU noetig).
   node render.mjs --still 1.2,4.9      einzelne Pruefbilder nach out/still-*.png
   node render.mjs [--fps 30] [--blur 24] [--workers 4]   out/picture.mp4
   Bewegungsunschaerfe: je Bild werden Zwischenbilder ueber eine halbe Bildzeit
   (180-Grad-Verschluss) gemittelt. Ihre Zahl richtet sich nach dem Tempo:
   alle 6 Pixel eines, hoechstens --blur. Zu wenige ergeben Mehrfachkonturen. */
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { once } from "node:events";
import { writeFileSync, mkdirSync, unlinkSync } from "node:fs";
import { cpus } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const { chromium } = createRequire(import.meta.url)("playwright");
const here = dirname(fileURLToPath(import.meta.url)), out = join(here, "out");
const arg = (n, d) => { const i = process.argv.indexOf("--" + n); return i < 0 ? d : process.argv[i + 1]; };
const fps = +arg("fps", 30), blur = +arg("blur", 24), workers = +arg("workers", Math.min(4, cpus().length));
mkdirSync(out, { recursive: true });

async function open(browser) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on("pageerror", (e) => { console.error("Fehler in der Szene:", e.message); process.exitCode = 1; });
  await page.goto(pathToFileURL(join(here, "scene.html")).href);
  await page.evaluate(() => document.fonts.ready);
  return page;
}
const run = (args) => new Promise((ok, no) => {
  const p = spawn("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", ...args], { stdio: ["ignore", "inherit", "inherit"] });
  p.on("exit", (c) => (c ? no(new Error("ffmpeg " + c)) : ok()));
});

const browser = await chromium.launch();
const first = await open(browser);
const total = await first.evaluate(() => window.TOTAL);
writeFileSync(join(out, "cues.json"), JSON.stringify({ total, cues: await first.evaluate(() => window.CUES) }, null, 1));

if (arg("still")) {
  for (const t of arg("still").split(",")) {
    await first.evaluate((x) => window.seek(x), +t);
    await first.screenshot({ path: join(out, `still-${(+t).toFixed(2)}.png`) });
  }
  await browser.close();
  process.exit();
}

const frames = Math.round(total * fps), t0 = Date.now(), BLOCK = 5, shutter = 0.5 / fps;
// Bloecke zu je 5 Bildern: gleiche Zwischenbildzahl im Block, freie Prozesse holen sich den naechsten
const px = await first.evaluate(([n, f, dt]) => Array.from({ length: n }, (_, i) => window.motion(i / f, dt)), [frames, fps, shutter]);
const blocks = [];
for (let a = 0; a < frames; a += BLOCK) {
  const b = Math.min(frames, a + BLOCK);
  blocks.push({ i: blocks.length, a, b, n: Math.max(1, Math.min(blur, Math.ceil(Math.max(...px.slice(a, b)) / 6))) });
}
const shots = blocks.reduce((s, k) => s + (k.b - k.a) * k.n, 0);
const queue = [...blocks].sort((x, y) => y.n - x.n); // schwere zuerst
const part = (i) => `part${String(i).padStart(3, "0")}.mp4`;

async function work(w) {
  const page = w ? await open(browser) : first;
  const cdp = await page.context().newCDPSession(page);
  for (let k; (k = queue.shift()); ) {
    const avg = k.n > 1 ? ["-vf", `tmix=frames=${k.n},select='eq(mod(n,${k.n}),${k.n - 1})',setpts=N/${fps}/TB`] : [];
    const ff = spawn("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", String(fps * k.n), "-i", "-",
      ...avg, "-r", String(fps), "-frames:v", String(k.b - k.a), "-c:v", "libx264", "-preset", "ultrafast", "-crf", "8", "-pix_fmt", "yuv420p", join(out, part(k.i))], { stdio: ["pipe", "inherit", "inherit"] });
    const done = once(ff, "exit");
    for (let f = k.a; f < k.b; f++) for (let s = 0; s < k.n; s++) {
      await page.evaluate((t) => window.seek(t), f / fps + (shutter * s) / k.n);
      const { data } = await cdp.send("Page.captureScreenshot", { format: "jpeg", quality: 95, optimizeForSpeed: true });
      if (!ff.stdin.write(Buffer.from(data, "base64"))) await once(ff.stdin, "drain");
    }
    ff.stdin.end();
    const [code] = await done;
    if (code) throw new Error("ffmpeg " + code);
  }
}
await Promise.all(Array.from({ length: workers }, (_, w) => work(w)));
await browser.close();
writeFileSync(join(out, "parts.txt"), blocks.map((k) => `file '${part(k.i)}'`).join("\n"));
await run(["-f", "concat", "-safe", "0", "-i", join(out, "parts.txt"), "-c", "copy", join(out, "picture.mp4")]);
const s = (Date.now() - t0) / 1000;
for (const k of blocks) unlinkSync(join(out, part(k.i)));
console.log(`${frames} Bilder aus ${shots} Aufnahmen in ${s.toFixed(0)} s (${total.toFixed(1)} s Film, ${workers} Prozesse)`);
