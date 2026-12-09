(function () {
  'use strict';

  /* 1. Dark / Light Theme Toggle */
  const themeBtn = document.getElementById('ol-theme-toggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme') || 'dark';
      const next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem('ol-theme', next); } catch (_) {}
    });
  }

  /* 2. Sidebar Collapsible Trees & Mobile Drawer */
  document.querySelectorAll('[data-nav-toggle]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const item = btn.closest('.ol-nav-item');
      if (!item) return;
      const open = item.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  const sidebar = document.getElementById('ol-sidebar');
  const backdrop = document.getElementById('ol-sidebar-backdrop');
  const openBtn = document.getElementById('ol-sidebar-toggle');
  const closeBtn = document.getElementById('ol-sidebar-close');

  function setDrawer(open) {
    if (!sidebar) return;
    sidebar.classList.toggle('is-open', open);
    if (backdrop) backdrop.classList.toggle('is-open', open);
    if (openBtn) openBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.body.style.overflow = open ? 'hidden' : '';
  }

  openBtn?.addEventListener('click', () => setDrawer(true));
  closeBtn?.addEventListener('click', () => setDrawer(false));
  backdrop?.addEventListener('click', () => setDrawer(false));

  /* 3. Copy-to-Clipboard Buttons */
  document.querySelectorAll('[data-copy-btn]').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const block = btn.closest('.ol-codeblock');
      const code = block?.querySelector('code')?.innerText || '';
      if (!code) return;
      try {
        await navigator.clipboard.writeText(code);
        const label = btn.querySelector('.ol-copy-label');
        btn.classList.add('is-copied');
        if (label) label.textContent = 'Copied!';
        setTimeout(() => {
          btn.classList.remove('is-copied');
          if (label) label.textContent = 'Copy';
        }, 1800);
      } catch (_) {}
    });
  });

  /* 4. Right TOC Scroll-Spy */
  const tocNav = document.getElementById('ol-toc-nav');
  if (tocNav) {
    const links = Array.from(tocNav.querySelectorAll('a[href^="#"]'));
    const headings = links
      .map((a) => document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))))
      .filter(Boolean);

    if (headings.length > 0 && 'IntersectionObserver' in window) {
      const byId = new Map(links.map((a) => [decodeURIComponent(a.getAttribute('href').slice(1)), a]));
      const setActive = (id) => {
        links.forEach((l) => l.classList.remove('is-active'));
        byId.get(id)?.classList.add('is-active');
      };

      const observer = new IntersectionObserver(
        (entries) => {
          const visible = entries.filter((e) => e.isIntersecting);
          if (visible.length > 0) {
            setActive(visible[0].target.id);
          }
        },
        { rootMargin: '-80px 0px -70% 0px', threshold: 0.1 }
      );

      headings.forEach((h) => observer.observe(h));
      setActive(headings[0].id);
    }
  }

  /* 5. Instant Ctrl+K Search Modal */
  const modal = document.getElementById('ol-search-modal');
  const searchOpen = document.getElementById('ol-search-open');
  const searchClose = document.getElementById('ol-search-close');
  const searchBackdrop = document.getElementById('ol-search-backdrop');
  const searchInput = document.getElementById('ol-search-input');
  const searchResults = document.getElementById('ol-search-results');

  let indexData = null;
  let selectedIdx = -1;

  function escapeHtml(str) {
    return str.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }

  function highlight(text, terms) {
    let out = escapeHtml(text);
    terms.forEach((t) => {
      if (t.length < 2) return;
      const re = new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi');
      out = out.replace(re, '<mark>$1</mark>');
    });
    return out;
  }

  async function loadIndex() {
    if (indexData) return indexData;
    const url = searchInput?.dataset.indexUrl || '/index.json';
    try {
      const res = await fetch(url);
      indexData = await res.json();
    } catch (_) {
      indexData = [];
    }
    return indexData;
  }

  function openSearch() {
    if (!modal) return;
    modal.hidden = false;
    document.body.style.overflow = 'hidden';
    loadIndex();
    setTimeout(() => searchInput?.focus(), 20);
  }

  function closeSearch() {
    if (!modal) return;
    modal.hidden = true;
    document.body.style.overflow = '';
    selectedIdx = -1;
  }

  function updateSelection(items) {
    items.forEach((el, i) => el.classList.toggle('is-selected', i === selectedIdx));
    items[selectedIdx]?.scrollIntoView({ block: 'nearest' });
  }

  async function runSearch(query) {
    if (!searchResults) return;
    const q = query.trim().toLowerCase();
    if (!q) {
      searchResults.innerHTML = '<div class="ol-search-empty">Type to search across all OrchidLabs documentation...</div>';
      selectedIdx = -1;
      return;
    }

    const docs = await loadIndex();
    const terms = q.split(/\s+/).filter(Boolean);

    const scored = docs
      .map((doc) => {
        const title = (doc.title || '').toLowerCase();
        const section = (doc.section || '').toLowerCase();
        const desc = (doc.description || '').toLowerCase();
        const body = (doc.content || '').toLowerCase();
        let score = 0;

        for (const t of terms) {
          let matched = false;
          if (title.includes(t)) { score += 12; matched = true; }
          if (section.includes(t)) { score += 6; matched = true; }
          if (desc.includes(t)) { score += 5; matched = true; }
          if (body.includes(t)) { score += 2; matched = true; }
          if (!matched) return null;
        }
        return { doc, score };
      })
      .filter(Boolean)
      .sort((a, b) => b.score - a.score)
      .slice(0, 12);

    if (scored.length === 0) {
      searchResults.innerHTML = `<div class="ol-search-empty">No results found for <strong>${escapeHtml(query)}</strong></div>`;
      selectedIdx = -1;
      return;
    }

    searchResults.innerHTML = scored
      .map(({ doc }, idx) => {
        let snippet = doc.description || '';
        if (!snippet && doc.content) {
          const pos = doc.content.toLowerCase().indexOf(terms[0]);
          const start = Math.max(0, pos - 40);
          snippet = (start > 0 ? '...' : '') + doc.content.slice(start, start + 140) + '...';
        }
        return `
          <a class="ol-search-item${idx === 0 ? ' is-selected' : ''}" href="${escapeHtml(doc.url)}" role="option">
            <div class="ol-search-item-head">
              <span class="ol-search-item-title">${highlight(doc.title, terms)}</span>
              ${doc.section ? `<span class="ol-search-item-section">${escapeHtml(doc.section)}</span>` : ''}
            </div>
            ${snippet ? `<p class="ol-search-item-snippet">${highlight(snippet, terms)}</p>` : ''}
          </a>
        `;
      })
      .join('');
    selectedIdx = 0;
  }

  searchOpen?.addEventListener('click', openSearch);
  searchClose?.addEventListener('click', closeSearch);
  searchBackdrop?.addEventListener('click', closeSearch);
  searchInput?.addEventListener('input', (e) => runSearch(e.target.value));

  document.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      modal?.hidden ? openSearch() : closeSearch();
      return;
    }
    if (e.key === '/' && modal?.hidden && !['INPUT', 'TEXTAREA'].includes(document.activeElement?.tagName)) {
      e.preventDefault();
      openSearch();
      return;
    }
    if (!modal || modal.hidden) return;
    if (e.key === 'Escape') {
      closeSearch();
      return;
    }
    const items = Array.from(searchResults?.querySelectorAll('.ol-search-item') || []);
    if (!items.length) return;
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      selectedIdx = (selectedIdx + 1) % items.length;
      updateSelection(items);
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      selectedIdx = (selectedIdx - 1 + items.length) % items.length;
      updateSelection(items);
    } else if (e.key === 'Enter' && selectedIdx >= 0) {
      e.preventDefault();
      items[selectedIdx]?.click();
    }
  });
})();
