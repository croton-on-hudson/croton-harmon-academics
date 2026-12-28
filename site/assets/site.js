// Header navigation: the chapter picker opens a chapter; the section picker scrolls to a section and follows
// the reader's place as they scroll (scroll spy). The header's height is kept in --hdr, which the sticky
// section headings and anchor offsets use.
(() => {
  const root = document.documentElement;
  const header = document.getElementById('site-header');
  if (!header) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const setHeight = () => root.style.setProperty('--hdr', header.offsetHeight + 'px');
  setHeight();
  new ResizeObserver(setHeight).observe(header);
  // The fixed previous/next bar: keep its height in --pager-h, the space reserved below the page's last line.
  const pager = document.querySelector('.pager');
  if (pager) {
    const setPager = () => root.style.setProperty('--pager-h', pager.offsetHeight + 'px');
    setPager();
    new ResizeObserver(setPager).observe(pager);
  }

  // Light/dark: the system setting until the reader picks one. Picking the system's own theme forgets the choice,
  // so the page follows the system again.
  const toggle = header.querySelector('[data-theme-toggle]');
  const system = matchMedia('(prefers-color-scheme: dark)');
  const effective = () => root.dataset.theme || (system.matches ? 'dark' : 'light');
  const label = () => {
    const next = effective() === 'dark' ? 'light' : 'dark';
    toggle?.setAttribute('aria-label', `Switch to ${next} mode`);
    toggle?.setAttribute('title', `Switch to ${next} mode`);
  };
  toggle?.addEventListener('click', () => {
    const next = effective() === 'dark' ? 'light' : 'dark';
    const followsSystem = next === (system.matches ? 'dark' : 'light');
    try { followsSystem ? localStorage.removeItem('theme') : localStorage.setItem('theme', next); } catch (e) {}
    if (followsSystem) delete root.dataset.theme; else root.dataset.theme = next;
    label();
  });
  system.addEventListener('change', label);
  label();

  const chapter = header.querySelector('select[data-nav="chapter"]');
  if (chapter) {
    chapter.addEventListener('change', () => { if (chapter.value) location.href = chapter.value; });
    // Coming back with the Back button can restore the picker to the page we left; reset it.
    addEventListener('pageshow', () => {
      const sel = [...chapter.options].find(o => o.defaultSelected);
      if (sel) chapter.value = sel.value;
    });
  }

  const section = header.querySelector('select[data-nav="section"]');
  if (!section) return;
  const heads = [...document.querySelectorAll('.sec > h2[id]')];
  let hold = 0;  // while a chosen section scrolls into view, don't let the spy flick through the ones in between

  // A sticky heading that has scrolled past sits at the bottom of its section, so scrolling to the heading
  // itself would land at the end of the section. Scroll to the top of the heading's section instead.
  function goTo(id, smooth) {
    const el = id === 'top' ? document.getElementById('top') : document.getElementById(id);
    if (!el) return false;
    const box = el.matches('.sec > h2') ? el.parentElement : el;
    const extra = el.matches('.sec > h2') || box === el && el.id === 'top' ? 0 : stuckHeight(el);
    const y = box.getBoundingClientRect().top + scrollY - header.offsetHeight - extra;
    hold = Date.now() + 1200;
    scrollTo({ top: Math.max(0, Math.ceil(y)), behavior: smooth && !reduce ? 'smooth' : 'auto' });
    return true;
  }
  // Height of the sticky heading that will sit over el once el is at the top (0 outside a section).
  function stuckHeight(el) {
    const h = el.closest('.sec')?.querySelector(':scope > h2');
    return h && h !== el ? h.offsetHeight + 8 : 8;
  }

  section.addEventListener('change', () => {
    const id = section.value;
    if (goTo(id, true)) history.replaceState(null, '', id === 'top' ? location.pathname : '#' + id);
    section.blur();
  });
  // Links within the page (e.g. "see what to expect") get the same treatment.
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#"]');
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey) return;
    const id = decodeURIComponent(a.getAttribute('href').slice(1));
    if (id && goTo(id, true)) { e.preventDefault(); history.pushState(null, '', '#' + id); }
  });
  addEventListener('popstate', () => goTo(decodeURIComponent(location.hash.slice(1)) || 'top', false));
  if (location.hash) requestAnimationFrame(() => goTo(decodeURIComponent(location.hash.slice(1)), false));
  addEventListener('scrollend', () => { hold = 0; spy(); });

  let current = null;
  function spy() {
    ticking = false;
    const line = header.offsetHeight + 2;
    let cur = 'top';
    for (const h of heads) {
      if (h.parentElement.getBoundingClientRect().top <= line) cur = h.id; else break;
    }
    if (cur !== current) {
      if (current && current !== 'top') document.getElementById(current)?.classList.remove('stuck');
      if (cur !== 'top') document.getElementById(cur)?.classList.add('stuck');
      current = cur;
    }
    if (Date.now() > hold && section.value !== cur) section.value = cur;
  }
  let ticking = false;
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(spy); } }, { passive: true });
  addEventListener('resize', spy);
  spy();
})();

