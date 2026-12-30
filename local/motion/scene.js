/* Deterministische Szene: seek(t) liefert zu jeder Zeit exakt dasselbe Bild.
   Regeln: kein Math.random, kein Date, keine CSS-Animation, alles in EINER Timeline. */
const V = Object.fromEntries(VOICE.lines.map((l) => [l.id, l]));
const TOTAL = VOICE.total;
const NS = "http://www.w3.org/2000/svg";
const $ = (id) => document.getElementById(id);
const el = (parent, tag, attrs) => {
  const e = document.createElementNS(NS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  return parent.appendChild(e);
};
let seed = 7;
const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647); // fester Zufall

/* ---------- Kulisse ---------- */
const stars = [];
for (let i = 0; i < 70; i++) {
  const r = 1.5 + rnd() * 3;
  stars.push({ e: el($("stars"), "circle", { cx: rnd() * 1080, cy: rnd() * 1050, r, fill: "#fff" }), p: rnd() * 6.28, f: 1.2 + rnd() * 2 });
}
const skyline = (g, n, base, hMin, hMax, fill, win) => {
  for (let i = 0, x = -160; i < n; i++) {
    const w = 100 + rnd() * 110, h = hMin + rnd() * (hMax - hMin);
    el(g, "rect", { x, y: base - h, width: w + 2, height: h + 60, rx: 8, fill, class: "house" });
    if (win) for (let y = base - h + 34; y < base - 60; y += 52)
      for (let k = x + 22; k < x + w - 30; k += 40) if (rnd() > 0.62) el(g, "rect", { x: k, y, width: 16, height: 22, rx: 3, class: "win", fill: "#ffd98a", opacity: 0.35 + rnd() * 0.4 });
    x += w;
  }
};
skyline($("far"), 10, 1470, 380, 640, "#3a2d80", false);
skyline($("near"), 10, 1470, 170, 400, "#271e62", true);
for (let y = 1018; y < 1386; y += 30) el($("slats"), "rect", { x: 270, y, width: 540, height: 5, fill: "#737aa8" });
const goods = ["#ff6b5e", "#5cc8f2", "#fff", "#8fd66b", "#ff9fb2", "#6d5ce0"];
for (let s = 0; s < 3; s++) for (let i = 0; i < 6; i++) {
  const h = 46 + rnd() * 34, base = [1150, 1270, 1396][s];
  el($("goods"), "rect", { x: 322 + i * 78, y: base - h, width: 48, height: h, rx: 10, fill: goods[(i + s * 2) % 6] });
}
for (let i = 0; i < 8; i++) {
  const x = 172 + i * 92;
  el($("awning"), "path", { d: `M${x} 916 h92 v72 a46 40 0 0 1 -92 0z`, fill: i % 2 ? "#fff4e6" : "#ff6b5e" });
}
const sparks = [];
for (let i = 0; i < 14; i++) sparks.push(el($("sparks"), "circle", { cx: 540, cy: 1606, r: 6 + rnd() * 8, fill: ["#ffc95c", "#fff", "#5cf2e3"][i % 3], opacity: 0 }));
const ghosts = [];
for (let i = 0; i < 6; i++) ghosts.push(el($("ghosts"), "circle", { r: 46 - i * 6, fill: "#6ff5e8", opacity: 0 }));

/* ---------- Untertitel, wortgenau zur Stimme ---------- */
const tl = gsap.timeline({ paused: true });
const groups = [["uhr", "zu"], ["frage", "jetzt"], ["ki"], ["nachts"], ["morgens"]]; // je Gruppe steht der Text zusammen
groups.forEach((ids, gi) => {
  const box = document.createElement("div");
  box.className = "cap";
  $("caps").appendChild(box);
  const words = [];
  ids.forEach((id) => {
    V[id].words.forEach((w) => {
      const m = document.createElement("span"), s = document.createElement("span");
      m.className = "mask"; s.className = "word" + (w.hot ? " hot" : ""); s.textContent = w.w;
      m.appendChild(s); box.appendChild(m); words.push(s);
      // 80 ms Vorlauf: das Auge soll dem Ohr minimal voraus sein
      tl.fromTo(s, { yPercent: 118, rotation: 5 }, { yPercent: 0, rotation: 0, duration: 0.42, ease: "expo.out" }, Math.max(0, w.t - 0.08));
    });
    const br = document.createElement("div");
    br.style.cssText = "flex-basis:100%;height:0"; box.appendChild(br);
  });
  const next = groups[gi + 1] ? V[groups[gi + 1][0]].start : V.marke.start;
  tl.to(words, { yPercent: -118, duration: 0.26, ease: "power3.in", stagger: 0.012 }, Math.max(next - 0.42, V[ids[ids.length - 1]].end - 0.06));
});

