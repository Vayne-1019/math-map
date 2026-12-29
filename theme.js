/* 全站共用的深淺色切換。放在 <head> 同步載入，畫面出現前就決定顏色，不會閃一下。
   沒按過按鈕就跟著裝置設定；按過就記在這台裝置（localStorage 的 theme），選回和裝置相同時恢復跟著裝置。
   <html data-theme="dark|light"> 一定會寫上實際用的那個，各頁的深色樣式都看它。
   換色後發出 themechange 事件；已經畫好的 JSXGraph 圖在這裡直接換色，不重畫，學生畫的東西不會不見。 */
(function () {
  'use strict';
  var root = document.documentElement, mq = matchMedia('(prefers-color-scheme: dark)'), KEY = 'theme';
  var VARS = ['--fg', '--muted', '--accent', '--line', '--surface', '--bg', '--dA', '--dN', '--dC', '--dG', '--tA', '--tB', '--tC', '--tS'];
  function saved() { try { var v = localStorage.getItem(KEY); return v === 'dark' || v === 'light' ? v : ''; } catch (_) { return ''; } }
  function device() { return mq.matches ? 'dark' : 'light'; }
  function snap() { var s = getComputedStyle(root); return VARS.map(function (v) { return s.getPropertyValue(v).trim().toLowerCase(); }); }
  function recolor(a, z) {
    var map = {}, P = ['strokeColor', 'fillColor', 'highlightStrokeColor', 'highlightFillColor'];
    a.forEach(function (v, i) { if (v && v !== z[i] && !map[v]) map[v] = z[i]; });
    var bs = window.JXG && (JXG.boards || JXG.JSXGraph && JXG.JSXGraph.boards) || {};
    Object.keys(bs).forEach(function (k) {
      var b = bs[k]; if (!b || !b.objects) return;
      Object.keys(b.objects).forEach(function (id) {
        var o = b.objects[id], at = {}, n = 0; if (!o || !o.visProp || !o.setAttribute) return;
        P.forEach(function (p) { var v = o.visProp[p.toLowerCase()]; if (typeof v === 'string' && map[v.toLowerCase()]) { at[p] = map[v.toLowerCase()]; n++; } });
        if (n) try { o.setAttribute(at); } catch (_) {}
      });
      try { b.fullUpdate(); } catch (_) {}
    });
  }
  function apply(first) {
    var t = saved() || device(); if (root.getAttribute('data-theme') === t) return;
    var a = first ? null : snap(); root.setAttribute('data-theme', t); label();
    if (first) return;
    recolor(a, snap()); dispatchEvent(new CustomEvent('themechange', { detail: t }));
  }
  var btn = null;
  var ICON = { dark: '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/>', light: '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.6M12 18.9v2.6M2.5 12h2.6M18.9 12h2.6M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>' };
  function label() {
    if (!btn) return; var to = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark', w = to === 'dark' ? '深色' : '淺色';
    btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' + ICON[to] + '</svg><span>' + w + '</span>';
    btn.setAttribute('aria-label', '切換成' + w + '模式'); btn.title = '切換成' + w + '模式';
  }
  function mount() {
    var host = document.querySelector('.bar-in, header .bar, header'); if (!host) return;
    var st = document.createElement('style');
    st.textContent = '.has-theme{position:relative}.theme-btn{position:absolute;top:8px;right:20px;display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:4px 11px;font:500 .88rem/1 "Noto Sans TC","Microsoft JhengHei",sans-serif;color:inherit;background:none;border:1px solid var(--line,var(--rule));border-radius:8px;cursor:pointer}.theme-btn:hover{border-color:currentColor}.theme-btn svg{display:block;width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}@media print{.theme-btn{display:none}}';
    document.head.appendChild(st);
    btn = document.createElement('button'); btn.type = 'button'; btn.className = 'theme-btn'; label();
    btn.addEventListener('click', function () {
      var to = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      try { if (to === device()) localStorage.removeItem(KEY); else localStorage.setItem(KEY, to); } catch (_) {}
      if ((saved() || device()) === to) apply(); else force(to);
    });
    host.classList.add('has-theme'); host.appendChild(btn);
  }
  function force(t) { var a = snap(); root.setAttribute('data-theme', t); label(); recolor(a, snap()); dispatchEvent(new CustomEvent('themechange', { detail: t })); }  // 不能存設定的瀏覽器：只換這一頁
  apply(true);
  mq.addEventListener('change', function () { apply(); });
  addEventListener('storage', function (e) { if (e.key === KEY || e.key === null) apply(); });
  addEventListener('pageshow', function (e) { if (e.persisted) apply(); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount); else mount();
})();