// Chart viewer: clicking a chart opens it full screen. Previous/next buttons, the left and right arrow keys
// and swipes flip through the charts on this page, stopping at the first and last; Esc, the close button or
// a click outside the chart closes it, and focus returns to the chart that opened it.
(() => {
  const links = [...document.querySelectorAll('.chapter a.zoom')];
  if (!links.length || !window.HTMLDialogElement) return;

  const dlg = document.createElement('dialog');
  dlg.className = 'lightbox';
  dlg.setAttribute('aria-label', 'Chart viewer');
  dlg.innerHTML = `
    <p class="lb-count" aria-live="polite"></p>
    <button type="button" class="lb-btn lb-close" aria-label="Close">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    <figure class="lb-figure"><img class="lb-img" alt=""><figcaption class="lb-cap"></figcaption></figure>
    <button type="button" class="lb-btn lb-prev" aria-label="Previous chart">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
    <button type="button" class="lb-btn lb-next" aria-label="Next chart">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>`;
  document.body.append(dlg);
  const img = dlg.querySelector('.lb-img'), cap = dlg.querySelector('.lb-cap'), count = dlg.querySelector('.lb-count');
  const prev = dlg.querySelector('.lb-prev'), next = dlg.querySelector('.lb-next');
  let at = 0, opener = null;

  // A chart's caption is the "Chart N." paragraph just before or after it; otherwise its alt text.
  function caption(a) {
    const block = a.closest('p') || a;
    for (const el of [block.previousElementSibling, block.nextElementSibling]) {
      if (el && el.matches('p.caption')) return el.textContent.trim();
    }
    return a.querySelector('img')?.alt || '';
  }

  function show(i) {
    at = Math.max(0, Math.min(links.length - 1, i));
    const a = links[at], src = a.querySelector('img');
    img.src = a.href;
    img.alt = src?.alt || '';
    cap.textContent = caption(a);
    count.textContent = `Chart ${at + 1} of ${links.length}`;
    prev.disabled = at === 0;
    next.disabled = at === links.length - 1;
    // Load the neighbors so flipping is instant.
    for (const j of [at - 1, at + 1]) if (links[j]) new Image().src = links[j].href;
  }

  function open(i) {
    opener = links[i];
    show(i);
    document.documentElement.classList.add('lb-open');
    dlg.showModal();
    (next.disabled ? dlg.querySelector('.lb-close') : next).focus();
  }

  links.forEach((a, i) => a.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;  // let "open in new tab" work
    e.preventDefault();
    open(i);
  }));
  prev.addEventListener('click', () => show(at - 1));
  next.addEventListener('click', () => show(at + 1));
  dlg.querySelector('.lb-close').addEventListener('click', () => dlg.close());
  dlg.addEventListener('close', () => {
    document.documentElement.classList.remove('lb-open');
    opener?.focus({ preventScroll: true });
  });
  dlg.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') { e.preventDefault(); show(at - 1); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); show(at + 1); }
    else if (e.key === 'Home') { e.preventDefault(); show(0); }
    else if (e.key === 'End') { e.preventDefault(); show(links.length - 1); }
  });
  // A click on the dark backdrop (not the chart, its caption or a button) closes the viewer.
  dlg.addEventListener('click', e => { if (e.target === dlg || e.target.classList.contains('lb-figure')) dlg.close(); });

  // Swipe left or right on touch screens.
  let x0 = null, y0 = null;
  dlg.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
  dlg.addEventListener('touchend', e => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
    if (Math.abs(dx) > 50 && Math.abs(dx) > 1.5 * Math.abs(dy)) show(at + (dx < 0 ? 1 : -1));
    x0 = null;
  });
})();
