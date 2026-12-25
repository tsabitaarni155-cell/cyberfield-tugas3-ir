"use strict";
/* Gerak halaman. Gulir tetap milik browser: roda mouse dan sentuhan tidak pernah dicegat. */
const motion = !matchMedia("(prefers-reduced-motion:reduce)").matches;
if (motion) document.documentElement.classList.add("motion");

// Hero: 30 frame render, empat kartu relevan terangkat satu per satu.
function film() {
  const scene = document.querySelector(".scene"), cv = document.querySelector("#film");
  const done = () => scene.classList.add("ready");
  if (!motion || innerWidth <= 900 || navigator.connection?.saveData) return done();
  const count = 30, ctx = cv.getContext("2d");
  let late = false;
  const limit = setTimeout(() => { late = true; done(); }, 1800);
  Promise.all(Array.from({ length: count }, (_, i) => {
    const img = new Image();
    img.src = `film/${String(i).padStart(2, "0")}.webp?v=7`;
    return img.decode().then(() => img);
  })).then((frames) => {
    clearTimeout(limit);
    if (late) return;
    let start = 0;
    ctx.drawImage(frames[0], 0, 0);
    scene.classList.add("playing");
    const step = (t) => {
      start ||= t + 260;
      const i = Math.max(0, Math.min(count - 1, Math.floor((t - start) / 46)));
      ctx.drawImage(frames[i], 0, 0);
      if (i < count - 1) requestAnimationFrame(step);
      else { done(); setTimeout(() => cv.remove(), 700); }
    };
    requestAnimationFrame(step);
  }).catch(done);
}
film();

function installMotion(view) {
  const $ = (s) => document.querySelector(s), all = (s) => [...document.querySelectorAll(s)];
  const clamp = (v) => Math.max(0, Math.min(1, v));
  const header = $("header"), hero = $(".hero"), scene = $(".scene"), intro = $(".intro");
  const photo = $("#scores img"), mark = $(".wordmark span");
  // Judul naik per kata dari balik garisnya.
  if (motion)
    all('[data-a="words"]').forEach((el) => {
      el.innerHTML = el.textContent.trim().split(/\s+/).map((w, i) => `<span class="wd"><span style="--i:${i}">${w}</span></span>`).join(" ");
    });
  const fill = $("[data-fill]");
  fill.innerHTML = fill.textContent.trim().split(/\s+/).map((w) => `<span>${w}</span>`).join(" ");
  const words = [...fill.children];
  const io = new IntersectionObserver((list) => list.forEach((e) => {
    if (!e.isIntersecting && e.boundingClientRect.top > 0) return;
    e.target.classList.add("in");
    io.unobserve(e.target);
  }), { root: view, rootMargin: "0px 0px -9% 0px" });
  all("[data-a],[data-in]").forEach((el) => io.observe(el));

  const size = () => {
    mark.style.fontSize = "100px";
    mark.style.fontSize = (100 * mark.parentElement.clientWidth * 0.992) / mark.offsetWidth + "px";
  };
  document.fonts.ready.then(() => new ResizeObserver(size).observe(mark.parentElement));

  let y = view.scrollTop, last = y, frame = 0;
  function paint() {
    frame = 0;
    const goal = view.scrollTop, h = view.clientHeight;
    y += (goal - y) * 0.18;
    if (!motion || Math.abs(goal - y) < 0.4) y = goal;
    if (motion && hero.offsetHeight && y < hero.offsetHeight) {
      const p = clamp(y / hero.offsetHeight);
      scene.style.transform = `translateY(${p * 90}px) scale(${1 + p * 0.09})`;
      intro.style.transform = `translateY(${p * -46}px)`;
    }
    if (words[0].offsetParent) {
      const r = fill.getBoundingClientRect();
      const p = motion ? clamp((h * 0.9 - r.top) / (h * 0.5 + r.height)) : 1;
      words.forEach((w, i) => (w.style.opacity = 0.2 + 0.8 * clamp(p * (words.length + 5) - i)));
    }
    if (motion && photo.offsetParent) {
      const r = photo.parentElement.getBoundingClientRect();
      photo.style.transform = `translateY(${(clamp((h - r.top) / (h + r.height)) - 0.5) * 12}%) scale(1.14)`;
    }
    if (motion) {
      const r = mark.parentElement.getBoundingClientRect();
      mark.style.transform = `translateY(${(1 - clamp((h - r.top) / r.height)) * 62}%)`;
    }
    if (y !== goal) frame = requestAnimationFrame(paint);
  }
  const wake = () => { if (!frame) frame = requestAnimationFrame(paint); };
  view.addEventListener("scroll", () => {
    const s = view.scrollTop;
    if (Math.abs(s - last) > 8) {
      header.classList.toggle("away", s > last && s > 320);
      last = s;
    }
    wake();
  }, { passive: true });
  header.addEventListener("focusin", () => header.classList.remove("away"));
  new ResizeObserver(wake).observe($("main"));
}

// Penanda metode meluncur ke pilihan aktif.
function installThumb(group) {
  const thumb = document.createElement("i");
  thumb.className = "thumb";
  group.prepend(thumb);
  const align = () => {
    const b = group.querySelector('[aria-pressed="true"]');
    if (!b?.offsetWidth) return;
    thumb.style.cssText = `width:${b.offsetWidth}px;height:${b.offsetHeight}px;transform:translate(${b.offsetLeft}px,${b.offsetTop}px)`;
  };
  new ResizeObserver(align).observe(group);
  document.fonts.ready.then(align);
  return align;
}
const rise = (nodes) => {
  if (motion)
    nodes.forEach((el, i) => el.animate(
      [{ opacity: 0, transform: "translateY(18px)" }, { opacity: 1, transform: "none" }],
      { duration: 620, delay: Math.min(i, 12) * 45, easing: "cubic-bezier(.16,1,.3,1)", fill: "backwards" },
    ));
};
