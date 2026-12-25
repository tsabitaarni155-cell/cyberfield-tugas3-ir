"use strict";
/* Alur proyek yang digerakkan gulir. Satu kartu = satu artikel.
   Semua posisi berasal dari data: panjang dokumen, PCA, dan rankings_at5.csv. */
function story(data) {
  const { pipeline: flow, papers, neighbors, meta } = data;
  const root = $("#story");
  const n = (v) => v.toLocaleString("id-ID");
  const order = Object.keys(names);
  const found = (m) => flow.rankings[m].filter((h) => h.relevant).length;
  const best = Math.max(...order.map(found));
  const winners = order.filter((m) => found(m) === best).map((m) => names[m]);
  const steps = [
    ["corpus", "Korpus", `${papers.length} artikel jadi satu arsip`,
      "Setiap kartu adalah satu artikel keamanan siber dari Wikipedia Bahasa Indonesia, hasil crawling Tugas 1."],
    ["index", "Indeks", "Teks dipecah menjadi token",
      `${n(flow.tokens)} token dan ${n(flow.vocabulary)} istilah unik masuk ke indeks. Tinggi batang menunjukkan panjang tiap artikel.`],
    ["vector", "Vektor", "Makna diubah menjadi jarak",
      `MiniLM membaca ${n(meta.n_chunks)} potongan teks dan memberi tiap artikel satu vektor ${meta.dim} dimensi. Artikel yang maknanya mirip cenderung berdekatan.`],
    ["rank", "Peringkat", "Satu kueri, empat urutan",
      `Kueri “${esc(flow.query)}” dijalankan di empat metode. Artikel yang sama bisa menempati posisi berbeda.`],
    ["check", "Evaluasi", "Hasil dicek dengan kunci jawaban",
      `Kartu oranye termasuk ${flow.relevant.length} artikel yang ditandai relevan. Untuk kueri ini ${winners.join(" dan ")} menemukan paling banyak, yaitu ${best}.`],
  ];
  root.innerHTML = `<div class="stick"><canvas id="stage" role="img" aria-label="Animasi 148 kartu artikel yang berubah dari arsip menjadi peringkat"></canvas>
    <div class="tale">${steps.map(([ic, , title, text], i) => `<div class="step" data-step="${i}">${icon(ic, 32)}<h2>${title}</h2><p>${text}</p>${i === 4 ? `<div class="acts"><button class="primary" data-example="0">Coba kueri ini ${icon("arrow")}</button><button class="ghost" data-go="eval">Buka evaluasi</button></div>` : ""}</div>`).join("")}</div>
    <ol class="rail">${steps.map(([, name], i) => `<li><button data-stage="${i}"><i></i><span>${name}</span></button></li>`).join("")}</ol></div>`;
  const cv = $("#stage"), ctx = cv.getContext("2d"), stick = root.firstElementChild;
  const panes = all("#story .step"), rail = all("#story .rail button");
  const N = papers.length, at = new Map(papers.map((p, i) => [p.id, i]));
  const byLength = flow.lengths.map((l, i) => [l, i]).sort((a, b) => b[0] - a[0]);
  const place = [];
  byLength.forEach(([, i], r) => (place[i] = r));
  const sprites = order.flatMap((m, c) => flow.rankings[m].map((h) => ({ ...h, c, base: at.get(h.id) })));
  const reach = [0, 1].map((a) => Math.max(...papers.map((p) => Math.hypot(p.xyz[a], p.xyz[2]))));
  let W, H, box, small, grid, target = 0, now = 0, frame = 0, shown = -1;

  const clamp = (v) => Math.max(0, Math.min(1, v));
  const ease = (t) => (t < 0.5 ? 8 * t ** 4 : 1 - (-2 * t + 2) ** 4 / 2);
  const mix = (a, b, t) => a + (b - a) * t;
  function layout() {
    W = stick.clientWidth;
    H = stick.clientHeight;
    if (!W) return;
    const ratio = Math.min(2, devicePixelRatio);
    cv.width = W * ratio;
    cv.height = H * ratio;
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    small = W < 900;
    box = small
      ? { x: 18, y: W < 760 ? 78 : 104, w: W - 36, h: H * (H < 720 ? 0.45 : 0.5) - (W < 760 ? 78 : 104) }
      : { x: W * 0.4, y: 104, w: W * 0.56, h: H - 176 };
    grid = { s: 0 };
    for (let cols = 6; cols < 26; cols++) {
      const rows = Math.ceil(N / cols), s = Math.min(box.w / cols, (box.h / rows) * 1.36);
      if (s > grid.s) grid = { s, cols, rows };
    }
    draw();
  }
  // Keadaan kartu [x tengah, y tengah, lebar, tinggi, radius] pada tiap tahap.
  function cardAt(i, stage, turned) {
    const { x, y, w, h } = box;
    if (stage === 0) {
      const { s, cols, rows } = grid, ch = s / 1.36;
      return [x + (w - s * cols) / 2 + ((i % cols) + 0.5) * s, y + (h - ch * rows) / 2 + (Math.floor(i / cols) + 0.5) * ch, s * 0.86, ch * 0.82, Math.min(5, s * 0.1)];
    }
    if (stage === 1) {
      const step = w / N, bh = Math.max(2, (flow.lengths[i] / byLength[0][0]) * (h - 40));
      return [x + (place[i] + 0.5) * step, y + h - bh / 2, Math.max(1.4, step * 0.62), bh, 1];
    }
    const [a, b, c] = turned[i];
    return [x + w / 2 + (a / reach[0]) * w * 0.47, y + h / 2 + (b / reach[1]) * h * 0.47, 8 + c * 5, 8 + c * 5, 6];
  }
  function sheet(x, y, w, h, r, fill, stroke) {
    ctx.beginPath();
    ctx.roundRect(x - w / 2, y - h / 2, w, h, Math.min(r, w / 2, h / 2));
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 1; ctx.stroke(); }
  }
  function fit(text, width) {
    if (ctx.measureText(text).width <= width) return text;
    while (text.length > 2 && ctx.measureText(text + "…").width > width) text = text.slice(0, -1);
    return text.trimEnd() + "…";
  }
  function lines(text, width) {
    if (ctx.measureText(text).width <= width) return [text];
    const words = text.split(" ");
    let one = words.shift();
    while (words.length && ctx.measureText(one + " " + words[0]).width <= width) one += " " + words.shift();
    return [fit(one, width), words.length ? fit(words.join(" "), width) : ""];
  }
  function draw() {
    if (!W || !box) return;
    const s = now, from = Math.min(3, Math.floor(s)), f = s - from;
    ctx.clearRect(0, 0, W, H);
    const turned = papers.map((p) => turn(p.xyz, 0.1, (s - 2) * 0.55));
    // Garis tetangga terdekat pada tahap vektor.
    const web = clamp(1 - Math.abs(s - 2) * 2.2);
    if (web > 0) {
      ctx.strokeStyle = `rgba(255,255,255,${0.17 * web})`;
      ctx.lineWidth = 1;
      ctx.beginPath();
      neighbors.forEach((list, i) => {
        const a = cardAt(i, 2, turned);
        list.forEach((j) => { const b = cardAt(j, 2, turned); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); });
      });
      ctx.stroke();
    }
    const quiet = clamp((s - 2) * 2), label = clamp(1 - s * 4);
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    const px = Math.max(8, Math.min(13, grid.s * 0.24));
    for (let i = 0; i < N; i++) {
      const lead = (from === 1 ? place[i] : i) / N;
      const e = from > 1 ? 1 : ease(clamp((f - lead * 0.4) / 0.6));
      const a = cardAt(i, Math.min(from, 2), turned), b = from > 1 ? a : cardAt(i, from + 1, turned);
      // Lebar kartu menyusut lebih dulu supaya perpindahannya tetap terbaca.
      const slim = clamp(e * 2.6);
      const v = a.map((q, k) => mix(q, b[k], k === 2 || (k === 3 && from === 1) ? slim : e));
      ctx.globalAlpha = 1 - quiet * 0.94;
      sheet(...v, "#ededeb");
      if (label > 0 && grid.s > 30) {
        ctx.globalAlpha = label;
        ctx.fillStyle = "#0b0b0c";
        ctx.font = `600 ${px}px Manrope, sans-serif`;
        ctx.fillText(papers[i].id, v[0], v[1] + 0.5);
      }
    }
    // Keterangan panjang artikel pada tahap indeks.
    const axis = clamp(1 - Math.abs(s - 1) * 3.2);
    if (axis > 0) {
      const mean = flow.tokens / N, y = box.y + box.h - (mean / byLength[0][0]) * (box.h - 40);
      ctx.globalAlpha = axis;
      ctx.strokeStyle = "#ff5a1f";
      ctx.setLineDash([4, 5]);
      ctx.beginPath();
      ctx.moveTo(box.x, y);
      ctx.lineTo(box.x + box.w, y);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = "#fff";
      ctx.font = "600 13px Manrope, sans-serif";
      ctx.textAlign = "left";
      ctx.fillText(`${papers[byLength[0][1]].title}, ${n(byLength[0][0])} token`, box.x + 14, box.y + 44);
      ctx.textAlign = "right";
      ctx.fillText(`Rata-rata ${n(Math.round(mean))} token`, box.x + box.w, y - 14);
    }
    // Empat kolom peringkat. Setiap kartu terbang dari titik artikelnya.
    if (s > 2) {
      const gap = small ? 6 : 12, cw = (box.w + gap) / 4, top = box.y + 34;
      const rh = Math.min(small ? 50 : 150, (box.h - 34 - 40) / 5);
      const judged = clamp((s - 3) * 1.6 - 0.2);
      sprites.forEach((p, i) => {
        const e = ease(clamp(((s - 2) - (p.rank - 1) * 0.07 - p.c * 0.04) / 0.6));
        if (e <= 0) return;
        const a = cardAt(p.base, 2, turned);
        const v = [box.x + cw * p.c + (cw - gap) / 2, top + rh * (p.rank - 0.5), cw - gap, rh - (small ? 5 : 8), 8].map((q, k) => mix(a[k], q, e));
        const j = ease(clamp(judged * 1.6 - i * 0.02));
        ctx.globalAlpha = clamp(e * 6);
        const to = p.relevant ? [255, 90, 31] : [30, 30, 32];
        sheet(...v, `rgb(${[237, 237, 235].map((q, k) => Math.round(mix(q, to[k], j)))})`, !p.relevant && j > 0.2 ? `rgba(255,255,255,${0.16 * j})` : "#0b0b0c");
        const ink = clamp((e - 0.75) * 4);
        if (!ink) return;
        ctx.globalAlpha = ink;
        ctx.fillStyle = !p.relevant && j > 0.45 ? "#b4b4b8" : "#0b0b0c";
        const left = v[0] - v[2] / 2;
        if (small || v[2] < 118) {
          ctx.textAlign = "center";
          ctx.font = `700 ${small ? 13 : 15}px Manrope, sans-serif`;
          ctx.fillText(p.id, v[0], v[1] + 0.5);
        } else {
          ctx.textAlign = "left";
          ctx.font = "700 20px Manrope, sans-serif";
          ctx.fillText(p.rank, left + 14, v[1] + 1);
          ctx.font = "600 13.5px Manrope, sans-serif";
          const [one, two] = lines(p.title, v[2] - 54);
          const mid = v[1] - (two ? 18 : 9);
          ctx.fillText(one, left + 42, mid);
          if (two) ctx.fillText(two, left + 42, mid + 18);
          ctx.font = "500 12px Manrope, sans-serif";
          ctx.fillText(p.id, left + 42, mid + (two ? 38 : 20));
        }
      });
      const show = clamp((s - 2.55) * 3), count = clamp((s - 3.55) * 3);
      order.forEach((m, c) => {
        const x = box.x + cw * c + (small ? (cw - gap) / 2 : 2);
        ctx.textAlign = small ? "center" : "left";
        ctx.globalAlpha = show;
        ctx.fillStyle = "#fff";
        ctx.font = `700 ${small ? 12 : 15}px Manrope, sans-serif`;
        ctx.fillText(small ? shorts[m] : names[m], x, box.y + 12);
        ctx.globalAlpha = count;
        ctx.font = `600 ${small ? 12 : 14}px Manrope, sans-serif`;
        ctx.fillText(small ? `${found(m)}/5` : `${found(m)} dari 5 relevan`, x, top + rh * 5 + 20);
      });
    }
    ctx.globalAlpha = 1;
  }
  function sync() {
    const active = Math.round(now);
    if (active !== shown) {
      shown = active;
      panes.forEach((p, i) => {
        p.classList.toggle("on", i === active);
        p.classList.toggle("past", i < active);
        p.inert = i !== active;
      });
      rail.forEach((b, i) => (i === active ? b.setAttribute("aria-current", "step") : b.removeAttribute("aria-current")));
    }
    rail.forEach((b, i) => b.firstElementChild.style.setProperty("--p", clamp(now - i + 1)));
  }
  function tick() {
    frame = 0;
    now += (target - now) * 0.16;
    if (!motion || Math.abs(target - now) < 0.002) now = target;
    sync();
    draw();
    if (now !== target) frame = requestAnimationFrame(tick);
  }
  // Tiap tahap berhenti sebentar untuk dibaca, lalu berpindah di sisa guliran.
  function read() {
    const r = root.getBoundingClientRect(), run = r.height - H;
    if (!W || r.top > innerHeight || r.bottom < 0) return;
    const u = clamp(-r.top / run) * 5, k = Math.min(4, Math.floor(u));
    const s = k === 4 ? 4 : k + clamp((u - k - 0.42) / 0.58);
    target = motion ? s : Math.round(s);
    if (!frame) frame = requestAnimationFrame(tick);
  }
  rail.forEach((b, i) => (b.onclick = () => {
    const run = root.offsetHeight - H;
    const top = root.getBoundingClientRect().top + view.scrollTop;
    view.scrollTo({ top: top + (run * (i + 0.2)) / 5, behavior: motion ? "smooth" : "instant" });
  }));
  new ResizeObserver(() => { layout(); read(); }).observe(stick);
  document.fonts.ready.then(() => { layout(); sync(); });
  view.addEventListener("scroll", read, { passive: true });
}
