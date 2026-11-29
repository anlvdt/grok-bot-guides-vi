(function () {
  const root = document.documentElement;
  const prefix = root.getAttribute('data-root-prefix') || './';
  const saved = localStorage.getItem('gb-theme-v2') || 'light';
  root.setAttribute('data-theme', saved);

  function normVi(s) {
    return (s || '')
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .replace(/[đĐ]/g, 'd')
      .toLowerCase()
      .trim();
  }

  // 1. Theme toggle with crisp inline SVG icons
  const SUN_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>';
  const MOON_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>';

  function updateThemeButtons() {
    const cur = root.getAttribute('data-theme');
    document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
      btn.innerHTML = cur === 'dark' ? `${SUN_SVG}<span>Sáng</span>` : `${MOON_SVG}<span>Tối</span>`;
      btn.setAttribute('aria-label', cur === 'dark' ? 'Chuyển sang giao diện Sáng' : 'Chuyển sang giao diện Tối');
    });
  }
  updateThemeButtons();

  document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('gb-theme-v2', next);
      updateThemeButtons();
    });
  });

  // 2. Category Dropdown & Mobile Drawer
  const catDrop = document.querySelector('[data-cat-dropdown]');
  const catTrigger = document.querySelector('[data-cat-trigger]');
  if (catDrop && catTrigger) {
    catTrigger.addEventListener('click', (e) => {
      e.stopPropagation();
      const isOpen = catDrop.classList.toggle('open');
      catTrigger.setAttribute('aria-expanded', String(isOpen));
    });
    document.addEventListener('click', (e) => {
      if (!catDrop.contains(e.target)) {
        catDrop.classList.remove('open');
        catTrigger.setAttribute('aria-expanded', 'false');
      }
    });
  }

  const mobBtn = document.querySelector('[data-mobile-toggle]');
  const mobDrawer = document.querySelector('[data-mobile-drawer]');
  if (mobBtn && mobDrawer) {
    mobBtn.addEventListener('click', () => {
      const open = mobDrawer.classList.toggle('open');
      mobBtn.setAttribute('aria-expanded', String(open));
    });
  }

  // 3. Copy code buttons
  document.querySelectorAll('.copy-btn').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const pre = btn.closest('.code-wrap')?.querySelector('pre');
      if (!pre) return;
      try {
        await navigator.clipboard.writeText(pre.innerText);
        btn.textContent = 'Đã chép ✓';
        btn.classList.add('copied');
        setTimeout(() => {
          btn.textContent = 'Sao chép';
          btn.classList.remove('copied');
        }, 1600);
      } catch (e) {
        btn.textContent = 'Lỗi chép';
      }
    });
  });

  // 4. Homepage diacritic-insensitive filter & live count
  const searchInput = document.getElementById('guide-search');
  const filterPills = document.querySelectorAll('.filter-pill');
  const cards = document.querySelectorAll('[data-guide-card]');
  const filterStatus = document.getElementById('filter-status');
  const emptyBox = document.getElementById('filter-empty');
  const resetBtn = document.getElementById('filter-reset');
  let activeCat = 'all';

  function applyFilters() {
    const q = normVi(searchInput?.value || '');
    let visible = 0;
    cards.forEach((c) => {
      const cat = c.getAttribute('data-cat') || '';
      const txt = normVi(c.getAttribute('data-search') || '');
      const okCat = activeCat === 'all' || cat === activeCat;
      const okQ = !q || txt.includes(q);
      const show = okCat && okQ;
      c.style.display = show ? '' : 'none';
      if (show) visible += 1;
    });
    if (filterStatus) {
      filterStatus.textContent = `Hiển thị ${visible} / ${cards.length} hướng dẫn`;
    }
    if (emptyBox) {
      emptyBox.classList.toggle('visible', visible === 0);
    }
  }

  if (searchInput) {
    searchInput.addEventListener('input', applyFilters);
  }
  filterPills.forEach((pill) => {
    pill.addEventListener('click', () => {
      filterPills.forEach((p) => p.classList.remove('active'));
      pill.classList.add('active');
      activeCat = pill.getAttribute('data-filter') || 'all';
      applyFilters();
    });
  });
  if (resetBtn) {
    resetBtn.addEventListener('click', () => {
      if (searchInput) searchInput.value = '';
      activeCat = 'all';
      filterPills.forEach((p) => p.classList.toggle('active', p.getAttribute('data-filter') === 'all'));
      applyFilters();
    });
  }

  // 5. Global Command Palette (Cmd+K / Ctrl+K / /)
  const palette = document.getElementById('cmd-palette');
  const cmdInput = document.getElementById('cmd-input');
  const cmdResults = document.getElementById('cmd-results');
  let searchItems = null;
  let selectedIdx = 0;
  let renderedItems = [];

  async function ensureIndex() {
    if (searchItems) return searchItems;
    try {
      const res = await fetch(`${prefix}assets/js/search-index.json`);
      searchItems = await res.json();
    } catch (e) {
      searchItems = [];
    }
    return searchItems;
  }

  function renderResults(qRaw) {
    if (!cmdResults || !searchItems) return;
    const q = normVi(qRaw);
    const filtered = (q
      ? searchItems.filter((it) => normVi(`${it.title} ${it.subtitle} ${it.kind} ${it.meta || ''}`).includes(q))
      : searchItems.slice(0, 10)
    ).slice(0, 12);

    renderedItems = filtered;
    selectedIdx = 0;
    if (!filtered.length) {
      cmdResults.innerHTML = '<div class="cmd-empty">Không tìm thấy kết quả phù hợp. Thử gõ tên vai trò, công cụ (Figma, Linear, Sales...) hoặc "Lê Ẩn".</div>';
      return;
    }
    cmdResults.innerHTML = filtered
      .map((it, idx) => {
        const href = `${prefix}${it.url}`;
        return `<a class="cmd-item ${idx === 0 ? 'selected' : ''}" href="${href}" data-cmd-idx="${idx}">
          <div class="cmd-item-main">
            <strong>${it.title}</strong>
            <span>${it.subtitle}</span>
          </div>
          <span class="badge">${it.kind}</span>
        </a>`;
      })
      .join('');
  }

  async function openPalette() {
    if (!palette || !cmdInput) return;
    palette.classList.add('open');
    palette.setAttribute('aria-hidden', 'false');
    await ensureIndex();
    renderResults(cmdInput.value);
    setTimeout(() => cmdInput.focus(), 20);
  }

  function closePalette() {
    if (!palette) return;
    palette.classList.remove('open');
    palette.setAttribute('aria-hidden', 'true');
  }

  document.querySelectorAll('[data-open-search]').forEach((btn) => {
    btn.addEventListener('click', openPalette);
  });
  if (palette) {
    palette.addEventListener('click', (e) => {
      if (e.target === palette) closePalette();
    });
  }
  if (cmdInput) {
    cmdInput.addEventListener('input', () => renderResults(cmdInput.value));
    cmdInput.addEventListener('keydown', (e) => {
      if (!renderedItems.length) return;
      const items = cmdResults.querySelectorAll('.cmd-item');
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        selectedIdx = (selectedIdx + 1) % renderedItems.length;
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        selectedIdx = (selectedIdx - 1 + renderedItems.length) % renderedItems.length;
      } else if (e.key === 'Enter') {
        e.preventDefault();
        const chosen = items[selectedIdx];
        if (chosen) window.location.href = chosen.getAttribute('href');
        return;
      }
      items.forEach((el, i) => el.classList.toggle('selected', i === selectedIdx));
      items[selectedIdx]?.scrollIntoView({ block: 'nearest' });
    });
  }

  document.addEventListener('keydown', (e) => {
    const tag = document.activeElement?.tagName;
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (palette?.classList.contains('open')) closePalette();
      else openPalette();
    } else if (e.key === '/' && !['INPUT', 'TEXTAREA'].includes(tag)) {
      e.preventDefault();
      openPalette();
    } else if (e.key === 'Escape') {
      closePalette();
      if (catDrop) {
        catDrop.classList.remove('open');
        catTrigger?.setAttribute('aria-expanded', 'false');
      }
    }
  });

  // 6. Article Reading Progress Bar, ScrollSpy TOC & Back to Top
  const progressBar = document.getElementById('reading-progress');
  const articleEl = document.querySelector('article');
  const backTopBtn = document.getElementById('back-to-top');

  function updateScrollUI() {
    const y = window.scrollY;
    if (backTopBtn) {
      backTopBtn.classList.toggle('visible', y > 420);
    }
    if (progressBar && articleEl) {
      const rect = articleEl.getBoundingClientRect();
      const total = Math.max(articleEl.offsetHeight - window.innerHeight * 0.65, 1);
      const passed = Math.min(Math.max(-rect.top + 80, 0), total);
      progressBar.style.width = `${Math.round((passed / total) * 100)}%`;
    }
  }
  window.addEventListener('scroll', updateScrollUI, { passive: true });
  updateScrollUI();

  if (backTopBtn) {
    backTopBtn.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
  }

  const tocLinks = Array.from(document.querySelectorAll('.toc-aside .toc-list a'));
  if (tocLinks.length && 'IntersectionObserver' in window) {
    const headings = tocLinks
      .map((a) => document.getElementById((a.getAttribute('href') || '').slice(1)))
      .filter(Boolean);
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = entry.target.id;
            tocLinks.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === `#${id}`));
          }
        });
      },
      { rootMargin: '-84px 0px -70% 0px', threshold: 0.01 }
    );
    headings.forEach((h) => observer.observe(h));
  }

  // 7. Enhanced Lightbox for article images
  const lb = document.getElementById('lightbox');
  const lbImg = lb?.querySelector('img');
  const lbCap = lb?.querySelector('.lightbox-caption');
  const lbClose = lb?.querySelector('.lightbox-close');
  function closeLightbox() {
    if (!lb || !lbImg) return;
    lb.classList.remove('open');
    lb.setAttribute('aria-hidden', 'true');
    lbImg.removeAttribute('src');
    if (lbCap) lbCap.textContent = '';
  }
  if (lb && lbImg) {
    document.querySelectorAll('.prose figure img').forEach((img) => {
      img.addEventListener('click', () => {
        lbImg.src = img.src;
        lbImg.alt = img.alt;
        const cap = img.closest('figure')?.querySelector('figcaption')?.textContent || img.alt || '';
        if (lbCap) lbCap.textContent = cap;
        lb.classList.add('open');
        lb.setAttribute('aria-hidden', 'false');
      });
    });
    lb.addEventListener('click', (e) => {
      if (e.target === lb || e.target === lbClose || e.target === lbImg) closeLightbox();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeLightbox();
    });
  }
})();
