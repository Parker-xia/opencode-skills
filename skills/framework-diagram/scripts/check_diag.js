const fs = require('fs');
const svg = fs.readFileSync(process.argv[2], 'utf8');

function estW(t, s) {
  let w = 0;
  for (const ch of t) {
    const c = ch.codePointAt(0);
    const full = /[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef\u2460-\u24ff]/.test(ch) || '·→σ≥≤∈∝↔①-⑳'.includes(ch);
    w += full ? s * 1.15 : s * 0.7;
  }
  return w;
}

const raw = svg.replace(/<style[\s\S]*?<\/style>/, '').replace(/<title[\s\S]*?<\/title>/, '').replace(/<desc[\s\S]*?<\/desc>/, '');

const rects = [];
const re = /<rect\b([^>]*)\/>/g; let m;
while ((m = re.exec(raw))) {
  const a = m[1];
  const x = parseFloat(/x="([\d.]+)"/.exec(a)?.[1]);
  const y = parseFloat(/y="([\d.]+)"/.exec(a)?.[1]);
  const width = parseFloat(/width="([\d.]+)"/.exec(a)?.[1]);
  const height = parseFloat(/height="([\d.]+)"/.exec(a)?.[1]);
  rects.push({ x, y, width, height });
}

const texts = [];
const tre = /<text\b([^>]*)>([\s\S]*?)<\/text>/g;
while ((m = tre.exec(raw))) {
  const a = m[1], content = m[2].replace(/<[^>]+>/g, '').trim();
  if (!content) continue;
  const x = parseFloat(/x="([\d.]+)"/.exec(a)?.[1]);
  const y = parseFloat(/y="([\d.]+)"/.exec(a)?.[1]);
  let size = 12;
  const fm = /font-size="([\d.]+)"/.exec(a);
  if (fm) size = parseFloat(fm[1]);
  else if (/\blabel\b/.test(a)) size = 15;
  const anchor = /text-anchor="([^"]+)"/.exec(a)?.[1] || 'start';
  const w = estW(content, size);
  const box = anchor === 'middle' ? { x: x - w / 2, y: y - size, w, h: size + 2 } : { x, y: y - size, w, h: size + 2 };
  texts.push({ content, size, box, anchor });
}

// container = smallest rect containing the text box
function container(t) {
  let best = null, bestArea = Infinity;
  for (const r of rects) {
    if (t.box.x >= r.x - 1 && t.box.x + t.box.w <= r.x + r.width + 1 && t.box.y >= r.y - 3 && t.box.y + t.box.h <= r.y + r.height + 3) {
      const area = r.width * r.height;
      if (area < bestArea) { best = r; bestArea = area; }
    }
  }
  return best;
}

const issues = [];
for (const t of texts) {
  const c = container(t);
  if (!c) { issues.push(`no container: "${t.content}"`); continue; }
  const right = t.box.x + t.box.w;
  if (right > c.x + c.width + 0.5) issues.push(`text overflows container: "${t.content}"(size ${t.size}) right=${right.toFixed(0)} > rect right ${c.x + c.width}`);
}

// per-rect blank coverage using texts whose container === rect
const perRect = new Map();
for (const t of texts) {
  const c = container(t);
  if (c) { if (!perRect.has(c)) perRect.set(c, []); perRect.get(c).push(t); }
}
for (const [r, ts] of perRect) {
  if (ts.length < 2 && !/^(research content|key scientific)/i.test(ts[0]?.content || '')) continue;
  let minX = Infinity, maxX = -Infinity;
  for (const t of ts) { minX = Math.min(minX, t.box.x); maxX = Math.max(maxX, t.box.x + t.box.w); }
  const rightBlank = (r.x + r.width - maxX) / r.width * 100;
  const leftBlank = (minX - r.x) / r.width * 100;
  if (rightBlank > 30 || leftBlank > 30) {
    issues.push(`blank inside box: rect(${r.x},${r.y},${r.width}x${r.height}) left=${leftBlank.toFixed(0)}% right=${rightBlank.toFixed(0)}%`);
  }
}

// circle icons: approximate as square box around circle, check overlap with texts whose container is same rect
const circles = [];
const cre = /<circle\b[^>]*cx="([\d.]+)"[^>]*cy="([\d.]+)"[^>]*r="([\d.]+)"/g;
while ((m = cre.exec(raw))) circles.push({ x: +m[1], y: +m[2], r: +m[3] });
for (const ic of circles) {
  const box = { x: ic.x - ic.r, y: ic.y - ic.r, w: ic.r * 2, h: ic.r * 2 };
  for (const t of texts) {
    if (container(t) === null) continue;
    const fullyInside = t.box.x >= ic.x - ic.r && t.box.x + t.box.w <= ic.x + ic.r && t.box.y >= ic.y - ic.r && t.box.y + t.box.h <= ic.y + ic.r;
    if (fullyInside) continue;
    const ox = Math.min(box.x + box.w, t.box.x + t.box.w) - Math.max(box.x, t.box.x);
    const oy = Math.min(box.y + box.h, t.box.y + t.box.h) - Math.max(box.y, t.box.y);
    if (ox > 1 && oy > 1) issues.push(`icon-text overlap: circle@(${ic.x},${ic.y},r${ic.r}) vs "${t.content}"`);
  }
}

console.log(`texts:${texts.length} rect:${rects.length} circle:${circles.length}`);
console.log(issues.length ? issues.join('\n') : 'OK');
