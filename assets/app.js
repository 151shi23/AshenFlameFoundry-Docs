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

  // ── 侧栏折叠状态：记住用户手动展开/收起；带收起动画与「展开全部 / 只看当前」──
  (function () {
    var KEY = 'aff-docs-nav-open';
    var navRoot = document.querySelector('.nav');
    if (!navRoot) return;
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { saved = {}; }
    var navs = navRoot.querySelectorAll('details[data-nav-key]');
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    function persist() {
      try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {}
    }
    function setOpen(d, open, animate) {
      if (d.open === open) return;
      if (animate === false || reduce || open) {
        d.open = open;
        if (open) { d.classList.remove('nav-closing'); }
        return;
      }
      // 收起：先播收起动画，动画结束后再真正 close
      d.classList.add('nav-closing');
      var done = false;
      function finish() {
        if (done) return;
        done = true;
        d.classList.remove('nav-closing');
        d.open = false;
      }
      var body = d.querySelector(':scope > .nav-body');
      if (body) body.addEventListener('animationend', finish, { once: true });
      setTimeout(finish, 190);
    }

    navs.forEach(function (d) {
      var k = d.getAttribute('data-nav-key');
      // 当前页所在的链路：build 时已带 open + has-active，不覆盖
      if (!d.classList.contains('has-active') && typeof saved[k] === 'boolean') {
        d.open = saved[k];
      }
      d.addEventListener('toggle', function () {
        try {
          saved[k] = d.open;
          persist();
        } catch (e) {}
      });
      // 自己接管 summary 的点击：让「收起」也能播动画（原生点击是瞬时的）
      var sum = d.querySelector(':scope > summary');
      if (sum) {
        sum.addEventListener('click', function (ev) {
          if (ev.target.closest && ev.target.closest('a')) return; // 点大分类标题链接照常跳转
          ev.preventDefault();
          setOpen(d, !d.open, true);
          saved[k] = !d.open;
          persist();
        });
      }
    });

    // 工具条：展开全部 / 只看当前
    var btnExpand = navRoot.querySelector('[data-nav-expand]');
    var btnCollapse = navRoot.querySelector('[data-nav-collapse]');
    if (btnExpand) {
      btnExpand.addEventListener('click', function () {
        navs.forEach(function (d) {
          setOpen(d, true, false);
          saved[d.getAttribute('data-nav-key')] = true;
        });
        persist();
      });
    }
    if (btnCollapse) {
      btnCollapse.addEventListener('click', function () {
        navs.forEach(function (d) {
          var keep = d.classList.contains('has-active');
          setOpen(d, keep, false);
          saved[d.getAttribute('data-nav-key')] = keep;
        });
        persist();
      });
    }

    // 当前页滚进侧栏可视区
    var cur = navRoot.querySelector('.nav-link.is-active, .nav-sub-link.is-active');
    if (cur) {
      var sb = document.getElementById('sidebar');
      if (sb && sb.scrollHeight > sb.clientHeight + 40) {
        var r = cur.getBoundingClientRect();
        var s = sb.getBoundingClientRect();
        if (r.top < s.top + 60 || r.bottom > s.bottom - 50) {
          sb.scrollTop += (r.top - s.top) - Math.round(s.height * 0.34);
        }
      }
    }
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

  // ── 404 页：地址线索 → 智能建议 + 页内搜索 ───────────────────────
  (function () {
    var root404 = document.querySelector('.notfound');
    if (!root404) return;
    var input404 = root404.querySelector('[data-nf-search]');
    var resultBox = root404.querySelector('[data-nf-result]');
    var smartBox = root404.querySelector('[data-nf-smart]');
    var nf = window.__NF__ || { merged: {} };
    var idx404 = null;

    function escHtml(t) {
      return String(t).replace(/[&<>"']/g, function (c) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
      });
    }
    function abs(h) {
      if (/^[a-z]+:/i.test(h) || h.charAt(0) === '/') return h;
      return BASE + h;
    }
    function loadIndex(cb) {
      if (idx404) { cb(idx404); return; }
      fetch(abs('search.json')).then(function (r) { return r.json(); })
        .then(function (j) { idx404 = j; cb(j); })
        .catch(function () { idx404 = []; cb([]); });
    }

    // 1) 解析当前地址：/AshenFlameFoundry-Docs/<path> 或 404.html?p=/<path>
    function currentPath() {
      var p = '';
      try { p = new URLSearchParams(location.search).get('p') || ''; } catch (e) {}
      if (!p) {
        var u = location.pathname || '';
        var m = u.match(/\/AshenFlameFoundry-Docs\/(.*)$/);
        p = m ? m[1] : u.replace(/^\//, '');
      }
      try { p = decodeURIComponent(p); } catch (e) {}
      p = p.replace(/^\/+/, '').replace(/index\.html$/, '').replace(/\/+$/, '');
      if (p === '404.html') p = '';
      return p;
    }
    var missing = currentPath();
    var baseName = (missing.split('/').pop() || '').toLowerCase();

    // 2) 旧地址命中 → 提示「已合并 / 已移动」
    function buildSmart() {
      if (!smartBox) return;
      var html = [];
      var key = missing.toLowerCase();
      var hit = nf.merged && nf.merged[key];
      if (!hit && baseName) {
        // 只在末尾不完整时尝试：如 /plugin/faq.html → plugin/faq.html
        Object.keys(nf.merged || {}).some(function (k) {
          if (k.split('/').pop() === baseName) { hit = nf.merged[k]; return true; }
          return false;
        });
      }
      if (hit) {
        html.push('<div class="nf-smart-title">这个地址已经搬家了</div>' +
          '<p>' + escHtml(hit.note || '页面已合并到新位置。') + '</p>' +
          '<a class="nf-smart-link" href="' + escHtml(abs(hit.href)) + '">直达新位置 →</a>');
      }
      if (missing) {
        html.push('<p style="margin-top:' + (html.length ? '10px' : '0') + '">你访问的地址是 <code>' + escHtml(missing) + '</code></p>');
      }
      if (html.length) { smartBox.innerHTML = html.join(''); smartBox.hidden = false; }
    }
    buildSmart();

    // 3) 页内搜索：复用 search.json 的简单打分
    function run404Search() {
      if (!input404 || !resultBox) return;
      var q = input404.value.trim().toLowerCase();
      if (!q) { resultBox.hidden = true; return; }
      loadIndex(function (arr) {
        var terms = q.split(/\s+/).filter(Boolean);
        var hits = arr.map(function (it) {
          var hay = (it.t + ' ' + it.c + ' ' + it.k).toLowerCase();
          var ok = terms.every(function (t) { return hay.indexOf(t) >= 0; });
          if (!ok) return null;
          var score = hay.indexOf(q) >= 0 ? 2 : 1;
          if (it.t.toLowerCase().indexOf(q) >= 0) score += 3;
          if ((it.u || '').toLowerCase().indexOf(q) >= 0) score += 1;
          return { r: it, s: score };
        }).filter(Boolean).sort(function (a, b) { return b.s - a.s; }).slice(0, 8).map(function (x) { return x.r; });
        if (!hits.length) {
          resultBox.innerHTML = '<div class="nf-res-empty">没有找到「' + escHtml(input404.value.trim()) + '」。换个关键词，或从下面常用入口进。</div>';
        } else {
          resultBox.innerHTML = hits.map(function (r) {
            return '<a class="nf-res-item" href="' + escHtml(abs(r.u)) + '"><b>' + escHtml(r.t) + '</b><span>' + escHtml(r.c || '') + '</span></a>';
          }).join('');
        }
        resultBox.hidden = false;
      });
    }
    if (input404) {
      input404.addEventListener('input', run404Search);
      input404.addEventListener('keydown', function (ev) {
        if (ev.key === 'Enter') {
          var first = resultBox && !resultBox.hidden && resultBox.querySelector('a');
          if (first) { ev.preventDefault(); location.href = first.getAttribute('href'); }
        }
        if (ev.key === 'Escape') { input404.value = ''; resultBox.hidden = true; }
      });
    }

    // 4) 没给旧地址、也没搜时，按路径相似度猜一下（只给最像的 3 条）
    if (!missing || nf.merged[missing.toLowerCase()]) return;
    function editDist(a, b) {
      var m = a.length, n = b.length;
      if (!m) return n; if (!n) return m;
      var dp = [];
      for (var i = 0; i <= m; i++) dp[i] = [i];
      for (var j = 0; j <= n; j++) dp[0][j] = j;
      for (var x = 1; x <= m; x++) for (var y = 1; y <= n; y++)
        dp[x][y] = Math.min(dp[x-1][y] + 1, dp[x][y-1] + 1, dp[x-1][y-1] + (a.charAt(x-1) === b.charAt(y-1) ? 0 : 1));
      return dp[m][n];
    }
    loadIndex(function (arr) {
      var segs = missing.split('/').filter(Boolean).map(function (x) { return x.replace(/\.html?$/i, '').toLowerCase(); });
      var tokens = [];
      segs.forEach(function (sg) { sg.split(/[-_]+/).forEach(function (w) { if (w && tokens.indexOf(w) < 0) tokens.push(w); }); });
      if (!tokens.length) return;
      var scored = arr.map(function (it) {
        var title = (it.t || '').toLowerCase();
        var url = (it.u || '').toLowerCase();
        var slug = url.split('/').pop().replace(/\.html?$/i, '');
        var urlSegs = url.replace(/\.html?$/i, '').split('/');
        var hay = (it.t + ' ' + it.c + ' ' + it.k).toLowerCase();
        var sc = 0;
        tokens.forEach(function (t) {
          if (t.length < 2) return;
          if (title.indexOf(t) >= 0) sc += 12;
          if (slug.indexOf(t) >= 0) sc += 10;
          else if (url.indexOf(t) >= 0) sc += 6;
          // 拼写近似：token 与某个路径段只差 1~2 个字符
          if (t.length >= 4) {
            urlSegs.forEach(function (us) {
              if (us.length >= 3 && Math.abs(us.length - t.length) <= 2 && editDist(us, t) <= 2) sc += 8;
            });
            if (title.length >= 3 && editDist(title.slice(0, t.length + 1), t) <= 1) sc += 4;
          }
          if (sc === 0 && hay.indexOf(t) >= 0) sc += 2;
        });
        return { it: it, sc: sc };
      }).filter(function (x) { return x.sc >= 8; })
        .sort(function (a, b) { return b.sc - a.sc; })
        .slice(0, 3);
      if (!scored.length || !smartBox) return;
      var extra = '<div class="nf-smart-title" style="margin-top:' + (smartBox.hidden ? '0' : '12px') + '">你可能是想找</div>' +
        scored.map(function (x) {
          return '<a class="nf-smart-link" style="display:block;margin-top:6px" href="' + escHtml(abs(x.it.u)) + '">' + escHtml(x.it.t) + ' →</a>';
        }).join('');
      smartBox.innerHTML = (smartBox.hidden ? '' : smartBox.innerHTML) + extra;
      smartBox.hidden = false;
    });
  })();

})();