/* ---------- Leitobjekt ---------- */
const orb = { x: -160, y: 700, s: 1, sx: 1, sy: 1, o: 0, look: 0, blink: 1, trail: 0 };
const cue = [];
const sfx = (t, type) => cue.push({ t: +t.toFixed(3), type });

/* ---------- Kamera: alle Ebenen haengen an EINEM Wert (Parallaxe) ---------- */
const cam = { z: 1.0, y: 0 };
gsap.set("#phone", { y: 1500, rotation: 9, svgOrigin: "540 1200" });
// Ursprung und Skalierung immer im selben Aufruf setzen, sonst verspringt das Element
gsap.set("#b1", { svgOrigin: "312 994", scale: 0 }); gsap.set("#b2", { svgOrigin: "764 1240", scale: 0 });
gsap.set("#b3", { svgOrigin: "312 1376", scale: 0 }); gsap.set("#dots", { svgOrigin: "764 1124", scale: 0 });
gsap.set("#sign", { svgOrigin: "540 1078" }); gsap.set("#plate", { svgOrigin: "540 1194" });

/* 1 · Laden schliesst (Bewegung ab Bild 0) */
tl.fromTo(cam, { z: 1.16, y: -40 }, { z: 1.0, y: 0, duration: 3.1, ease: "power3.out" }, 0);
tl.fromTo("#shutter", { y: -230 }, { y: 0, duration: 0.62, ease: "power2.in" }, 0);
tl.to("#shutter", { y: -16, duration: 0.1, ease: "power2.out" }, 0.62).to("#shutter", { y: 0, duration: 0.12, ease: "power2.in" }, 0.72);
tl.fromTo("#shop", { y: 0 }, { y: 9, duration: 0.05, ease: "none", repeat: 1, yoyo: true }, 0.62); // Aufprall
sfx(0.0, "shutter"); sfx(0.62, "thud");
tl.fromTo("#sign", { rotation: -34, opacity: 0 }, { rotation: 0, duration: 2.3, ease: "elastic.out(1.1,0.28)" }, V.zu.start + 0.05);
tl.to("#sign", { opacity: 1, duration: 0.08 }, V.zu.start + 0.05);
sfx(V.zu.start + 0.08, "tick");

/* 2 · Telefon kommt, Kunde fragt */
const T2 = V.frage.start - 0.3;
tl.to(cam, { z: 0.86, y: 70, duration: 1.0, ease: "power3.inOut" }, T2);
tl.to("#phone", { y: 0, rotation: 0, duration: 0.95, ease: "back.out(1.25)" }, T2);
sfx(T2, "whoosh");
tl.to("#b1", { scale: 1, duration: 0.5, ease: "back.out(1.9)" }, V.frage.start + 0.72);
sfx(V.frage.start + 0.74, "pop");
for (let i = 0; i < 8; i++) // Vibration: 2 Bilder je Schwung, klingt aus (schneller wuerde bei 30 fps flimmern)
  tl.to("#phone", { x: i === 7 ? 0 : (i % 2 ? -1 : 1) * 9 * (1 - i / 8), duration: 2 / 30, ease: "sine.inOut" }, V.jetzt.start + (i * 2) / 30);
sfx(V.jetzt.start, "buzz");

