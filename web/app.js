"use strict";
const $ = (s) => document.querySelector(s),
  all = (s) => [...document.querySelectorAll(s)];
const esc = (s) =>
  String(s).replace(/[&<>"']/g, (c) => "&#" + c.charCodeAt(0) + ";");
const names = {
  bm25: "BM25",
  tfidf: "TF-IDF + Cosine",
  semantic: "Semantic Search",
  hybrid: "Hybrid RRF",
};
const icons = {
  search: "M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6",
  save: "M5 3H19V21L12 16L5 21Z",
  arrow: "M4 20L20 4M5 4H20V19",
  down: "M12 3V16M6 10L12 16L18 10M3 17V21H21V17",
};
const icon = (name) =>
  `<svg width="${name === "search" ? 26 : 19}" height="${name === "search" ? 26 : 19}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${icons[name]}"/></svg>`;
const motion =
  !matchMedia("(prefers-reduced-motion:reduce)").matches && window.gsap;
const q = $("input"),
  limit = $(".settings select"),
  out = $("#results"),
  saved = new Map();
let data,
  page = "home",
  method = "bm25",
  pending,
  response,
  request,
  cutoff = 5,
  metric = 0,
  topic = "";
const send = (type, fields) =>
  parent.postMessage(
    { isStreamlitMessage: true, type: "streamlit:" + type, ...fields },
    "*",
  );
function enter(selector) {
  const nodes = all(selector);
  if (motion && nodes.length)
    gsap.fromTo(
      nodes,
      { opacity: 0, y: 15 },
      {
        opacity: 1,
        y: 0,
        duration: 0.52,
        stagger: {amount: .16},
        overwrite: true,
        ease: "power3.out",
        clearProps: "opacity,transform",
      },
    );
}
const view = $("#viewport");
function go(id) {
  $("#journey").hidden = id !== "home";
  page = id;
  view.dataset.page = id;
  all("nav button").forEach((b) => {
    if (b.dataset.go === id) b.setAttribute("aria-current", "page");
    else b.removeAttribute("aria-current");
  });
  for (const name of ["home", "compare", "eval", "method"])
    $("#" + name).hidden = name !== id;
  $("#workspace").hidden = !["home", "compare"].includes(id);
  $("#methods").hidden = id === "compare";
  $(".method-label").hidden = id === "compare";
  $("#atlas").hidden = !["home", "method"].includes(id);
  $(".primary").innerHTML =
    (id === "compare" ? "Bandingkan" : "Cari artikel") + icon("arrow");
  all("nav button").forEach((b) =>
    b.classList.toggle("active", b.dataset.go === id),
  );
  out.innerHTML = "";
  if (response && request.page === page) render();
  if (pending) loading();
  if (id === "eval") evaluation();
  view.scrollTo({ top: 0, behavior: "instant" });
  if (id === "home" && motion) {
    gsap.fromTo(
      ".intro > small,h1 span,h1 em,.intro p",
      { y: 18, opacity: 0, clipPath: "inset(0 0 100% 0)" },
      {
        y: 0,
        opacity: 1,
        clipPath: "inset(-12% -4% -12% -4%)",
        stagger: 0.06,
        duration: 0.62,
        ease: "power3.out",
        overwrite: "auto",
        clearProps: "clipPath,opacity,transform",
      },
    );
    enter("form,.examples");
    gsap.fromTo(
      "figure",
      { scale: 1.045, opacity: 0.2 },
      {
        scale: 1,
        opacity: 1,
        duration: 0.92,
        ease: "power3.out",
        overwrite: true,
      },
    );
  } else enter("#" + id + " > *, #workspace:not([hidden]) form");
  view.focus({ preventScroll: true });
  document.dispatchEvent(new Event("cf-route"));
}
function setBusy(value) {
  $("form").setAttribute("aria-busy", String(value));
  all("form button,form input,form select,.examples button").forEach(
    (el) => (el.disabled = value),
  );
}
function loading() {
  setBusy(true);
  out.innerHTML =
    '<p class="wait">Menelusuri artikel… ' +
    (request.page === "compare" ||
    ["semantic", "hybrid"].includes(request.method)
      ? "Pada pencarian pertama, server perlu memuat model MiniLM."
      : "") +
    "</p>";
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
  request = {
    id: pending,
    page,
    q: q.value.trim(),
    k: +limit.value,
    method: page === "compare" ? "all" : method,
  };
  loading();
  send("setComponentValue", { dataType: "json", value: request });
  out.scrollIntoView({ block: "nearest" });
}
function bookmark(id) {
  return `<button data-save="${esc(id)}" aria-label="Simpan artikel ${esc(id)}" aria-pressed="${saved.has(id)}" class="${saved.has(id) ? "saved" : ""}">${icon("save")}</button>`;
}
function link(d) {
  return `<a href="${esc(d.url)}" target="_blank" rel="noopener noreferrer">${esc(d.title)} ↗</a>`;
}
function entry(d, compact) {
  return `<div class="entry"><small>#${d.rank} · ${esc(d.doc_id)} · ${d.score.toFixed(5)}</small><div class="row">${link(d)}${bookmark(d.doc_id)}</div>${compact ? "" : "<p>" + esc(d.snippet) + '</p><span class="hint">Wikipedia · Diambil ' + esc(d.crawl_date.slice(0, 10)) + "</span>"}</div>`;
}
function render() {
  const { lists, failures, error } = response,
    compare = request.method === "all";
  const groups = Object.entries(lists);
  const shared =
    groups.length > 1
      ? groups[0][1].filter((d) =>
          groups.every(([, hits]) => hits.some((h) => h.doc_id === d.doc_id)),
        )
      : [];
  out.innerHTML = `<small>${compare ? "PERBANDINGAN" : names[request.method]} / TOP ${request.k}</small>
 <div class="row"><h3>Hasil untuk “${esc(request.q)}”</h3><div>${compare ? "" : '<button class="pill" id="both">Bandingkan ↗</button> '}<button class="pill" id="csv">${icon("down")} CSV</button></div></div>
 ${error ? "<p>" + esc(error) + "</p>" : ""}
 ${failures.length ? '<p role="alert">' + failures.map((n) => names[n]).join(", ") + " belum tersedia. Periksa log server dan koneksi model. Coba BM25 atau TF-IDF.</p>" : ""}
 ${groups.length > 1 ? "<p>" + shared.length + " artikel muncul di semua metode yang berhasil dijalankan. " + shared.map((h) => esc(h.doc_id)).join(", ") + "</p>" : ""}
 <div class="${compare ? "grid" : ""}">${groups.map(([m, hits]) => `<article>${compare ? "<h3>" + names[m] + "</h3>" : ""}${hits.map((h) => entry(h, compare)).join("") || "<p>Tidak ada hasil. Coba istilah yang lebih umum.</p>"}</article>`).join("")}</div>`;
  if ($("#both"))
    $("#both").onclick = () => {
      q.value = request.q;
      limit.value = request.k;
      go("compare");
      submit();
    };
  $("#csv").disabled = !groups.some(([, h]) => h.length);
  $("#csv").onclick = () =>
    download([
      ["kueri", "metode", "peringkat", "id", "judul", "skor", "url"],
      ...groups.flatMap(([m, hits]) =>
        hits.map((h) => [
          request.q,
          m,
          h.rank,
          h.doc_id,
          h.title,
          h.score,
          h.url,
        ]),
      ),
    ]);
  enter("#results article");
}
function download(rows) {
  const csv = rows
    .map((row) =>
      row
        .map(
          (v) =>
            '"' +
            String(v)
              .replace(/^(?=\s*[=+@-])/, "'")
              .replaceAll('"', '""') +
            '"',
        )
        .join(","),
    )
    .join("\r\n");
  const a = document.createElement("a");
  a.href = URL.createObjectURL(
    new Blob(["\uFEFF" + csv], { type: "text/csv;charset=utf-8" }),
  );
  a.download = "Cyberfield.csv";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 3000);
}
function table(headers, rows) {
  return (
    '<div class="table"><table><thead><tr>' +
    headers.map((h) => "<th>" + esc(h) + "</th>").join("") +
    "</tr></thead><tbody>" +
    rows
      .map(
        (r) =>
          "<tr>" + r.map((v) => "<td>" + esc(v) + "</td>").join("") + "</tr>",
      )
      .join("") +
    "</tbody></table></div>"
  );
}
function evaluation() {
  // Sample the current visual position, including interrupted transitions.
  const previous = new Map(all("#eval .track div").map(bar => [
    bar.dataset.series, bar.getBoundingClientRect().width / (bar.parentElement.clientWidth || 1)
  ]));
  const { summary, detail } = data.metrics[cutoff];
  const keys = Object.keys(summary[0]).slice(1),
    fields = ["precision_at_k", "recall_at_k", "mrr_at_k", "ap_at_k"];
  const headings = ["Presisi", "Recall", "MRR", "MAP"],
    desc = [
      "Proporsi hasil teratas yang relevan.",
      "Proporsi artikel relevan yang berhasil ditemukan.",
      "Rata-rata kebalikan peringkat hasil relevan pertama.",
      "Rata-rata presisi pada posisi relevan dengan memperhitungkan seluruh artikel relevan.",
    ];
  const values = topic ? detail.filter((d) => d.query === topic) : summary;
  const chartKey = topic ? fields[metric] : keys[metric];
  const axis = topic ? ["Presisi", "Recall", "RR", "AP"] : headings;
  $("#eval").innerHTML =
    `<small>03 / EVALUASI</small><h2>Kinerja <em>pencarian.</em></h2>
 <p>Hasil eksperimen pada ${data.queries.length} kueri tetap. Label relevansi disusun berdasarkan topik dan belum diverifikasi secara independen.</p>
 <div class="panel"><div class="row"><h3>${topic ? "Per kueri" : "Rata-rata seluruh kueri"}</h3><div>${[5, 10].map((k) => `<button data-k="${k}" class="pill ${cutoff === k ? "active" : ""}">Top ${k}</button>`).join(" ")}</div></div>
 ${cutoff === 10 ? "<p>Data evaluasi Top-10 hanya tersedia untuk BM25 dan TF-IDF.</p>" : ""}<label>Kueri <select id="topic"><option value="">Semua kueri</option>${data.queries.map((x) => "<option>" + esc(x) + "</option>").join("")}</select></label>
 <div class="row">${axis.map((t, i) => `<button class="pill ${i === metric ? "active" : ""}" data-metric="${i}">${t}@${cutoff}</button>`).join("")}</div>
 <p>${topic && metric === 2 ? "Kebalikan peringkat hasil relevan pertama." : topic && metric === 3 ? "Presisi rata-rata untuk kueri terpilih." : desc[metric]}</p>
 ${values.map((d) => `<div class="row"><strong>${names[d.method]}</strong><span class="mono">${(+d[chartKey]).toFixed(4)}</span></div><div class="track"><div data-series="${d.method}" style="width:100%;transform:scaleX(${+d[chartKey]})"></div></div>`).join("")}
 </div>${table(
   ["Metode", ...axis.map((x) => x + "@" + cutoff)],
   values.map((d) => [
     names[d.method],
     ...(topic ? fields : keys).map((k) => (+d[k]).toFixed(4)),
   ]),
 )}
 <details><summary>Semua hasil per kueri</summary><label>Metode <select id="filter"><option value="">Semua</option>${Object.entries(
   names,
 )
   .filter(([method]) => summary.some((row) => row.method === method))
   .map(([m, n]) => '<option value="' + m + '">' + n + "</option>")
   .join(
     "",
   )}</select></label> <button class="pill" id="export">Unduh CSV</button><div id="detail"></div></details>`;
  $("#topic").value = topic;
  $("#topic").onchange = (e) => {
    topic = e.target.value;
    evaluation();
    $("#topic").focus({ preventScroll: true });
  };
  $("#filter").onchange = () => {
    const rows = detail.filter(
      (d) => !$("#filter").value || d.method === $("#filter").value,
    );
    $("#detail").innerHTML = table(
      ["Kueri", "Metode", "Presisi", "Recall", "RR", "AP", "Relevan ditemukan"],
      rows.map((d) => [
        d.query,
        names[d.method],
        ...fields.map((k) => (+d[k]).toFixed(4)),
        d.hits + "/" + d.relevant_total,
      ]),
    );
    $("#export").onclick = () =>
      download([Object.keys(rows[0]), ...rows.map((d) => Object.values(d))]);
  };
  $("#filter").onchange();
  if (motion) {
    all("#eval .track div").forEach((bar, i) => {
      const key = bar.dataset.series;
      gsap.fromTo(bar, {scaleX: previous.get(key) ?? 0}, {
        scaleX: +values[i][chartKey], duration: previous.has(key) ? .4 : .62,
        delay: i * .035, ease: "power3.out", overwrite: true
      });
    });
  }
}
function init() {
  const { meta: m, papers, queries, neighbors } = data;
  all("[data-icon]").forEach((el) => (el.outerHTML = icon(el.dataset.icon)));
  $(".intro p").innerHTML =
    "Cari di antara " +
    papers.length +
    " artikel Wikipedia bahasa Indonesia dan bandingkan hasil dari empat metode pencarian.";
  $("#methods").innerHTML = Object.entries(names)
    .map(
      ([k, n]) =>
        `<button type="button" data-method="${k}" aria-pressed="${k === method}">${n}</button>`,
    )
    .join("");
  $(".examples").innerHTML =
    "<span>Coba cari</span>" +
    [0, 6, 3, 10]
      .map((i) => `<button data-example="${i}">${esc(queries[i])}</button>`)
      .join("");
  $("#method").innerHTML =
    `<small>04 / METODOLOGI</small><h2>Dari teks <em>ke peringkat.</em></h2>
 <p>${papers.length} artikel keamanan siber dari Wikipedia Bahasa Indonesia diproses menjadi indeks kata dan vektor makna. Pilih metode untuk memahami cara kerjanya.</p>
 <div class="panel">${["Mengurutkan artikel berdasarkan kecocokan istilah, frekuensi kata, dan panjang dokumen.", "Mengukur kemiripan kosinus antara vektor kata berbobot dari kueri dan artikel.", "MiniLM mengubah kueri menjadi vektor. Mesin membandingkannya dengan vektor artikel menggunakan kemiripan kosinus.", "Menggabungkan peringkat BM25 dan Semantic Search dengan menjumlahkan 1 / (60 + peringkat) dari tiap daftar."].map((d, i) => `<details><summary>${Object.values(names)[i]}</summary><p>${d}</p><button class="link" data-try="${Object.keys(names)[i]}">Coba metode ini ↗</button></details>`).join("")}</div>
 <h3>Indeks semantik</h3><p>${esc(m.model_id)} · ${m.dim} dimensi. Setiap potongan memuat hingga ${m.chunk_words} kata dengan tumpang tindih ${m.chunk_overlap} kata. Vektor dari ${m.n_chunks} potongan dinormalisasi, dirata-ratakan per artikel, lalu dinormalisasi kembali.</p>`;
  const sel = $("#paper");
  sel.innerHTML = papers
    .map(
      (d, i) => `<option value="${i}">${esc(d.id)} · ${esc(d.title)}</option>`,
    )
    .join("");
  const draw = atlas(papers, neighbors, sel, $("canvas"));
  sel.onchange = () => {
    $("#read").href = papers[sel.value].url;
    $("#near").innerHTML =
      "<small>ARTIKEL TERKAIT</small>" +
      neighbors[sel.value]
        .map(
          (i) => `<button data-near="${i}">${esc(papers[i].title)} ↗</button>`,
        )
        .join("");
    draw();
  };
  sel.onchange();
  $(".examples").insertAdjacentHTML(
    "beforeend",
    '<button id="reset">Atur ulang</button>',
  );
  function focusSearch() {
    q.focus({ preventScroll: true });
    $("form").scrollIntoView({ block: "center" });
  }
  $("#fill-example").onclick = () => {
    if (pending) return;
    q.value = queries[0];
    response = null;
    out.innerHTML = "";
    focusSearch();
    q.select();
  };
  $("#reset").onclick = () => {
    q.value = "";
    response = null;
    out.innerHTML = "";
    limit.value = "5";
    $('[data-method="bm25"]').click();
    q.focus();
  };
  $("form").onsubmit = (e) => {
    e.preventDefault();
    submit();
  };
  $("#saved").onclick = () => $("dialog").showModal();
  $("#close").onclick = () => $("dialog").close();
  $("#up").onclick = () => view.scrollTo(0, 0);
  function sync() {
    $("#saved span").textContent = saved.size;
    $("#bookmarks").innerHTML =
      [...saved.values()]
        .map(
          (d) =>
            `<div class="entry"><div class="row">${link(d)}${bookmark(d.id)}</div></div>`,
        )
        .join("") ||
      "<p>Gunakan ikon penanda di hasil pencarian untuk menyimpan artikel.</p>";
    all("[data-save]").forEach((b) => {
      const on = saved.has(b.dataset.save);
      b.classList.toggle("saved", on);
      b.setAttribute("aria-pressed", on);
      b.title = on ? "Hapus dari tersimpan" : "Simpan artikel";
    });
  }
  sync();
  document.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    const d = b.dataset;
    if (d.go) {
      go(d.go);
      if (d.go === "compare" && b.closest(".flow")) focusSearch();
    }
    if (d.save) {
      saved.has(d.save)
        ? saved.delete(d.save)
        : saved.set(
            d.save,
            papers.find((p) => p.id === d.save),
          );
      sync();
    }
    if (d.example && !pending) {
      if ($("#topics").open) $("#topics").close();
      q.value = queries[d.example];
      submit();
    }
    if (d.near) {
      sel.value = d.near;
      sel.onchange();
    }
    if (d.try) {
      if (pending) return;
      response = null;
      if (page !== "home") go("home");
      out.innerHTML = "";
      focusSearch();
    }
    if (d.method || d.try) {
      method = d.method || d.try;
      all("[data-method]").forEach((el) =>
        el.setAttribute("aria-pressed", el.dataset.method === method),
      );
      document.dispatchEvent(new Event("cf-choice"));
      if (d.method && response && request?.q === q.value.trim() && !pending)
        submit();
    }
    if (d.k || d.metric) {
      if (d.k) cutoff = +d.k;
      else metric = +d.metric;
      evaluation();
      $(
        d.k ? '[data-k="' + cutoff + '"]' : '[data-metric="' + metric + '"]',
      ).focus({ preventScroll: true });
    }
  });
  q.addEventListener("input", () => {
    if (response && request?.q !== q.value.trim()) {
      response = null;
      out.innerHTML = "";
    }
  });
  limit.onchange = () => {
    if (response && request?.q === q.value.trim() && !pending) submit();
  };
  $("#lessons").innerHTML = Object.entries(names)
    .map(
      ([key, name], i) =>
        `<details ${i === 0 ? "open" : ""}><summary><small>0${i + 1}</small>${name}</summary><p>${["Gunakan istilah khusus seperti “injeksi SQL” untuk menemukan artikel yang menyebutnya secara langsung.", "Cocok untuk menelusuri artikel yang menggunakan kombinasi kata serupa dengan kueri.", "Gunakan kalimat sehari-hari ketika kamu belum tahu istilah teknis yang tepat.", "Gabungkan kecocokan kata dan makna dalam satu daftar peringkat."][i]}</p><button class="link" data-try="${key}">Gunakan ${name} ${icon("arrow")}</button></details>`,
    )
    .join("");
  all("#lessons details").forEach(
    (el) =>
      (el.ontoggle = () => {
        if (!el.open) return;
        all("#lessons details").forEach((other) => {
          if (other !== el) other.open = false;
        });
        if (motion)
          gsap.from(el.querySelectorAll("p,button"), {
            opacity: 0,
            y: 6,
            duration: 0.32,
            stagger: 0.05,
          });
      }),
  );
  all("[data-jump]").forEach(
    (b) =>
      (b.onclick = () =>
        $("#" + b.dataset.jump).scrollIntoView({ block: "start" })),
  );
  go("home");
  installMotion();
  espresso();
}
function installMotion() {
  let frame = 0;
  function paint() {
    frame = 0;
    const y = view.scrollTop,
      h = view.clientHeight;
    $("#progress").style.transform =
      "scaleX(" + y / Math.max(1, view.scrollHeight - h) + ")";
    $("header").classList.toggle("scrolled", y > 40);
    if (!motion || page !== "home") return;
    const f = Math.min(1, y / h);
    $("figure img").style.translate = "0 " + f * 8 + "px";
  }
  const update = () => {
    if (!frame) frame = requestAnimationFrame(paint);
  };
  view.addEventListener("scroll", update, { passive: true });
  new ResizeObserver(update).observe($("main"));
  if (!motion) return;
  if (!matchMedia("(pointer:fine)").matches) return;
  const ring = $("#cursor"),
    img = $("figure img");
  const follow = (node, key, duration) =>
    gsap.quickTo(node, key, { duration, ease: "power3.out" });
  const x = follow(ring, "x", 0.23),
    y = follow(ring, "y", 0.23),
    tilt = follow(img, "rotation", 0.7),
    shift = follow(img, "x", 0.7);
  document.onpointermove = (e) => {
    const active = e.target.closest("button,a,summary");
    ring.style.opacity = e.target.closest("input,select,canvas,dialog") ? 0 : 1;
    ring.classList.toggle("over", !!active);
    x(e.clientX);
    y(e.clientY);
    if (page === "home" && view.scrollTop < innerHeight) {
      tilt((e.clientY / innerHeight - 0.5) * 0.65);
      shift((e.clientX / innerWidth - 0.5) * 12);
    }
  };
  document.onpointerleave = () => (ring.style.opacity = 0);
}
addEventListener("message", (e) => {
  if (e.source !== parent || e.data?.type !== "streamlit:render") return;
  const a = e.data.args;
  if (!data) {
    data = a.data;
    init();
  }
  if (pending && a.answer?.id === pending) {
    pending = null;
    response = a.answer;
    setBusy(false);
    if (page === request.page) {
      render();
      out.scrollIntoView({ block: "start" });
    } else out.innerHTML = "";
  }
});
send("componentReady", { apiVersion: 1 });
send("setFrameHeight", { height: 860 });
