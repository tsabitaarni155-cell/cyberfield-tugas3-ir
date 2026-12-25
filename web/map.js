"use strict";
/* Peta PCA 3D: rotasi dan proyeksi 148 titik, digambar hanya saat ada perubahan. */
function turn([x, y, z], ax, ay) {
  const cy = Math.cos(ay), sy = Math.sin(ay), cx = Math.cos(ax), sx = Math.sin(ax);
  const x1 = x * cy + z * sy, z1 = z * cy - x * sy;
  return [x1, y * cx - z1 * sx, y * sx + z1 * cx];
}
function atlas(docs, neighbors, select, canvas) {
  const ctx = canvas.getContext("2d");
  const radius = Math.max(...docs.map((d) => Math.hypot(...d.xyz)));
  let ax = 0.12, ay = -0.25, dots = [], drag = null, hover = -1;
  function draw() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    const ratio = Math.min(2, devicePixelRatio);
    canvas.width = w * ratio;
    canvas.height = h * ratio;
    ctx.scale(ratio, ratio);
    const size = 0.58 * Math.min(w, h), at = +select.value;
    dots = docs.map((d) => {
      const [x, y, z] = turn(d.xyz.map((v) => v / radius), ax, ay);
      return [w / 2 + x * size, h / 2 + y * size, z];
    });
    const near = neighbors[at];
    ctx.lineWidth = 1;
    ctx.strokeStyle = "#ffffff1c";
    ctx.beginPath();
    dots.forEach(([x, y], i) => neighbors[i].forEach((j) => {
      ctx.moveTo(x, y);
      ctx.lineTo(dots[j][0], dots[j][1]);
    }));
    ctx.stroke();
    ctx.lineWidth = 2;
    ctx.strokeStyle = "#ff5a1f";
    ctx.beginPath();
    near.forEach((j) => {
      ctx.moveTo(dots[at][0], dots[at][1]);
      ctx.lineTo(dots[j][0], dots[j][1]);
    });
    ctx.stroke();
    const dot = (i, r, fill) => {
      ctx.beginPath();
      ctx.arc(dots[i][0], dots[i][1], r, 0, 7);
      ctx.fillStyle = fill;
      ctx.fill();
    };
    dots.forEach((d, i) => dot(i, 3.2 + d[2] * 1.4, `rgba(237,237,235,${0.62 + d[2] * 0.3})`));
    near.forEach((i) => { dot(i, 7.5, "#0b0b0c"); dot(i, 5.5, "#fff"); });
    dot(at, 11, "#0b0b0c");
    dot(at, 9, "#ff5a1f");
    if (hover >= 0 && hover !== at) dot(hover, 6.5, "#fff");
    for (const i of new Set([at, hover])) {
      if (i < 0) continue;
      ctx.font = "600 13px Manrope, sans-serif";
      let text = docs[i].title;
      while (text.length > 4 && ctx.measureText(text).width > w - 48) text = text.slice(0, -2);
      if (text !== docs[i].title) text += "…";
      const tw = ctx.measureText(text).width + 20;
      const x = Math.max(8, Math.min(w - tw - 8, dots[i][0] - tw / 2));
      const y = Math.max(8, dots[i][1] - 44);
      ctx.fillStyle = i === at ? "#fff" : "#2a2a2d";
      ctx.beginPath();
      ctx.roundRect(x, y, tw, 28, 8);
      ctx.fill();
      ctx.fillStyle = i === at ? "#0b0b0c" : "#fff";
      ctx.fillText(text, x + 10, y + 18.5);
    }
  }
  const hit = (e) => {
    let best = -1, near = e.pointerType === "touch" ? 24 : 14;
    dots.forEach(([x, y], i) => {
      const d = Math.hypot(x - e.offsetX, y - e.offsetY);
      if (d < near) { near = d; best = i; }
    });
    return best;
  };
  new ResizeObserver(draw).observe(canvas);
  canvas.onpointerdown = (e) => {
    canvas.setPointerCapture(e.pointerId);
    drag = [e.clientX, e.clientY, ax, ay];
  };
  canvas.onpointermove = (e) => {
    if (drag) {
      ax = drag[2] - (e.clientY - drag[1]) / 160;
      ay = drag[3] + (e.clientX - drag[0]) / 160;
      return draw();
    }
    const h = hit(e);
    if (h !== hover) {
      hover = h;
      canvas.style.cursor = h < 0 ? "" : "pointer";
      draw();
    }
  };
  canvas.onpointercancel = () => (drag = null);
  canvas.onpointerleave = () => {
    if (hover < 0) return;
    hover = -1;
    draw();
  };
  canvas.onpointerup = (e) => {
    if (drag && Math.hypot(e.clientX - drag[0], e.clientY - drag[1]) < 6) {
      const h = hit(e);
      if (h >= 0) { select.value = h; select.onchange(); }
    }
    drag = null;
  };
  return draw;
}
