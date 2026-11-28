(function () {
  const root = document.documentElement;
  const saved = localStorage.getItem('gb-theme') || 'dark';
  root.setAttribute('data-theme', saved);

  function updateThemeButtons() {
    const cur = root.getAttribute('data-theme');
    document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
      btn.textContent = cur === 'dark' ? '☀ Sáng' : '☾ Tối';
    });
  }
  updateThemeButtons();

  document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('gb-theme', next);
      updateThemeButtons();
    });
  });

  // Copy code buttons
  document.querySelectorAll('.copy-btn').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const pre = btn.closest('.code-wrap')?.querySelector('pre');
      if (!pre) return;
      try {
        await navigator.clipboard.writeText(pre.innerText);
        const old = btn.textContent;
        btn.textContent = 'Đã chép';
        setTimeout(() => { btn.textContent = old; }, 1600);
      } catch (e) {
        btn.textContent = 'Lỗi chép';
      }
    });
  });

  // Search and category filter on index
  const searchInput = document.getElementById('guide-search');
  const filterPills = document.querySelectorAll('.filter-pill');
  const cards = document.querySelectorAll('[data-guide-card]');
  let activeCat = 'all';

  function applyFilters() {
    const q = (searchInput?.value || '').trim().toLowerCase();
    cards.forEach((c) => {
      const cat = c.getAttribute('data-cat') || '';
      const txt = (c.getAttribute('data-search') || '').toLowerCase();
      const okCat = activeCat === 'all' || cat === activeCat;
      const okQ = !q || txt.includes(q);
      c.style.display = okCat && okQ ? '' : 'none';
    });
  }

  if (searchInput) {
    searchInput.addEventListener('input', applyFilters);
    document.addEventListener('keydown', (e) => {
      if (e.key === '/' && document.activeElement !== searchInput && !['INPUT', 'TEXTAREA'].includes(document.activeElement?.tagName)) {
        e.preventDefault();
        searchInput.focus();
      }
    });
  }

  filterPills.forEach((pill) => {
    pill.addEventListener('click', () => {
      filterPills.forEach((p) => p.classList.remove('active'));
      pill.classList.add('active');
      activeCat = pill.getAttribute('data-filter') || 'all';
      applyFilters();
    });
  });

  // Lightbox for article images
  const lb = document.getElementById('lightbox');
  const lbImg = lb?.querySelector('img');
  if (lb && lbImg) {
    document.querySelectorAll('.prose figure img').forEach((img) => {
      img.addEventListener('click', () => {
        lbImg.src = img.src;
        lbImg.alt = img.alt;
        lb.classList.add('open');
      });
    });
    lb.addEventListener('click', () => {
      lb.classList.remove('open');
      lbImg.removeAttribute('src');
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        lb.classList.remove('open');
        lbImg.removeAttribute('src');
      }
    });
  }
})();
