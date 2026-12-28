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