/* 3 · Assistent fliegt im Bogen herein: ausholen, fliegen, landen (squash), antworten */
const T3 = V.ki.start - 0.42;
tl.set(orb, { o: 1, x: -150, y: 1020 }, T3);
tl.to(orb, { x: 346, duration: 0.72, ease: "power1.inOut" }, T3);
tl.to(orb, { y: 520, duration: 0.36, ease: "power2.out" }, T3).to(orb, { y: 728, duration: 0.36, ease: "power2.in" }, T3 + 0.36);
tl.to(orb, { sx: 0.84, sy: 1.18, duration: 0.3 }, T3 + 0.36);
tl.fromTo(orb, { s: 1.5 }, { s: 0.74, duration: 0.72, ease: "power2.inOut", immediateRender: false }, T3);
tl.to(orb, { trail: 1, duration: 0.1 }, T3).to(orb, { trail: 0, duration: 0.25 }, T3 + 0.66);
tl.to(orb, { sx: 1.34, sy: 0.68, duration: 0.07, ease: "power2.out" }, T3 + 0.72);
tl.to(orb, { sx: 1, sy: 1, duration: 0.85, ease: "elastic.out(1.2,0.35)" }, T3 + 0.79);
sfx(T3, "whoosh"); sfx(T3 + 0.72, "land");
tl.fromTo("#phone", { y: 0 }, { y: 16, duration: 0.08, ease: "power2.out", immediateRender: false }, T3 + 0.72);
tl.to("#phone", { y: 0, duration: 0.6, ease: "elastic.out(1,0.4)" }, T3 + 0.8);
tl.set("#state", { textContent: "antwortet …", fill: "#5cf2e3" }, T3 + 0.74);
tl.to(orb, { look: 1, duration: 0.25, ease: "power2.inOut" }, T3 + 1.0);
tl.to("#dots", { scale: 1, duration: 0.3, ease: "back.out(2)" }, V.ki.start + 0.42);
tl.to("#dots", { scale: 0, duration: 0.14, ease: "power2.in" }, V.ki.start + 1.16);
tl.to("#b2", { scale: 1, duration: 0.55, ease: "back.out(1.7)" }, V.ki.start + 1.28);
sfx(V.ki.start + 1.3, "pop2");
tl.set("#state", { textContent: "immer erreichbar" }, V.ki.start + 1.3);
tl.to("#b3", { scale: 1, duration: 0.5, ease: "back.out(2)" }, V.nachts.start + 0.55);
sfx(V.nachts.start + 0.57, "pop");

