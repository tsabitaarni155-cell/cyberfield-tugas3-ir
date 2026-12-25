"use strict";
/* Satu keluarga ikon: kisi 24, garis 1.75, bagian ".hot" memakai warna aksen. */
const icons = {
  logo: '<g fill="currentColor" stroke="none"><rect x="2" y="9" width="3" height="12" rx="1"/><rect x="6.25" y="9" width="3" height="12" rx="1"/><rect class="hotfill" x="10.5" y="3" width="3" height="18" rx="1"/><rect x="14.75" y="9" width="3" height="12" rx="1"/><rect x="19" y="9" width="3" height="12" rx="1"/></g>',
  search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/>',
  compare: '<path d="M4 20V9M9.3 20V4M14.7 20v-8M20 20V7"/>',
  chart: '<path d="M4 4v16h16"/><path d="m8 15 3.5-4.5 3 2.5L20 6"/>',
  flow: '<circle cx="5" cy="6" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="19" cy="12" r="2"/><path d="M7 6h3a3 3 0 0 1 3 3 3 3 0 0 0 3 3h1M7 18h3a3 3 0 0 0 3-3 3 3 0 0 1 3-3"/>',
  save: '<path d="M6 4h12v16l-6-4.5L6 20Z"/>',
  arrow: '<path d="M4 12h15M13 6l6 6-6 6"/>',
  out: '<path d="M7 17 17 7M9 7h8v8"/>',
  up: '<path d="M12 20V5M6 11l6-6 6 6"/>',
  down: '<path d="M12 4v11M7 10.5l5 5 5-5M4 20h16"/>',
  close: '<path d="m6 6 12 12M18 6 6 18"/>',
  reset: '<path d="M4 5v5h5"/><path d="M4.6 10A8 8 0 1 1 4 13.5"/>',
  list: '<path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/>',
  corpus: '<path d="M4 8h16v12H4zM6 4.8h12"/><path class="hot" d="M8 12h5"/>',
  index: '<path d="M4 5h16M4 10h10M4 15h16M4 20h7"/><path class="hot" d="M18 10h2"/>',
  vector: '<path d="M5 19 19 5M5 19h15M5 19V4"/><circle class="hotfill" cx="19" cy="5" r="2"/>',
  rank: '<path d="M9 6h11M9 12h8M9 18h5"/><path class="hot" d="M4.5 5v3M4.5 11v3M4.5 17v3"/>',
  check: '<circle cx="12" cy="12" r="8.5"/><path class="hot" d="m8.2 12.3 2.6 2.6 5-5.4"/>',
  bm25: '<path d="M4 20c1-9 4-13 16-14"/><path class="hot" d="M4 4h16" stroke-dasharray="2 3"/>',
  tfidf: '<path d="M4 20 9 4M4 20l16-5"/><path class="hot" d="M6.8 11.2a9 9 0 0 1 6 6"/>',
  semantic: '<circle cx="12" cy="12" r="8.5" stroke-dasharray="2 3"/><circle class="hotfill" cx="12" cy="12" r="2.2"/><circle cx="8" cy="8" r=".8"/><circle cx="16.5" cy="10" r=".8"/><circle cx="10" cy="17" r=".8"/>',
  hybrid: '<path d="M4 5c7 0 5 7 11 7M4 19c7 0 5-7 11-7"/><path class="hot" d="M15 12h5"/>',
};
const icon = (name, size = 20) =>
  `<svg class="ico" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${icons[name]}</svg>`;
