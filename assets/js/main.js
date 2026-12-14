{
  // mobile menu
  const btn = document.querySelector('.navbtn');
  const links = document.querySelector('.links');
  if (btn && links) {
    btn.addEventListener('click', () => {
      const open = links.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
  }

  // headshot: fall back to initials if the photo file is missing
  for (const img of document.querySelectorAll('.photo img')) {
    const hide = () => { img.remove(); };
    if (img.complete && img.naturalWidth === 0) hide();
    else img.addEventListener('error', hide);
  }

  // work page filters (category in #hash so links can be shared)
  const bar = document.querySelector('.filters');
  if (bar) {
    const groups = [...document.querySelectorAll('.group')];
    const buttons = [...bar.querySelectorAll('button')];
    const show = (cat) => {
      if (!buttons.some(b => b.dataset.cat === cat)) cat = 'all';
      for (const b of buttons) b.setAttribute('aria-pressed', String(b.dataset.cat === cat));
      for (const g of groups) {
        const dup = g.dataset.dup === 'true';
        g.hidden = cat === 'all' ? dup : g.dataset.cat !== cat;
      }
    };
    for (const b of buttons) {
      b.addEventListener('click', () => {
        show(b.dataset.cat);
        try { history.replaceState(null, '', b.dataset.cat === 'all' ? location.pathname : '#' + b.dataset.cat); } catch (e) {}
      });
    }
    show(location.hash.slice(1) || 'all');
    window.addEventListener('hashchange', () => show(location.hash.slice(1) || 'all'));
  }

  const y = document.getElementById('year');
  if (y) y.textContent = String(new Date().getFullYear());
}
