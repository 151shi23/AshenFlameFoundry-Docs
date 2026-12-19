/* 渐进增强：深浅色切换 / 移动端目录 / 搜索 / 复制 / TOC 高亮。无脚本时正文完整可读。 */
(function () {
  'use strict';
  var root = document.documentElement;
  var BASE = window.__BASE__ || '';
  var KEY = 'aff-docs-theme';
  var SUN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  var MOON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>';
  var MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
  var CLOSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';

  function isDarkNow(t) {
    return t === 'dark' || (!t && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
  }
  function applyTheme(t) {
    if (t === 'light' || t === 'dark') root.setAttribute('data-theme', t);
    else root.removeAttribute('data-theme');
    var btn = document.querySelector('[data-theme-toggle]');
    if (btn) {
      var dark = isDarkNow(t);
      btn.setAttribute('aria-label', dark ? '切换到浅色' : '切换到深色');
      btn.innerHTML = dark ? SUN : MOON;
    }
  }
  try { applyTheme(localStorage.getItem(KEY)); } catch (e) { applyTheme(null); }

  var navToggle = document.querySelector('.nav-toggle');
  var searchToggle = document.querySelector('[data-search-toggle]');
  var input = document.querySelector('[data-search]');
  var panel = document.querySelector('[data-search-panel]');

  function setNav(open) {
    if (open) setSearch(false);
    document.body.classList.toggle('nav-open', open);
    if (navToggle) {
      navToggle.innerHTML = open ? CLOSE : MENU;
      navToggle.setAttribute('aria-label', open ? '关闭文档目录' : '打开文档目录');
      navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
  }
  function setSearch(open) {
    if (open) setNav(false);
    document.body.classList.toggle('search-open', open);
    if (open && input) {
      if (panel && input.value.trim()) panel.hidden = false;
      setTimeout(function () { input.focus(); }, 30);
    } else if (!open && panel) {
      panel.hidden = true;
    }
  }

  document.addEventListener('click', function (ev) {
    var el = ev.target;
    if (!el.closest) return;
    if (el.closest('[data-theme-toggle]')) {
      var cur = root.getAttribute('data-theme');
      var next = isDarkNow(cur) ? 'light' : 'dark';
      try { localStorage.setItem(KEY, next); } catch (e) {}
      applyTheme(next);
      return;
    }
    if (el.closest('[data-search-toggle]')) {
      setSearch(!document.body.classList.contains('search-open'));
      return;
    }
    if (el.closest('[data-nav-toggle]')) { setNav(!document.body.classList.contains('nav-open')); return; }
    if (el.closest('.sidebar a')) { setNav(false); return; }
    if (document.body.classList.contains('nav-open') && !el.closest('.sidebar')) setNav(false);
    if (document.body.classList.contains('search-open') && !el.closest('.search')) setSearch(false);
  });

  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') {
      if (document.body.classList.contains('nav-open')) setNav(false);
      if (document.body.classList.contains('search-open')) setSearch(false);
    }
  });

  // 复制代码块
  document.querySelectorAll('pre').forEach(function (pre) {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = '复制';
    btn.className = 'copy-btn';
    pre.style.position = 'relative';
    pre.appendChild(btn);
    btn.addEventListener('click', function () {
      var code = pre.querySelector('code');
      var text = code ? code.innerText : pre.innerText;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          btn.textContent = '已复制';
          setTimeout(function () { btn.textContent = '复制'; }, 1200);
        });
      }
    });
  });

  // 搜索
  var index = null;
  var hits = [];
  var cursor = -1;
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c];
    });
  }
  function hrefOf(u) { return BASE + u; }
  function render(q) {
    if (!hits.length) {
      panel.innerHTML = '<div class="search-empty">没有找到「' + esc(q) + '」。试试功能名、报错关键词或页面标题。</div>';
      panel.hidden = false;
      return;
    }
    panel.innerHTML = hits.map(function (r, i) {
      return '<a href="' + esc(hrefOf(r.u)) + '"' + (i === cursor ? ' class="sel"' : '') + '>' +
        '<span class="r-title">' + esc(r.t) + '</span>' +
        '<span class="r-path">' + esc(r.c || '') + '</span></a>';
    }).join('');
    panel.hidden = false;
  }
  function ensureIndex(cb) {
    if (index) { cb(); return; }
    fetch(BASE + 'search.json').then(function (r) { return r.json(); }).then(function (j) { index = j; cb(); }).catch(function () { index = []; cb(); });
  }
  function runSearch() {
    var q = input.value.trim().toLowerCase();
    cursor = -1;
    if (!q) { panel.hidden = true; return; }
    ensureIndex(function () {
      var terms = q.split(/\s+/).filter(Boolean);
      hits = index.map(function (it) {
        var hay = (it.t + ' ' + it.c + ' ' + it.k).toLowerCase();
        var ok = terms.every(function (t) { return hay.indexOf(t) >= 0; });
        if (!ok) return null;
        var score = hay.indexOf(q) >= 0 ? 2 : 1;
        if (it.t.toLowerCase().indexOf(q) >= 0) score += 3;
        return { r: it, s: score };
      }).filter(Boolean).sort(function (a, b) { return b.s - a.s; }).slice(0, 14).map(function (x) { return x.r; });
      render(input.value.trim());
    });
  }
  if (input && panel) {
    input.addEventListener('input', runSearch);
    input.addEventListener('focus', function () { if (input.value.trim()) runSearch(); });
    input.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') { panel.hidden = true; input.blur(); if (document.body.classList.contains('search-open')) setSearch(false); return; }
      if (panel.hidden || !hits.length) return;
      if (ev.key === 'ArrowDown' || ev.key === 'ArrowUp') {
        ev.preventDefault();
        cursor = (cursor + (ev.key === 'ArrowDown' ? 1 : -1) + hits.length) % hits.length;
        render(input.value.trim());
        var sel = panel.querySelector('a.sel');
        if (sel) sel.scrollIntoView({ block: 'nearest' });
      } else if (ev.key === 'Enter' && cursor >= 0) {
        ev.preventDefault();
        location.href = hrefOf(hits[cursor].u);
      }
    });
    document.addEventListener('click', function (ev) {
      if (!ev.target.closest || (!ev.target.closest('.search') && !ev.target.closest('[data-search-toggle]'))) panel.hidden = true;
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === '/' && !/input|textarea|select/i.test((ev.target.tagName || '')) && !ev.metaKey && !ev.ctrlKey && !ev.altKey) {
        ev.preventDefault();
        input.focus();
      }
      if (ev.key === '/' && document.activeElement !== input) { ev.preventDefault(); input.focus(); }
    });
  }

  // 表格真的横向溢出时才显示「左右滑动」提示
  function markScrollableTables() {
    document.querySelectorAll('.table-wrap').forEach(function (wrap) {
      var table = wrap.querySelector('table');
      wrap.classList.toggle('is-scrollable', !!table && table.scrollWidth > wrap.clientWidth + 2);
    });
  }
  markScrollableTables();
  var tableTimer;
  window.addEventListener('resize', function () {
    clearTimeout(tableTimer);
    tableTimer = setTimeout(markScrollableTables, 120);
  });

  // 表格真的横向溢出时才显示「左右滑动」提示
  function markScrollableTables() {
    document.querySelectorAll('.table-wrap').forEach(function (wrap) {
      var table = wrap.querySelector('table');
      wrap.classList.toggle('is-scrollable', !!table && table.scrollWidth > wrap.clientWidth + 2);
    });
  }
  markScrollableTables();
  var tableTimer;
  window.addEventListener('resize', function () {
    clearTimeout(tableTimer);
    tableTimer = setTimeout(markScrollableTables, 120);
  });

  // TOC 高亮
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    tocLinks.forEach(function (a) {
      var id = decodeURIComponent(a.getAttribute('href').slice(1));
      var el = document.getElementById(id);
      if (el) map[id] = a;
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          tocLinks.forEach(function (a) { a.classList.remove('active'); });
          map[en.target.id].classList.add('active');
        }
      });
    }, { rootMargin: '-72px 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }

  // ── 侧栏折叠状态：记住用户手动展开/收起，当前页链路永远展开 ─────────────
  (function () {
    var KEY = 'aff-docs-nav-open';
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { saved = {}; }
    var navs = document.querySelectorAll('.nav details[data-nav-key]');
    navs.forEach(function (d) {
      var k = d.getAttribute('data-nav-key');
      // 当前页所在的链路：build 时已带 open + has-active，不覆盖
      if (!d.classList.contains('has-active') && typeof saved[k] === 'boolean') {
        d.open = saved[k];
      }
      d.addEventListener('toggle', function () {
        try {
          saved[k] = d.open;
          localStorage.setItem(KEY, JSON.stringify(saved));
        } catch (e) {}
      });
    });
  })();

  // ── 阅读进度条 + 回到顶部 ────────────────────────────────────────
  (function () {
    var bar = document.querySelector('[data-read-progress]');
    var pct = document.querySelector('[data-read-pct]');
    var pctNum = pct ? pct.querySelector('b') : null;
    var topBtn = document.querySelector('[data-to-top]');
    var doc = document.documentElement;
    var ticking = false;
    function measure() {
      ticking = false;
      var y = window.pageYOffset || doc.scrollTop || 0;
      var h = doc.scrollHeight - window.innerHeight;
      var p = h > 0 ? Math.min(1, Math.max(0, y / h)) : 0;
      if (bar) bar.style.transform = 'scaleX(' + p.toFixed(4) + ')';
      if (pct && pctNum) {
        var n = Math.round(p * 100);
        pctNum.textContent = n + '%';
        pct.classList.toggle('is-on', y > 420 && n < 100);
      }
      if (topBtn) topBtn.classList.toggle('is-on', y > 420);
    }
    function onScroll() {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(measure);
      }
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
    measure();
    if (topBtn) {
      topBtn.addEventListener('click', function () {
        var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
        var h1 = document.querySelector('main h1');
        if (h1) { h1.setAttribute('tabindex', '-1'); h1.focus({ preventScroll: true }); }
      });
    }
  })();

})();
