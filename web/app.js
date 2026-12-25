"use strict";
const $ = (s) => document.querySelector(s), all = (s) => [...document.querySelectorAll(s)];
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => "&#" + c.charCodeAt(0) + ";");
const num = (v, d = 4) => (+v).toLocaleString("id-ID", { minimumFractionDigits: d, maximumFractionDigits: d });
const names = { bm25: "BM25", tfidf: "TF-IDF + Cosine", semantic: "Semantic Search", hybrid: "Hybrid RRF" };
const shorts = { bm25: "BM25", tfidf: "TF-IDF", semantic: "Semantic", hybrid: "Hybrid" };
const about = {
  bm25: ["Mencocokkan kata", "Mengurutkan artikel berdasarkan kecocokan istilah, frekuensi kata, dan panjang dokumen.", "Pakai saat kamu tahu istilahnya, misalnya “injeksi SQL”."],
  tfidf: ["Mengukur sudut", "Mengukur kemiripan kosinus antara vektor kata berbobot dari kueri dan artikel.", "Pakai untuk kueri yang berisi gabungan beberapa kata kunci."],
  semantic: ["Membaca makna", "MiniLM mengubah kueri menjadi vektor, lalu membandingkannya dengan vektor setiap artikel.", "Pakai saat kamu belum tahu istilah teknis yang tepat."],
  hybrid: ["Menggabungkan urutan", "Menjumlahkan 1 / (60 + peringkat) dari daftar BM25 dan Semantic Search.", "Pakai saat kecocokan kata dan makna sama pentingnya."],
};
const q = $("input[type=search]"), limit = $("#limit"), out = $("#results"), view = $("#viewport"), saved = new Map();
let data, page = "", method = "bm25", pending, response, request, cutoff = 5, metric = 0, topic = "", align = () => {};

const send = (type, fields) => parent.postMessage({ isStreamlitMessage: true, type: "streamlit:" + type, ...fields }, "*");

/* ---------- Navigasi ---------- */
function go(id) {
  const first = !page;
  page = id;
  view.dataset.page = id;
  all("[data-go]").forEach((b) => {
    if (b.dataset.go === id && b.closest("nav,.foot-nav")) b.setAttribute("aria-current", "page");
    else b.removeAttribute("aria-current");
  });
  for (const name of ["home", "compare", "eval", "method"]) $("#" + name).hidden = name !== id;
  $("#journey").hidden = id !== "home";
  $("#workspace").hidden = !["home", "compare"].includes(id);
  $("#atlas").hidden = !["home", "method"].includes(id);
  // Panel pencarian yang sama dipakai di hero dan di halaman perbandingan.
  if (id === "home") $(".dock").append($("form"), $(".examples"));
  if (id === "compare") $(".bar").append($("form"), $(".examples"));
  $("#methods").hidden = id === "compare";
  $(".primary").innerHTML = `<span>${id === "compare" ? "Bandingkan" : "Cari artikel"}</span>${icon("arrow")}`;
  out.innerHTML = "";
  if (response && request.page === page) render();
  if (pending) loading();
  if (id === "eval") evaluation();
  view.scrollTo({ top: 0, behavior: "instant" });
  $("header").classList.remove("away");
  if (!first) view.focus({ preventScroll: true });
}
function travel(id, after) {
  const move = () => { go(id); after?.(); };
  if (id === page) {
    if (after) after();
    else view.scrollTo({ top: 0, behavior: motion ? "smooth" : "instant" });
  } else if (motion && document.startViewTransition) document.startViewTransition(move);
  else move();
}
function focusSearch() {
  $("form").scrollIntoView({ block: "center", behavior: "instant" });
  q.focus({ preventScroll: true });
}

