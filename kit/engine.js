// Deterministic timeline: seek(t) sets every element's state for time t (seconds) and returns a signature.
const LEAD = 0.10;                      // start a reveal just ahead of the spoken word
function cue(s){
  s = String(s).trim();
  const m = s.match(/^(b([a-z0-9]+)(?::([a-z0-9']+(?:-[a-z][a-z0-9']*)*)(?:#(\d+))?)?|cr|\d+(?:\.\d+)?)((?:[+-]\d+(?:\.\d+)?)*)$/);
  if(!m) throw new Error("bad cue " + s);
  let t;
  if(m[1] === "cr") t = CR;
  else if(m[2] !== undefined){
    const b = T.beats.find(x => String(x.id) === m[2]); if(!b) throw new Error("no beat for cue " + s);
    if(m[3]){ let n = 0; const occ = +(m[4] || 1); const w = b.words.find(w => w.w === m[3] && ++n === occ);
      if(!w) throw new Error("no word for cue " + s); t = w.t0 - LEAD; }
    else t = b.words[0].t0;
  } else t = parseFloat(m[1]);
  for(const o of (m[5].match(/[+-]\d+(?:\.\d+)?/g) || [])) t += parseFloat(o);
  return t;
}
// cubic-bezier(0.16, 1, 0.3, 1)
function bez(x){
  if(x <= 0) return 0; if(x >= 1) return 1;
  const x1 = .16, y1 = 1, x2 = .3, y2 = 1;
  const cx = 3*x1, bx = 3*(x2-x1)-cx, ax = 1-cx-bx, cy = 3*y1, by = 3*(y2-y1)-cy, ay = 1-cy-by;
  let u = x;
  for(let i = 0; i < 8; i++){ const f = ((ax*u+bx)*u+cx)*u - x; const d = (3*ax*u+2*bx)*u+cx; if(Math.abs(d) < 1e-6) break; u -= f/d; }
  u = Math.min(1, Math.max(0, u));
  return ((ay*u+by)*u+cy)*u;
}
const clamp = v => Math.min(1, Math.max(0, v));
const hex = h => [1,3,5].map(i => parseInt(h.slice(i,i+2),16));
const mix = (a,b,k) => "rgb(" + hex(a).map((v,i) => Math.round(v + (hex(b)[i]-v)*k)).join(",") + ")";
const TH = { light:{bg:"#F5F5F7",ink:"#1D1D1F",slate:"#6E6E73",hair:"#D2D2D7"}, dark:{bg:"#111111",ink:"#F5F5F7",slate:"#8E8E93",hair:"#2C2C2E"} };
const DUR = { up:.85, fade:.5, mask:1.0, rule:1.1, rulev:1.1, draw:1.4, pop:.7 };
const stage = document.getElementById("stage");
const scenes = [...document.querySelectorAll(".scene")].map((el,i) => ({el, i, in:cue(el.dataset.in), theme:el.classList.contains("dark") ? "dark" : "light"}));
scenes.sort((a,b) => a.in - b.in); scenes.forEach((s,i) => { s.i = i; s.out = i+1 < scenes.length ? scenes[i+1].in : END; });
const items = [...document.querySelectorAll("[data-at],[data-out],[data-anim]")].map(el => {
  const sc = el.closest(".scene");
  const fx = el.dataset.fx || "fade";
  const it = {el, fx, at: el.dataset.at !== undefined ? cue(el.dataset.at) : -1e9, out: el.dataset.out !== undefined ? cue(el.dataset.out) : null,
              dur: el.dataset.dur ? parseFloat(el.dataset.dur) : DUR[fx], scene: sc ? scenes.find(s => s.el === sc) : null};
  if(el.dataset.anim){ const a = JSON.parse(el.dataset.anim); a.at = cue(a.at); it.anim = a; }
  return it;
});
function seek(t){
  const sig = [];
  // canvas and persistent chrome colours
  let from = scenes[0].theme, to = from, k = 0;
  for(let i = 1; i < scenes.length; i++){
    const p = (t - (scenes[i].in - 0.22)) / 0.38;
    if(p > 0){ from = scenes[i-1].theme; to = scenes[i].theme; k = clamp(p); k = k*k*(3-2*k); }
  }
  for(const key of ["bg","ink","slate","hair"]){
    const v = mix(TH[from][key], TH[to][key], k);
    stage.style.setProperty(key === "bg" ? "--bg" : "--g" + key, v); sig.push(v);
  }
  for(const s of scenes){
    const on = t >= s.in - 0.02 && t < s.out;
    s.on = on; s.el.style.display = on ? "block" : "none";
    if(on){ const q = clamp((t - (s.out - 0.22)) / 0.22); const op = 1 - q*q; s.el.style.opacity = op.toFixed(3); sig.push(s.i, op.toFixed(3)); }
  }
  for(const it of items){
    if(it.scene && !it.scene.on) continue;
    const st = it.el.style, p = (t - it.at) / it.dur;
    let op = 1, tf = "";
    if(p <= 0) op = 0;
    else {
      const e = bez(p);
      if(it.fx === "up"){ op = bez(Math.min(1, p*1.5)); tf = `translateY(${((1-e)*10).toFixed(2)}px)`; }
      else if(it.fx === "fade") op = bez(Math.min(1, p));
      else if(it.fx === "mask") tf = `translateY(${((1-e)*108).toFixed(2)}%)`;
      else if(it.fx === "rule") tf = `scaleX(${e.toFixed(4)})`;
      else if(it.fx === "rulev") tf = `scaleY(${e.toFixed(4)})`;
      else if(it.fx === "draw"){ st.strokeDashoffset = (1-e).toFixed(4); sig.push((1-e).toFixed(4)); }
      else if(it.fx === "pop"){ op = bez(Math.min(1, p*1.5)); tf = `scale(${(0.5 + 0.5*e).toFixed(3)})`; }
    }
    if(it.out !== null){ const q = clamp((t - (it.out - 0.22)) / 0.22); op *= 1 - q*q; }
    if(it.anim){ const e = bez((t - it.anim.at) / it.anim.dur);
      for(const a in it.anim.attr){ const [v0, v1] = it.anim.attr[a]; const v = (v0 + (v1-v0)*e).toFixed(2); it.el.setAttribute(a, v); sig.push(v); } }
    const o = op.toFixed(3);
    st.opacity = o; st.visibility = op <= 0 ? "hidden" : "visible"; st.transform = tf;
    sig.push(o, tf);
  }
  return sig.join("|");
}
window.ready = Promise.all([document.fonts.load('300 100px Inter'), document.fonts.load('400 30px Inter'), document.fonts.load('500 20px Inter'), document.fonts.load('600 30px Inter')]).then(() => document.fonts.ready).then(() => true);
