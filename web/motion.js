// Navigation and native scroll animations. Never intercept wheel or touchmove.
function espresso() {
  const open = document.createElement("button");
  open.id = "browse";
  open.type = "button";
  open.innerHTML = "Semua kueri " + icon("arrow");
  $("#reset").before(open);
  open.onclick = () => $("#topics").showModal();
  $("#topic-list").innerHTML = data.queries
    .map(
      (text, i) =>
        `<button data-example="${i}"><small>${String(i + 1).padStart(2, "0")}</small>${esc(text)} ${icon("arrow")}</button>`,
    )
    .join("");
  if (!motion) return;
  installChoice();
  function rolls() {
    all(
      "nav button,.primary,.examples button,#methods button,#up,#lessons .link",
    ).forEach((button) => {
      if (button.querySelector(".roll")) return;
      const text = [...button.childNodes].find(
        (n) => n.nodeType === 3 && n.textContent.trim(),
      );
      if (!text) return;
      const part = document.createElement("span");
      part.className = "roll";
      part.innerHTML =
        "<b>" +
        esc(text.textContent.trim()) +
        '</b><b aria-hidden="true">' +
        esc(text.textContent.trim()) +
        "</b>";
      text.replaceWith(part);
    });
  }
  rolls();
  const nav = $("nav");
  function syncNav() {
    const active = nav.querySelector(".active");
    if (!active) return;
    nav.style.setProperty("--at", active.offsetLeft + "px");
    nav.style.setProperty("--length", active.offsetWidth + "px");
    nav.classList.add("sliding");
  }
  syncNav();
  new ResizeObserver(syncNav).observe(nav);
  document.fonts.ready.then(syncNav);
  document.addEventListener("cf-route", syncNav);
  const hero = $(".hero"),
    atlasSection = $("#atlas");
  const clamp = gsap.utils.clamp(0, 1);
  const map = gsap
    .timeline({ paused: true })
    .fromTo(
      "#atlas>div:first-child>*",
      { opacity: 0, y: 24 },
      { opacity: 1, y: 0, duration: 0.5, stagger: 0.06 },
      0,
    )
    .fromTo(
      "canvas",
      { scale: 0.87, opacity: 0.18 },
      { scale: 1, opacity: 1, duration: 0.7, ease: "power2.out" },
      0,
    );
  let frame = 0;
  function paint() {
    frame = 0;
    const h = view.clientHeight,
      y = view.scrollTop,
      end = view.scrollHeight - h - y < 3;
    if (page === "home") {
      const f = clamp(y / hero.offsetHeight);

      hero.style.setProperty("--depth", f.toFixed(3));
      $("figure").style.translate = "0 " + f * 10 + "px";
    }
    if (!atlasSection.hidden)
      map.progress(
        end
          ? 1
          : clamp((h - atlasSection.getBoundingClientRect().top) / (h * 0.67)),
      );
  }
  const schedule = () => {
    if (!frame) frame = requestAnimationFrame(paint);
  };
  view.addEventListener("scroll", schedule, { passive: true });
  new ResizeObserver(schedule).observe($("main"));
  document.addEventListener("cf-route", () => {
    rolls();
    schedule();
    const active = $("nav .active");
    if (active)
      gsap.fromTo(active, { y: 5 }, { y: 0, duration: 0.35, overwrite: true });
    if (page !== "home")
      gsap.fromTo(
        "#" + page + " h2 em",
        { clipPath: "inset(0 100% 0 0)" },
        {
          clipPath: "inset(-20% -12% -20% -10%)",
          duration: 0.68,
          delay: 0.09,
          ease: "power3.out",
          clearProps: "clipPath",
        },
      );
  });
  schedule();
  const obs = new IntersectionObserver(
    (entries) => {
      for (const e of entries)
        if (e.isIntersecting) {
          obs.unobserve(e.target);
          gsap.fromTo(
            e.target,
            { y: 17, opacity: 0 },
            {
              y: 0,
              opacity: 1,
              delay: (e.target.dataset.delay || 0) * 0.045,
              duration: 0.5,
              ease: "power3.out",
              clearProps: "transform,opacity",
            },
          );
        }
    },
    { root: view },
  );
  new MutationObserver(() => {
    obs.disconnect();
    all("#results .entry").forEach((e, i) => {
      e.dataset.delay = i % 5;
      obs.observe(e);
    });
  }).observe($("#results"), { childList: true });
  document.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    if (b.hasAttribute("data-save"))
      gsap.fromTo(
        "#saved span",
        { scale: 1.7 },
        { scale: 1, duration: 0.52, ease: "back.out(2)" },
      );
    if (b.matches("#methods button,.pill,[data-jump],.primary")) {
      const bounds = b.getBoundingClientRect(),
        pulse = document.createElement("i");
      pulse.className = "pulse";
      pulse.setAttribute("aria-hidden", "true");
      pulse.style.left =
        (e.clientX ? e.clientX - bounds.left : bounds.width / 2) + "px";
      pulse.style.top =
        (e.clientY ? e.clientY - bounds.top : bounds.height / 2) + "px";
      b.append(pulse);
      gsap.to(pulse, {
        scale: bounds.width / 6,
        opacity: 0,
        duration: 0.58,
        onComplete: () => pulse.remove(),
      });
    }
  });
  if (matchMedia("(pointer:fine)").matches) {
    for (const b of all(".primary,#saved,.logo")) {
      b.onpointermove = (e) => {
        const r = b.getBoundingClientRect();
        gsap.to(b, {
          x: (e.clientX - r.left - r.width / 2) * 0.065,
          y: (e.clientY - r.top - r.height / 2) * 0.12,
          duration: 0.24,
          overwrite: "auto",
        });
      };
      b.onpointerleave = () =>
        gsap.to(b, {
          x: 0,
          y: 0,
          duration: 0.32,
          ease: "power3.out",
          overwrite: "auto",
        });
    }
  }
}

// Align a small terracotta index with the selected search method.
function installChoice() {
  const group = $("#methods");
  const index = document.createElement("i");
  index.className = "choice-index";
  index.setAttribute("aria-hidden", "true");
  group.append(index);
  const align = (animate = false) => {
    const selected = group.querySelector('[aria-pressed="true"]');
    if (!selected || !selected.offsetWidth) return;
    const left = selected.offsetLeft + selected.offsetWidth / 2 - 12;
    const top = selected.offsetTop + selected.offsetHeight - 5;
    gsap.killTweensOf(index);
    if (!animate || top !== gsap.getProperty(index, "y")) {
      gsap.set(index, {x:left, y:top});
      if (animate) gsap.fromTo(index,{scaleX:0},{scaleX:1,duration:.26});
    } else {
      gsap.to(index, {x:left, scaleX:1, duration:.32, ease:"power3.out"});
    }
  };
  new ResizeObserver(() => align()).observe(group);
  document.fonts.ready.then(() => align());
  document.addEventListener("cf-choice", () => align(true));
  document.addEventListener("cf-route", () => align());
}