/* ---------- Pencarian ---------- */
function setBusy(value) {
  $("form").setAttribute("aria-busy", String(value));
  all("form button,form input,form select,.examples button,[data-example]").forEach((el) => (el.disabled = value));
}
function loading() {
  setBusy(true);
  const dense = request.page === "compare" || ["semantic", "hybrid"].includes(request.method);
  out.innerHTML = `<div class="wait"><p>Menelusuri ${data.papers.length} artikel…${dense ? " Pencarian makna pertama perlu waktu lebih lama karena server memuat model MiniLM." : ""}</p>${"<i></i>".repeat(4)}</div>`;
}
function reveal() {
  const top = out.getBoundingClientRect().top + view.scrollTop + (page === "home" ? 0 : -24);
  view.scrollTo({ top, behavior: motion ? "smooth" : "instant" });
}
function submit() {
  if (pending) return;
  if (!q.value.trim()) {
    q.value = "";
    q.reportValidity();
    return;
  }
  pending = String(Date.now());
  response = null;
  request = { id: pending, page, q: q.value.trim(), k: +limit.value, method: page === "compare" ? "all" : method };
  loading();
  send("setComponentValue", { dataType: "json", value: request });
  reveal();
}
const bookmark = (id) =>
  `<button class="keep" data-save="${esc(id)}" aria-label="Simpan artikel ${esc(id)}" aria-pressed="${saved.has(id)}">${icon("save")}</button>`;
