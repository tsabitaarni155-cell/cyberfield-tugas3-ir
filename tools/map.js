import { Vector3, Euler } from "three";
// Camera-space projection in Three.js, then draw only when the view changes.
window.atlas = (docs, neighbors, select, canvas) => {
  const ctx = canvas.getContext("2d"),
    pts = docs.map((d) => new Vector3(...d.xyz));
  const radius = Math.max(...pts.map((v) => v.length()));
  const angle = new Euler(0.12, -0.25, 0);
  let pixels = [],
    drag = null;
  function draw() {
    const width = canvas.clientWidth,
      height = canvas.clientHeight;
    if (!width || !height) return;
    const ratio = Math.min(2, devicePixelRatio);
    canvas.width = width * ratio;
    canvas.height = height * ratio;
    ctx.scale(ratio, ratio);
    const size = 0.46 * Math.min(width, height),
      idx = Number(select.value);
    pixels = pts.map((v) => {
      const p = v.clone().divideScalar(radius).applyEuler(angle);
      return [width / 2 + p.x * size, height / 2 + p.y * size, 3 + p.z * 1.8];
    });
    for (const strong of [false, true]) {
      ctx.lineWidth = strong ? 1.6 : 0.7;
      ctx.strokeStyle = strong ? "#ae3619" : "#77300c25";
      pixels.forEach(([x, y], i) => {
        if ((idx === i) !== strong) return;
        for (const j of neighbors[i]) {
          ctx.beginPath();
          ctx.moveTo(x, y);
          ctx.lineTo(...pixels[j].slice(0, 2));
          ctx.stroke();
        }
      });
    }
    function dot(i, fill, r) {
      const [x, y, z] = pixels[i];
      ctx.beginPath();
      ctx.arc(x, y, r || z, 0, Math.PI * 2);
      ctx.fillStyle = fill;
      ctx.fill();
    }
    pixels.forEach((p, i) => dot(i, "#70351bbe"));
    neighbors[idx].forEach((i) => dot(i, "#de562f", 6));
    dot(idx, "#fff", 12);
    dot(idx, "#a62a0c", 9);
    const [x, y] = pixels[idx];
    ctx.fillStyle = "#361e18";
    ctx.font = "bold 14px monospace";
    ctx.fillText(docs[idx].id, Math.min(width - 40, x + 12), y - 9);
  }
  new ResizeObserver(draw).observe(canvas);
  canvas.onpointerdown = (e) => {
    canvas.setPointerCapture(e.pointerId);
    drag = [e.clientX, e.clientY, angle.x, angle.y];
  };
  canvas.onpointermove = (e) => {
    if (!drag) return;
    angle.set(
      drag[2] - (e.clientY - drag[1]) / 110,
      drag[3] + (e.clientX - drag[0]) / 110,
      0,
    );
    draw();
  };
  canvas.onpointercancel = () => (drag = null);
  canvas.onpointerup = (e) => {
    if (drag && Math.hypot(e.clientX - drag[0], e.clientY - drag[1]) < 6) {
      const dist = pixels.map(([x, y]) =>
        Math.hypot(x - e.offsetX, y - e.offsetY),
      );
      if (Math.min(...dist) < 16) {
        select.value = dist.indexOf(Math.min(...dist));
        select.onchange();
      }
    }
    drag = null;
  };
  return draw;
};