/* 4 · Nacht wird Morgen, Chat wird zur Karte (Formwechsel statt Schnitt) */
const T4 = V.morgens.start - 0.62;
tl.to(orb, { look: 0, duration: 0.2 }, T4 - 0.25);
tl.to("#phone", { y: 1500, rotation: -8, duration: 0.8, ease: "power3.in" }, T4 + 0.12);
tl.to(orb, { sy: 0.8, sx: 1.15, duration: 0.14, ease: "power2.out" }, T4 - 0.14); // Ausholen
tl.to(orb, { sy: 1.16, sx: 0.88, duration: 0.18 }, T4).to(orb, { sx: 1, sy: 1, duration: 0.7, ease: "elastic.out(1,0.4)" }, T4 + 0.5);
tl.to(orb, { x: 868, duration: 0.95, ease: "power2.inOut" }, T4);
tl.to(orb, { y: 690, s: 1.12, duration: 0.95, ease: "power3.out" }, T4);
tl.to(orb, { trail: 1, duration: 0.1 }, T4).to(orb, { trail: 0, duration: 0.3 }, T4 + 0.6);
sfx(T4, "whoosh");
tl.to(cam, { z: 1.0, y: 0, duration: 1.3, ease: "power3.inOut" }, T4);
tl.to("#moon", { y: -520, duration: 1.1, ease: "power2.in" }, T4);
tl.to("#stars", { opacity: 0, duration: 0.8 }, T4 + 0.1);
tl.to("#far rect", { fill: "#a9a0dc", duration: 1.2, ease: "power1.inOut" }, T4 + 0.1);
tl.to("#near .house", { fill: "#7d74bd", duration: 1.2, ease: "power1.inOut" }, T4 + 0.1);
tl.to("#near .win", { opacity: 0, duration: 0.9 }, T4 + 0.1);
tl.to(["#day", "#wallD", "#streetDay"], { opacity: 1, duration: 1.2, ease: "power1.inOut" }, T4 + 0.1);
tl.fromTo("#sun", { y: 420 }, { y: 0, opacity: 1, duration: 1.7, ease: "power3.out" }, T4 + 0.3);
tl.to("#shutter", { y: -400, duration: 0.8, ease: "power3.inOut" }, V.morgens.start + 0.12);
sfx(V.morgens.start + 0.12, "shutterUp");
const TF = V.morgens.start + 0.55;
tl.to("#plate", { scaleX: 0, duration: 0.13, ease: "power2.in" }, TF);
tl.set("#signText", { textContent: "OFFEN" }, TF + 0.13).set("#plateBg", { fill: "#29c98a" }, TF + 0.13);
tl.to("#plate", { scaleX: 1, duration: 0.42, ease: "back.out(2.4)" }, TF + 0.13);
tl.to("#sign", { rotation: 9, duration: 0.14, ease: "power2.out" }, TF).to("#sign", { rotation: 0, duration: 1.4, ease: "elastic.out(1.1,0.3)" }, TF + 0.14);
const TC = V.morgens.start + 0.82;
gsap.set("#card", { svgOrigin: "540 1614" }); gsap.set("#check", { scale: 0, svgOrigin: "806 1540" });
tl.set("#card", { opacity: 1 }, TC);
tl.fromTo("#card", { y: -1500, rotation: -13, scale: 0.8 }, { y: 0, rotation: 0, scale: 1, duration: 0.5, ease: "power2.in", immediateRender: false }, TC);
tl.fromTo("#cardShadow", { opacity: 0, scale: 0.4, svgOrigin: "540 1626" }, { opacity: 1, scale: 1, duration: 0.5, ease: "power2.in" }, TC);
tl.to("#card", { scaleY: 0.86, scaleX: 1.06, duration: 0.07, ease: "power2.out" }, TC + 0.5).to("#card", { scaleX: 1, scaleY: 1, duration: 0.75, ease: "elastic.out(1.1,0.38)" }, TC + 0.57);
sfx(TC + 0.5, "thud");
sparks.forEach((s, i) => {
  const a = -Math.PI * (0.04 + 0.92 * (i / 13)), d = 330 + rnd() * 190;
  tl.set(s, { opacity: 1 }, TC + 0.5);
  tl.to(s, { x: Math.cos(a) * d * 1.25, duration: 0.8, ease: "power3.out" }, TC + 0.5);
  tl.to(s, { y: Math.sin(a) * d * 0.55, duration: 0.8, ease: "power3.out" }, TC + 0.5);
  tl.to(s, { opacity: 0, scale: 0.2, transformOrigin: "50% 50%", duration: 0.35 }, TC + 0.92);
});
const TK = V.morgens.end - 0.42;
tl.to("#check", { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, TK);
const len = $("tick").getTotalLength();
gsap.set("#tick", { strokeDasharray: len, strokeDashoffset: len });
tl.to("#tick", { strokeDashoffset: 0, duration: 0.3, ease: "power2.out" }, TK + 0.14);
sfx(TK + 0.12, "ding");
tl.to(orb, { y: "-=54", duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1 }, TK + 0.1); // Freude

/* 5 · Leitobjekt wird zur Blende und dann zum i-Punkt der Marke */
const T5 = V.marke.start - 0.5;
tl.to(orb, { x: 540, y: 860, duration: 0.5, ease: "power3.inOut" }, T5);
tl.to(orb, { sx: 0.8, sy: 0.8, duration: 0.2, ease: "power2.in" }, T5 + 0.22);
tl.set("#brand", { opacity: 1 }, T5 + 0.4);
tl.fromTo("#iris", { attr: { r: 0, cy: 860 } }, { attr: { r: 1420, cy: 860 }, duration: 0.7, ease: "power3.inOut", immediateRender: false }, T5 + 0.4);
sfx(T5 + 0.34, "whooshBig");
tl.to(orb, { sx: 1.5, sy: 1.5, duration: 0.5, ease: "back.out(2)" }, T5 + 0.46);
tl.to(orb, { x: 767, duration: 0.55, ease: "power1.inOut" }, V.marke.start + 0.34);
tl.to(orb, { y: 560, duration: 0.27, ease: "power2.out" }, V.marke.start + 0.34).to(orb, { y: 668, duration: 0.28, ease: "power2.in" }, V.marke.start + 0.61);
tl.to(orb, { sx: 1, sy: 1, duration: 0.45, ease: "power2.inOut" }, V.marke.start + 0.4);
tl.to(orb, { sx: 1.3, sy: 0.72, duration: 0.07, ease: "power2.out" }, V.marke.start + 0.89).to(orb, { sx: 1, sy: 1, duration: 0.9, ease: "elastic.out(1.2,0.35)" }, V.marke.start + 0.96);
sfx(V.marke.start + 0.89, "land");
const TM = V.marke.start + 0.08;
tl.from("#lK", { x: 190, opacity: 0, duration: 0.6, ease: "back.out(1.6)" }, TM);
tl.from("#lI", { x: -190, opacity: 0, duration: 0.6, ease: "back.out(1.6)" }, TM);
tl.from("#lU", { scale: 0.2, svgOrigin: "560 860", opacity: 0, duration: 0.55, ease: "back.out(2)" }, TM + 0.1);
sfx(TM + 0.05, "logo");
tl.from("#lName", { y: 60, opacity: 0, duration: 0.6, ease: "expo.out" }, V.marke.start + 0.42);
tl.from("#line", { scaleX: 0, svgOrigin: "540 1142", duration: 0.6, ease: "expo.out" }, V.marke.start + 0.66);
tl.from("#lA", { y: 46, opacity: 0, duration: 0.55, ease: "expo.out" }, V.claim.start - 0.06);
tl.from("#lB", { y: 46, opacity: 0, duration: 0.55, ease: "expo.out" }, V.claim.start + 0.52);
tl.fromTo("#logo", { scale: 1, svgOrigin: "540 960" }, { scale: 1.035, duration: TOTAL - V.marke.start, ease: "none", immediateRender: false }, V.marke.start);
/* Zwinkern */
[1, 7.4, 8.9, 11.4, V.claim.start + 0.3, V.claim.end + 0.35].forEach((t) => tl.to(orb, { blink: 0.08, duration: 0.07, yoyo: true, repeat: 1 }, t));
tl.set({}, {}, TOTAL);

/* ---------- Bild zu Zeitpunkt t ---------- */
const pos = (t) => { tl.time(Math.max(0, t), true); return [orb.x, orb.y, orb.trail]; };
window.TOTAL = TOTAL;
window.CUES = cue.sort((a, b) => a.t - b.t);
window.seek = (t) => {
  const old = ghosts.map((_, i) => pos(t - 0.022 * (i + 1)));
  tl.time(t, true);
  ghosts.forEach((g, i) => { g.setAttribute("cx", old[i][0]); g.setAttribute("cy", old[i][1]); g.setAttribute("opacity", orb.trail * (0.34 - i * 0.05)); });
  // Leben im Stillstand: kleine, langsame Eigenbewegung
  const fx = Math.sin(t * 1.7) * 4, fy = Math.sin(t * 2.3 + 1) * 7;
  $("orb").setAttribute("transform", `translate(${orb.x + fx} ${orb.y + fy}) scale(${orb.s})`);
  $("orb").setAttribute("opacity", orb.o);
  $("body").setAttribute("transform", `scale(${orb.sx} ${orb.sy})`);
  $("orbHalo").setAttribute("transform", `scale(${1 + Math.sin(t * 3.1) * 0.06})`);
  $("eyes").setAttribute("transform", `translate(${orb.look * 10} ${orb.look * 14 }) scale(1 ${orb.blink})`);
  const layer = (id, k) => $(id).setAttribute("transform", `translate(${540 * (1 - (1 + (cam.z - 1) * k))} ${1480 * (1 - (1 + (cam.z - 1) * k)) + cam.y * k})`
    + ` scale(${1 + (cam.z - 1) * k})`);
  layer("far", 0.3); layer("near", 0.6);
  gsap.set("#shop", { scale: cam.z, svgOrigin: "540 1480", x: 0 });
  stars.forEach((s) => s.e.setAttribute("opacity", 0.45 + 0.4 * Math.sin(t * s.f + s.p)));
};
/* Weg in Pixeln, den das schnellste Element zwischen t und t+dt zuruecklegt.
   Der Renderer waehlt danach die Zahl der Zwischenbilder fuer die Unschaerfe. */
const tracked = [...document.querySelectorAll("#phone, #card, #shop, #plate, #shutter, #body, #iris, #b1, #b2, #b3, #check, #moon, #sun, #lK, #lI, #lU, #lName, #lA, #lB, #sparks circle, .word")];
const boxes = () => tracked.map((e) => { const b = e.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; });
window.motion = (t, dt) => {
  seek(t); const a = boxes(); seek(t + dt); const b = boxes();
  return Math.max(...a.map((p, i) => Math.max(...p.map((v, k) => Math.abs(v - b[i][k])))));
};
seek(0);
/* Vorschau im Browser: scene.html?play */
if (location.search.includes("play")) { const s = performance.now(); (function f() { seek(((performance.now() - s) / 1000) % TOTAL); requestAnimationFrame(f); })(); }