const link = (d) => `<a href="${esc(d.url)}" target="_blank" rel="noopener noreferrer">${esc(d.title)}${icon("out", 16)}</a>`;
function marked(text) {
  const terms = [...new Set(request.q.toLowerCase().match(/[\p{L}\p{N}-]{3,}/gu) || [])].map((t) => t.replace(/[-]/g, "\\-"));
  if (!terms.length) return esc(text);
  return text.split(new RegExp(`(${terms.join("|")})`, "giu")).map((part, i) => (i % 2 ? `<mark>${esc(part)}</mark>` : esc(part))).join("");
}
function entry(d, compact) {
  return `<li class="entry" data-doc="${esc(d.doc_id)}"><b class="rank">${d.rank}</b><div>
    <h4>${link(d)}</h4>${compact ? "" : `<p>${marked(d.snippet)}</p>`}
    <span class="meta"><span>${esc(d.doc_id)}</span><span>Skor ${num(d.score, 5)}</span>${compact ? "" : `<span>Wikipedia, diambil ${esc(d.crawl_date.slice(0, 10))}</span>`}</span></div>${bookmark(d.doc_id)}</li>`;
}
function render() {
  const { lists, failures, error } = response, compare = request.method === "all", groups = Object.entries(lists);
  const shared = groups.length > 1 ? groups[0][1].filter((d) => groups.every(([, hits]) => hits.some((h) => h.doc_id === d.doc_id))) : [];
  const note = compare
    ? groups.length > 1 ? `${shared.length} artikel muncul di semua metode yang berhasil dijalankan${shared.length ? ": " + shared.map((h) => esc(h.title)).join(", ") : ""}.` : ""
    : groups[0] ? `${groups[0][1].length} artikel teratas menurut ${names[request.method]}.` : "";
  out.innerHTML = `<div class="out-head"><div><h2>Hasil untuk “${esc(request.q)}”</h2><p>${note}</p></div>
    <div class="acts">${compare ? "" : `<button class="ghost" id="both">${icon("compare")} Bandingkan empat metode</button>`}<button class="ghost" id="csv">${icon("down")} Unduh CSV</button></div></div>
    ${error ? `<p class="alert" role="alert">${esc(error)}</p>` : ""}
    ${failures.length ? `<p class="alert" role="alert">${failures.map((n) => names[n]).join(" dan ")} belum tersedia. Periksa log server dan koneksi model, atau coba BM25 dan TF-IDF.</p>` : ""}
    <div class="${compare ? "grid" : "single"}">${groups.map(([m, hits]) => `<article>${compare ? `<h3>${icon(m, 24)}${names[m]}</h3>` : ""}${hits.length ? `<ol>${hits.map((h) => entry(h, compare)).join("")}</ol>` : `<p class="none">Tidak ada artikel yang cocok. Coba istilah yang lebih umum${m === "bm25" || m === "tfidf" ? ", atau pakai Semantic Search" : ""}.</p>`}</article>`).join("")}</div>`;
  if ($("#both")) $("#both").onclick = () => {
    const { q: text, k } = request;
    travel("compare", () => { q.value = text; limit.value = k; submit(); });
  };
  if (compare) {
    const light = (e, on) => {
      const id = e.target.closest(".entry")?.dataset.doc;
      $(".grid").classList.toggle("tracing", !!id && on);
      all(".grid .entry").forEach((el) => el.classList.toggle("same", on && el.dataset.doc === id));
    };
    $(".grid").onpointerover = $(".grid").onfocusin = (e) => light(e, true);
    $(".grid").onpointerleave = (e) => light(e, false);
  }
  $("#csv").disabled = !groups.some(([, h]) => h.length);
  $("#csv").onclick = () => download([
    ["kueri", "metode", "peringkat", "id", "judul", "skor", "url"],
    ...groups.flatMap(([m, hits]) => hits.map((h) => [request.q, m, h.rank, h.doc_id, h.title, h.score, h.url])),
  ]);
  rise(all("#results .entry"));
}
function download(rows) {
  const csv = rows.map((row) => row.map((v) => '"' + String(v).replace(/^(?=\s*[=+@-])/, "'").replaceAll('"', '""') + '"').join(",")).join("\r\n");
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob(["\uFEFF" + csv], { type: "text/csv;charset=utf-8" }));
  a.download = "Cyberfield.csv";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 3000);
}
const table = (headers, rows) =>
  `<div class="table" tabindex="0" role="region" aria-label="Tabel hasil"><table><thead><tr>${headers.map((h) => `<th scope="col">${esc(h)}</th>`).join("")}</tr></thead><tbody>${rows.map((r) => `<tr>${r.map((v) => `<td>${esc(v)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;

/* ---------- Evaluasi ---------- */
function evaluation() {
  const before = new Map(all("#eval .fill").map((b) => [b.dataset.series, b.getBoundingClientRect().width / (b.parentElement.clientWidth || 1)]));
  const { summary, detail } = data.metrics[cutoff];
  const keys = Object.keys(summary[0]).slice(1), fields = ["precision_at_k", "recall_at_k", "mrr_at_k", "ap_at_k"];
  const axis = topic ? ["Presisi", "Recall", "RR", "AP"] : ["Presisi", "Recall", "MRR", "MAP"];
  const desc = [
    "Seberapa banyak hasil teratas yang benar-benar relevan.",
    "Seberapa banyak artikel relevan yang berhasil ditemukan.",
    topic ? "Kebalikan peringkat hasil relevan pertama." : "Rata-rata kebalikan peringkat hasil relevan pertama.",
    topic ? "Presisi rata-rata pada posisi relevan untuk kueri ini." : "Rata-rata presisi pada tiap posisi relevan, dihitung untuk seluruh kueri.",
  ];
  const values = topic ? detail.filter((d) => d.query === topic) : summary;
  const key = topic ? fields[metric] : keys[metric];
  $("#eval").innerHTML = `<h2>Seberapa tepat tiap metode</h2>
    <p>Hasil eksperimen pada ${data.queries.length} kueri tetap. Label relevansi disusun berdasarkan topik dan belum diverifikasi secara independen.</p>
    <div class="filters">
      <div class="seg" role="group" aria-label="Batas hasil">${[5, 10].map((k) => `<button data-k="${k}" aria-pressed="${cutoff === k}">Top ${k}</button>`).join("")}</div>
      <div class="seg" role="group" aria-label="Metrik">${axis.map((t, i) => `<button data-metric="${i}" aria-pressed="${i === metric}">${t}</button>`).join("")}</div>
      <label>Kueri <select id="topic"><option value="">Semua kueri</option>${data.queries.map((x) => `<option>${esc(x)}</option>`).join("")}</select></label>
    </div>
    <div class="chart"><h3>${axis[metric]}@${cutoff}</h3><p>${desc[metric]}${cutoff === 10 ? " Data Top 10 hanya tersedia untuk BM25 dan TF-IDF." : ""}</p>
      ${values.map((d) => `<div class="bar-row"><span class="who">${icon(d.method, 24)}${names[d.method]}</span><div class="track" title="${names[d.method]}: ${num(d[key])}"><div class="fill" data-series="${d.method}" style="transform:scaleX(${+d[key]})"></div></div><b>${num(d[key])}</b></div>`).join("")}
      <div class="scale" aria-hidden="true"><span>0</span><span>0,5</span><span>1</span></div></div>
    ${table(["Metode", ...axis.map((x) => x + "@" + cutoff)], values.map((d) => [names[d.method], ...(topic ? fields : keys).map((k) => num(d[k]))]))}
    <details class="fold"><summary>Semua hasil per kueri</summary><div class="filters"><label>Metode <select id="filter"><option value="">Semua</option>${Object.entries(names).filter(([m]) => summary.some((r) => r.method === m)).map(([m, n]) => `<option value="${m}">${n}</option>`).join("")}</select></label><button class="ghost" id="export">${icon("down")} Unduh CSV</button></div><div id="detail"></div></details>`;
  $("#topic").value = topic;
  $("#topic").onchange = (e) => {
    topic = e.target.value;
    evaluation();
    $("#topic").focus({ preventScroll: true });
  };
  $("#filter").onchange = () => {
    const rows = detail.filter((d) => !$("#filter").value || d.method === $("#filter").value);
    $("#detail").innerHTML = table(
      ["Kueri", "Metode", "Presisi", "Recall", "RR", "AP", "Relevan ditemukan"],
      rows.map((d) => [d.query, names[d.method], ...fields.map((k) => num(d[k])), d.hits + " dari " + d.relevant_total]),
    );
    $("#export").onclick = () => download([Object.keys(rows[0]), ...rows.map((d) => Object.values(d))]);
  };
  $("#filter").onchange();
  if (motion) all("#eval .fill").forEach((bar, i) => bar.animate(
    [{ transform: `scaleX(${before.get(bar.dataset.series) ?? 0})` }, { transform: bar.style.transform }],
    { duration: before.size ? 420 : 900, delay: before.size ? 0 : i * 70, easing: "cubic-bezier(.16,1,.3,1)", fill: "backwards" },
  ));
}

/* ---------- Diagram metode, dihitung dari data kueri Q01 ---------- */
function diagram(m) {
  const { rankings } = data.pipeline, wrap = (label, body) => `<svg viewBox="0 0 400 240" role="img" aria-label="${label}">${body}</svg>`;
  const text = (x, y, t, more = "") => `<text x="${x}" y="${y}" ${more}>${esc(t)}</text>`;
  if (m === "bm25") {
    const X = (f) => 44 + f * 32, Y = (s) => 196 - s * 66, curve = Array.from({ length: 51 }, (_, i) => { const f = i / 5; return `${X(f).toFixed(1)} ${Y((f * 2.2) / (f + 1.2)).toFixed(1)}`; });
    return wrap("Kurva kejenuhan BM25: kontribusi kata mendatar walau frekuensinya bertambah",
      `<path class="ax" d="M44 30V196H370"/><path class="dash" d="M44 ${Y(2.2)}H370"/><path class="draw" pathLength="1" d="M${curve.join("L")}"/>${[1, 3, 6, 10].map((f) => `<circle class="pt" cx="${X(f)}" cy="${Y((f * 2.2) / (f + 1.2))}" r="5"/>${text(X(f), 214, f, 'text-anchor="middle"')}`).join("")}${text(370, 232, "frekuensi kata dalam artikel", 'text-anchor="end"')}${text(370, Y(2.2) - 10, "batas kontribusi", 'text-anchor="end"')}`);
  }
  if (m === "tfidf") {
    const top = rankings.tfidf[0], angle = Math.acos(top.score), tilt = 0.12, r = 214, P = (a, l) => [60 + Math.cos(a) * l, 206 - Math.sin(a) * l];
    const [ax, ay] = P(tilt, 300), [bx, by] = P(tilt + angle, 178), [cx, cy] = P(tilt, r * 0.34), [dx, dy] = P(tilt + angle, r * 0.34), [mx, my] = P(tilt + angle / 2, 92);
    return wrap(`Sudut antara vektor kueri dan artikel ${top.id}, kosinus ${num(top.score, 3)}`,
      `<path class="draw" pathLength="1" d="M60 206L${ax} ${ay}"/><path class="line" d="M60 206L${bx} ${by}"/><path class="hotline" d="M${cx} ${cy}A${r * 0.34} ${r * 0.34} 0 0 0 ${dx} ${dy}"/><circle class="pt" cx="${ax}" cy="${ay}" r="6"/><circle class="wt" cx="${bx}" cy="${by}" r="6"/>${text(ax, ay - 14, "kueri", 'text-anchor="end"')}${text(bx + 14, by + 5, top.id + ", " + top.title)}${text(mx, my, "cos θ = " + num(top.score, 3), 'class="big"')}`);
  }
  if (m === "semantic") {
    const spots = [-0.35, 0.75, 2.5, 3.6, 5.0];
    return wrap("Jarak lima artikel terdekat dari kueri, dihitung sebagai satu dikurangi kosinus",
      `${[0.1, 0.2, 0.3].map((d) => `<circle class="ring" cx="200" cy="120" r="${d * 310}"/>`).join("")}${rankings.semantic.map((h, i) => { const d = (1 - h.score) * 310, x = 200 + Math.cos(spots[i]) * d * 1, y = 120 + Math.sin(spots[i]) * d; return `<path class="line thin" d="M200 120L${x.toFixed(1)} ${y.toFixed(1)}"/><circle class="wt" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="6"/>${text(x + (Math.cos(spots[i]) < 0 ? -12 : 12), y + 5, h.id, Math.cos(spots[i]) < 0 ? 'text-anchor="end"' : "")}`; }).join("")}<circle class="pt" cx="200" cy="120" r="9"/>${text(200, 146, "kueri", 'text-anchor="middle"')}${text(388, 232, "makin dekat, makin mirip", 'text-anchor="end"')}`);
  }
  const col = { bm25: 70, hybrid: 200, semantic: 330 }, Y = (r) => 38 + r * 34;
  const joins = ["bm25", "semantic"].flatMap((s) => rankings[s].flatMap((h) => {
    const to = rankings.hybrid.find((x) => x.id === h.id);
    if (!to) return [];
    const a = col[s] + (s === "bm25" ? 24 : -24), b = 200 + (s === "bm25" ? -26 : 26), c = (a + b) / 2;
    return `<path class="draw" pathLength="1" d="M${a} ${Y(h.rank)}C${c} ${Y(h.rank)} ${c} ${Y(to.rank)} ${b} ${Y(to.rank)}"/>`;
  }));
  return wrap("Dua daftar peringkat, BM25 dan Semantic, digabung menjadi satu daftar Hybrid RRF",
    joins.join("") + Object.entries(col).map(([s, x]) => text(x, 30, shorts[s], 'text-anchor="middle" class="big"') + rankings[s].map((h) => `<rect class="${s === "hybrid" ? "hotbox" : "box"}" x="${x - 24}" y="${Y(h.rank) - 12}" width="48" height="24" rx="6"/>${text(x, Y(h.rank) + 4.5, h.id, `text-anchor="middle" class="${s === "hybrid" ? "on-hot" : ""}"`)}`).join("")).join(""));
}
const methodRows = () => Object.entries(names).map(([m, name]) => `<article class="mrow" data-in>
    <div class="mname">${icon(m, 36)}<h3>${name}</h3><span>${about[m][0]}</span></div>
    <div class="mtext"><p>${about[m][1]}</p><p><b>${about[m][2]}</b></p><button class="ghost" data-try="${m}">Pakai ${shorts[m]} ${icon("arrow")}</button></div>
    <figure>${diagram(m)}</figure></article>`).join("");

function scores() {
  const { summary } = data.metrics[5], keys = Object.keys(summary[0]).slice(1);
  const lead = (key) => {
    const top = Math.max(...summary.map((r) => +r[key]));
    return { top, who: Object.keys(names).filter((m) => summary.some((r) => r.method === m && Math.abs(r[key] - top) < 1e-9)) };
  };
  const text = [
    ["Presisi@5", "hasil teratas yang relevan"], ["Recall@5", "artikel relevan yang ditemukan"],
    ["MRR@5", "posisi hasil relevan pertama"], ["MAP@5", "mutu urutan secara keseluruhan"],
  ];
  $("#scores").innerHTML = `<div class="shot"><img src="macro.webp?v=7" width="1600" height="1000" loading="lazy" alt="Kartu relevan berwarna oranye menonjol di antara kartu arsip putih" /></div>
    <div class="score-side"><h2 id="scores-title" data-a="words">Siapa yang paling tepat?</h2>
    <p data-a>Nilai tertinggi tiap metrik dari ${data.queries.length} kueri uji. Label relevansi berbasis topik dan belum diverifikasi secara independen.</p>
    <dl>${keys.map((k, i) => { const { top, who } = lead(k); return `<div data-in><dt><b>${text[i][0]}</b>${text[i][1]}</dt><dd><strong>${num(top, 3)}</strong><span>${who.length > 2 ? who.map((m) => shorts[m]).join(", ") : who.map((m) => names[m]).join(" dan ")}</span></dd></div>`; }).join("")}</dl>
    <button class="ghost" data-go="eval">Buka evaluasi lengkap ${icon("arrow")}</button></div>`;
}

/* ---------- Pemasangan ---------- */
function init() {
  const { meta: m, papers, queries, neighbors, pipeline } = data;
  document.documentElement.classList.add("live");
  all("[data-icon]").forEach((el) => (el.outerHTML = icon(el.dataset.icon, el.dataset.icon === "logo" ? 24 : 20)));
  $(".intro p").textContent = `${papers.length} artikel Wikipedia Bahasa Indonesia, diurutkan oleh empat metode pencarian. Ketik topik, pilih metode, lalu bandingkan hasilnya.`;
  $(".legend").innerHTML = `<i></i>${pipeline.relevant.length} kartu oranye: artikel relevan untuk “${esc(pipeline.query)}”`;
  $("[data-fill]").textContent = `Cyberfield menguji empat cara mencari di satu arsip yang sama. Ikuti perjalanan ${papers.length} artikel, dari teks mentah sampai hasilnya dinilai.`;
  $("#methods").innerHTML = Object.entries(names).map(([k, n]) => `<button type="button" data-method="${k}" aria-pressed="${k === method}">${icon(k)}<span class="long">${n}</span><span class="brief">${shorts[k]}</span></button>`).join("");
  $(".examples").innerHTML = `<span>Coba cari</span>${[0, 6, 3, 10].map((i) => `<button data-example="${i}">${esc(queries[i])}</button>`).join("")}<button id="browse">${icon("list", 18)} Semua kueri</button><button id="reset">${icon("reset", 18)} Atur ulang</button>`;
  $("#topic-list").innerHTML = queries.map((t, i) => `<button data-example="${i}"><span>${esc(t)}</span>${icon("arrow")}</button>`).join("");
  story(data);
  $("#lessons").innerHTML = methodRows();
  scores();
  $("#method").innerHTML = `<h2>Dari teks ke peringkat</h2>
    <p>Lima tahap yang dilalui ${papers.length} artikel sebelum muncul sebagai hasil pencarian.</p>
    <ol class="pipeline">${[
      ["corpus", "Korpus", `${papers.length} artikel keamanan siber dikumpulkan dari Wikipedia Bahasa Indonesia pada Tugas 1.`],
      ["index", "Indeks", `Teks dibersihkan menjadi ${num(pipeline.tokens, 0)} token, lalu ${num(pipeline.vocabulary, 0)} istilah unik disimpan di indeks terbalik.`],
      ["vector", "Vektor", `MiniLM mengubah ${num(m.n_chunks, 0)} potongan teks menjadi satu vektor ${m.dim} dimensi per artikel.`],
      ["rank", "Peringkat", "BM25, TF-IDF, Semantic Search, dan Hybrid RRF menilai artikel untuk setiap kueri."],
      ["check", "Evaluasi", `Hasil ${queries.length} kueri dicocokkan dengan daftar artikel relevan, lalu dihitung presisi, recall, MRR, dan MAP.`],
    ].map(([ic, name, text]) => `<li>${icon(ic, 32)}<h3>${name}</h3><p>${text}</p></li>`).join("")}</ol>
    <div class="spec"><h3>Parameter penelitian</h3><dl>${[
      ["Model semantik", esc(m.model_id)], ["Dimensi vektor", m.dim],
      ["Potongan teks", `${num(m.n_chunks, 0)} potongan, hingga ${m.chunk_words} kata dengan tumpang tindih ${m.chunk_overlap} kata`],
      ["Vektor artikel", "Vektor potongan dinormalisasi, dirata-ratakan per artikel, lalu dinormalisasi kembali"],
      ["BM25", "k1 = 1,2 dan b = 0,75"], ["TF-IDF", "Frekuensi relatif × ln(N / df), dibandingkan dengan kosinus"],
      ["Hybrid RRF", "Jumlah 1 / (60 + peringkat) dari BM25 dan Semantic Search"],
      ["Batasan", "Korpus kecil, dan label relevansi belum diperiksa oleh beberapa penilai"],
    ].map(([a, b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join("")}</dl></div>`;

  const sel = $("#paper");
  sel.innerHTML = papers.map((d, i) => `<option value="${i}">${esc(d.id)}, ${esc(d.title)}</option>`).join("");
  const draw = atlas(papers, neighbors, sel, $("#map"));
  sel.onchange = () => {
    $("#read").href = papers[sel.value].url;
    $("#near").innerHTML = neighbors[sel.value].map((i) => `<button data-near="${i}"><span>${esc(papers[i].title)}</span>${icon("arrow")}</button>`).join("");
    draw();
  };
  sel.onchange();

  align = installThumb($("#methods"));
  $("#reset").onclick = () => {
    q.value = "";
    response = null;
    out.innerHTML = "";
    limit.value = "5";
    choose("bm25");
    q.focus();
  };
  $("#browse").onclick = () => $("#topics").showModal();
  $("#saved").onclick = () => $("#shelf").showModal();
  all("[data-close]").forEach((b) => (b.onclick = () => b.closest("dialog").close()));
  all("dialog").forEach((d) => (d.onclick = (e) => e.target === d && d.close()));
  $("#up").onclick = () => view.scrollTo({ top: 0, behavior: motion ? "smooth" : "instant" });
  $("form").onsubmit = (e) => { e.preventDefault(); submit(); };
  function choose(name) {
    method = name;
    all("[data-method]").forEach((el) => el.setAttribute("aria-pressed", el.dataset.method === method));
    align();
  }
  function sync() {
    $("#saved b").textContent = saved.size;
    $("#saved").classList.toggle("has", saved.size > 0);
    $("#bookmarks").innerHTML = [...saved.values()].map((d) => `<div class="kept">${link(d)}${bookmark(d.id)}</div>`).join("") || "<p>Belum ada artikel. Tekan ikon penanda di hasil pencarian untuk menyimpannya.</p>";
    all("[data-save]").forEach((b) => {
      const on = saved.has(b.dataset.save);
      b.setAttribute("aria-pressed", on);
      b.title = on ? "Hapus dari tersimpan" : "Simpan artikel";
    });
  }
  sync();
  document.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    const d = b.dataset;
    if (d.go) travel(d.go);
    if (d.save) {
      saved.has(d.save) ? saved.delete(d.save) : saved.set(d.save, papers.find((p) => p.id === d.save));
      sync();
    }
    if (d.example && !pending) {
      if ($("#topics").open) $("#topics").close();
      q.value = queries[d.example];
      submit();
    }
    if (d.near) { sel.value = d.near; sel.onchange(); }
    if (d.try && !pending) {
      response = null;
      out.innerHTML = "";
      choose(d.try);
      travel("home", focusSearch);
    }
    if (d.method) {
      choose(d.method);
      if (response && request?.q === q.value.trim() && !pending) submit();
    }
    if (d.k || d.metric) {
      if (d.k) cutoff = +d.k;
      else metric = +d.metric;
      evaluation();
      $(d.k ? `[data-k="${cutoff}"]` : `[data-metric="${metric}"]`).focus({ preventScroll: true });
    }
  });
  q.addEventListener("input", () => {
    if (response && request?.q !== q.value.trim()) { response = null; out.innerHTML = ""; }
  });
  limit.onchange = () => { if (response && request?.q === q.value.trim() && !pending) submit(); };
  go("home");
  installMotion(view);
}
addEventListener("message", (e) => {
  if (e.source !== parent || e.data?.type !== "streamlit:render") return;
  const a = e.data.args;
  if (!data) { data = a.data; init(); }
  if (pending && a.answer?.id === pending) {
    pending = null;
    response = a.answer;
    setBusy(false);
    if (page === request.page) { render(); reveal(); } else out.innerHTML = "";
  }
});
send("componentReady", { apiVersion: 1 });
send("setFrameHeight", { height: 860 });
