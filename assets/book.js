// 이필 · Feel & Fill — 스크롤하면 책이 펼쳐져요 (시범)
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const ss = (a, b, v) => { v = cl((v - a) / (b - a)); return v * v * (3 - 2 * v); };
  const opener = document.querySelector('.opener');
  const books = [...document.querySelectorAll('.book')];
  const marks = document.querySelector('.marks');
  const markLinks = [...marks.querySelectorAll('a')];
  const parts = [...document.querySelectorAll('[data-k].ch, [data-k].colophon')];

  function turnBook(book, p) {
    const spread = book.dataset.mode === 'spread';
    const leaves = [...book.querySelectorAll('.leaf')].sort((a, b) => a.dataset.i - b.dataset.i);
    const n = leaves.length, start = .06, end = .8, span = (end - start) / n, turn = span * .84;
    leaves.forEach((lf, i) => {
      const a = still ? 1 : ss(start + i * span, start + i * span + turn, p);
      lf.style.transform = `perspective(2600px) rotateY(${(-180 * a).toFixed(2)}deg)`;
      // 넘어가기 전엔 먼저 넘길 쪽이 위, 넘어간 뒤엔 나중에 넘긴 쪽이 위
      lf.style.zIndex = a > .5 ? 10 + i : 10 + (n - i);
      lf.style.setProperty('--sh', Math.sin(a * Math.PI).toFixed(3));
      if (i === 0) book.style.setProperty('--open', spread ? a.toFixed(4) : 0);
    });
    // '이 책의 한 문장'이 보이면 형광펜이 그어져요
    const si = spread ? 0 : 1, ds = start + si * span + turn * .9;
    book.style.setProperty('--draw', still ? 1 : ss(ds, ds + .07, p).toFixed(3));
    // 목차가 한 줄씩 켜지고, 옆면 탭도 같이 켜져요
    const items = [...book.querySelectorAll('.toc li')];
    const tabs = [...book.querySelectorAll('.tabs a')];
    items.forEach((li, i) => {
      const v = still ? 1 : ss(end + .01 + i * .022, end + .06 + i * .022, p);
      li.style.setProperty('--in', v.toFixed(3));
      const k = li.querySelector('a').getAttribute('href').slice(1);
      tabs.forEach(t => { if (t.dataset.k === k) t.classList.toggle('lit', v > .6 && !still); });
    });
  }

  function frame() {
    const r = opener.getBoundingClientRect();
    const p = still ? 1 : cl(-r.top / (opener.offsetHeight - innerHeight));
    const book = books.find(b => b.offsetParent !== null);
    if (book) turnBook(book, p);
    opener.style.setProperty('--hint', (1 - ss(0, .05, p)).toFixed(3));
    // 첫 화면을 지나면 책갈피 메뉴가 나와요
    marks.classList.toggle('show', still || r.bottom < innerHeight * .5);
    let on = null;
    for (const s of parts) if (s.getBoundingClientRect().top < innerHeight * .45) on = s.dataset.k;
    markLinks.forEach(a => a.classList.toggle('on', a.dataset.k === on));
  }

  let ticking = false;
  const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { ticking = false; frame(); }); } };
  addEventListener('scroll', req, { passive: true });
  addEventListener('resize', req);
  // 옆면 탭을 눌러도 그 장으로 가요
  document.querySelectorAll('.tabs a').forEach(a => a.addEventListener('click', e => {
    e.preventDefault(); document.getElementById(a.dataset.k).scrollIntoView({ behavior: still ? 'auto' : 'smooth' });
  }));
  frame();
})();
