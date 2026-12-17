/* 渐进增强：主题切换 / 移动端导航 / 搜索 / 复制 / TOC 高亮。无脚本时内容完整可读。 */
(function () {
  'use strict';
  var root = document.documentElement;
  var KEY = 'aff-docs-theme';

  function applyTheme(t) {
    if (t === 'light' || t === 'dark') root.setAttribute('data-theme', t);
    else root.removeAttribute('data-theme');
    var btn = document.querySelector('[data-theme-toggle]');
    if (btn) {
      var dark = t === 'dark' || (!t && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
      btn.setAttribute('aria-label', dark ? '切换到浅色' : '切换到深色');
      btn.innerHTML = dark
        ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
        : '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>';
    }
  }
  try { applyTheme(localStorage.getItem(KEY)); } catch (e) { applyTheme(null); }

  document.addEventListener('click', function (ev) {
    var t = ev.target.closest && ev.target.closest('[data-theme-toggle]');
    if (t) {
      var cur = root.getAttribute('data-theme');
      var isDark = cur === 'dark' || (!cur && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
      var next = isDark ? 'light' : 'dark';
      try { localStorage.setItem(KEY, next); } catch (e) {}
      applyTheme(next);
      return;
    }
    var nav = ev.target.closest && ev.target.closest('[data-nav-toggle]');
    if (nav) { document.body.classList.toggle('nav-open'); return; }
    if (document.body.classList.contains('nav-open') && !(ev.target.closest && ev.target.closest('.sidebar'))) {
      document.body.classList.remove('nav-open');
    }
  });

  // 复制代码块
  document.querySelectorAll('pre').forEach(function (pre) {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = '复制';
    btn.className = 'copy-btn';
    btn.style.cssText = 'position:absolute;top:8px;right:8px;font:11px/1 inherit;padding:5px 8px;border-radius:6px;border:1px solid var(--border);background:var(--surface);color:var(--text-2);cursor:pointer;opacity:0;transition:opacity .15s';
    pre.style.position = 'relative';
    pre.appendChild(btn);
    pre.addEventListener('mouseenter', function () { btn.style.opacity = '1'; });
    pre.addEventListener('mouseleave', function () { btn.style.opacity = '0'; });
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
  var input = document.querySelector('[data-search]');
  var box = document.querySelector('[data-search-results]');
  var index = null;
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]; }); }
  function render(results, q) {
    if (!results.length) {
      box.innerHTML = '<div class="search-empty">没有找到「' + esc(q) + '」。试试功能名、报错关键词，或看「报错大全」。</div>';
      box.hidden = false;
      return;
    }
    box.innerHTML = results.slice(0, 12).map(function (r) {
      return '<a href="' + r.u + '"><span class="r-cat">' + esc(r.c) + '</span><span class="r-title">' + esc(r.t) + '</span></a>';
    }).join('');
    box.hidden = false;
  }
  function ensureIndex(cb) {
    if (index) { cb(); return; }
    fetch((window.__BASE__ || '') + 'search.json').then(function (r) { return r.json(); }).then(function (j) { index = j; cb(); }).catch(function () { index = []; cb(); });
  }
  if (input && box) {
    input.addEventListener('input', function () {
      var q = input.value.trim().toLowerCase();
      if (!q) { box.hidden = true; return; }
      ensureIndex(function () {
        var terms = q.split(/\s+/).filter(Boolean);
        var res = index.map(function (it) {
          var hay = (it.t + ' ' + it.c + ' ' + it.k).toLowerCase();
          var ok = terms.every(function (t) { return hay.indexOf(t) >= 0; });
          if (!ok) return null;
          var score = hay.indexOf(q) >= 0 ? 2 : 1;
          if (it.t.toLowerCase().indexOf(q) >= 0) score += 2;
          return { r: it, s: score };
        }).filter(Boolean).sort(function (a, b) { return b.s - a.s; }).map(function (x) { return x.r; });
        render(res, input.value.trim());
      });
    });
    input.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') { box.hidden = true; input.blur(); }
    });
    document.addEventListener('click', function (ev) {
      if (!ev.target.closest || !ev.target.closest('.search-wrap')) box.hidden = true;
    });
  }

  // TOC 高亮
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.page-toc a'));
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
    }, { rootMargin: '-80px 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }
})();
