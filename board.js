/* 畫板：工具分組仿動態幾何軟體的做法（手寫／點／線／作圖／圓與曲線／函數／變換／量測／顯示），
   支援滾輪與雙指縮放、拖曳空白處平移；可以把書上的 SVG 附圖匯入成可拖動的圖。
   GeoBoard.mount(container, { svg })  → 回傳 { board, destroy } */
(function () {
  'use strict';
  const CSSV = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  const pal = () => ({ fg: CSSV('--fg') || '#172033', muted: CSSV('--muted') || '#5a6478', accent: CSSV('--accent') || '#2a55b8', warm: CSSV('--dG') || '#c2562b', line: CSSV('--line') || '#d9dee7' });

  const GROUPS = [
    { g: '移動', tools: [['move', '移動', '拖動點；拖空白處可移動畫面，Ctrl＋滾輪或雙指縮放。']] },
    { g: '手寫', tools: [['pen', '筆', '按住滑鼠左鍵寫字；平板可以用觸控筆或手指。'], ['marker', '螢光筆', '按住拖動，畫半透明的粗線。'], ['eraser', '橡皮擦', '按住拖過筆跡，一次擦掉一整筆。'], ['inksel', '選取移動', '框住筆跡或點一筆，再拖動它；按 Delete 刪除，點顏色可以換色。']] },
    { g: '點', tools: [['point', '點', '點一下放一個點；點在線或圓上會黏在上面。'], ['intersect', '交點', '點兩個物件（線、圓）。'], ['midpoint', '中點', '點兩個點。']] },
    { g: '線', tools: [['segment', '線段', '點兩個點。'], ['line', '直線', '點兩個點。'], ['ray', '射線', '先點起點，再點方向上的一點。'], ['polygon', '多邊形', '依序點頂點，最後再點一次第一個頂點。'], ['regpoly', '正多邊形', '點兩個點當作一條邊，再輸入邊數。']] },
    { g: '作圖', tools: [['perp', '垂線', '先點一個點，再點一條線。'], ['parallel', '平行線', '先點一個點，再點一條線。'], ['pbis', '中垂線', '點兩個點。'], ['abis', '角平分線', '依序點三個點，中間那個是頂點。'], ['tangent', '切線', '先點圓外一點，再點圓。']] },
    { g: '圓與曲線', tools: [['circle', '圓：圓心與圓上一點', '先點圓心，再點圓上一點。'], ['circle3', '圓：過三點', '點三個點。'], ['circler', '圓：圓心與半徑', '點圓心，再輸入半徑。'], ['ellipse', '橢圓', '先點兩個焦點，再點橢圓上一點。'], ['parabola', '拋物線', '先點焦點，再點準線。'], ['hyperbola', '雙曲線', '先點兩個焦點，再點雙曲線上一點。'], ['conic', '過五點的圓錐曲線', '點五個點。']] },
    { g: '函數', tools: [['func', '函數圖形', '輸入 x 的式子，例如 x^2-2x、sin(x)、abs(x)。用到 a、b、k 這類字母，會自動出現滑桿。']] },
    { g: '變換', tools: [['reflectL', '對直線鏡射', '先點要鏡射的物件，再點對稱軸。'], ['reflectP', '點對稱', '先點要對稱的物件，再點對稱中心。'], ['rotate', '旋轉', '先點要旋轉的物件，再點旋轉中心，然後輸入角度。'], ['dilate', '位似', '先點物件，再點位似中心，然後輸入倍數。'], ['invert', '反演', '先點要反演的物件，再點反演圓。']] },
    { g: '量測', tools: [['dist', '距離', '點兩個點。'], ['angle', '角度', '依序點三個點，中間那個是頂點。'], ['area', '面積', '點多邊形或圓的內部。']] },
    { g: '顯示', tools: [['text', '文字', '點一下要放文字的位置。'], ['del', '刪除', '點物件刪掉它，靠它做出來的物件會一起刪掉。'], ['hide', '隱藏', '點物件把它藏起來；「物件」清單裡可以再打開。'], ['label', '名稱', '點物件切換顯示名稱。']] },
  ];
  const TOOL = {}; GROUPS.forEach(g => g.tools.forEach(([k, n, h]) => { TOOL[k] = { name: n, hint: h, group: g.g }; }));

  const INK = ['pen', 'marker', 'eraser', 'inksel'];

  /* 函數式解析：只認數字、變數、四則、次方、絕對值與常用函數，不執行任意程式碼 */
  const FN = { sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan, sqrt: Math.sqrt, abs: Math.abs, ln: Math.log, log: Math.log10, exp: Math.exp, floor: Math.floor, ceil: Math.ceil };
  function parseFn(src) {
    const t = src.replace(/^\s*(y|f\(x\))\s*=/, '').replace(/[−–]/g, '-').replace(/[×·]/g, '*').replace(/÷/g, '/').replace(/²/g, '^2').replace(/³/g, '^3').replace(/π/g, 'pi').replace(/√/g, 'sqrt');
    const tk = t.match(/\d+\.?\d*|\.\d+|[a-z]+|[-+*/^()|]|\S/gi) || [], vars = new Set(); let i = 0, bar = 0;
    // 連在一起的字母拆成函數名或單一變數：xsin → x、sin
    for (let k = 0; k < tk.length; k++) if (/^[a-z]{2,}$/i.test(tk[k]) && !FN[tk[k]] && tk[k] !== 'pi') { const m = tk[k].match(/^(asin|acos|atan|sin|cos|tan|sqrt|abs|ln|log|exp|floor|ceil|pi|[a-z])(.*)$/i); tk.splice(k, 1, m[1], m[2]); }
    if (/[a-z]{4,}/i.test(t.replace(/asin|acos|atan|sin|cos|tan|sqrt|abs|ln|log|exp|floor|ceil|pi/gi, ' '))) throw new Error('看不懂這個式子');
    const fail = () => { throw new Error('看不懂這個式子'); };
    const starts = () => i < tk.length && (/^[\d.a-z(]/i.test(tk[i]) || (tk[i] === '|' && !bar));
    const sum = () => { let a = prod(); while (tk[i] === '+' || tk[i] === '-') { const o = tk[i++], l = a, q = prod(); a = o === '+' ? v => l(v) + q(v) : v => l(v) - q(v); } return a; };
    const prod = () => { let a = neg(); for (;;) { const o = tk[i]; if (o === '*' || o === '/') { i++; const l = a, q = neg(); a = o === '*' ? v => l(v) * q(v) : v => l(v) / q(v); } else if (starts()) { const l = a, q = pow(); a = v => l(v) * q(v); } else return a; } };
    const neg = () => { if (tk[i] === '-') { i++; const q = neg(); return v => -q(v); } if (tk[i] === '+') { i++; return neg(); } return pow(); };
    const pow = () => { const a = atom(); if (tk[i] === '^') { i++; const q = neg(); return v => Math.pow(a(v), q(v)); } return a; };
    const group = () => { if (tk[i++] !== '(') fail(); const sv = bar; bar = 0; const q = sum(); bar = sv; if (tk[i++] !== ')') fail(); return q; };
    const atom = () => {
      const x = tk[i];
      if (x === undefined) fail();
      if (x === '(') return group();
      if (x === '|') { i++; bar++; const q = sum(); bar--; if (tk[i++] !== '|') fail(); return v => Math.abs(q(v)); }
      i++;
      if (/^[\d.]/.test(x)) { const n = parseFloat(x); return () => n; }
      if (FN[x]) { const f = FN[x]; if (tk[i] === '^') { i++; const n = atom(), q = tk[i] === '(' ? group() : atom(); return v => Math.pow(f(q(v)), n(v)); } const q = tk[i] === '(' ? group() : pow(); return v => f(q(v)); }
      if (x === 'pi') return () => Math.PI;
      if (x === 'e') return () => Math.E;
      if (/^[a-z]$/i.test(x)) { if (x !== 'x') vars.add(x); return v => v[x]; }
      return fail();
    };
    const f = sum(); if (i < tk.length) fail();
    return { f, vars: [...vars], text: t.trim() };
  }

  let uid = 0;
  function mount(host, opt) {
    opt = opt || {};
    const c = pal();
    host.classList.add('gb');
    host.innerHTML = `
      <div class="gb-groups" role="tablist">${GROUPS.map((g, i) => `<button type="button" role="tab" data-g="${i}"${i === 0 ? ' class="on"' : ''}>${g.g}</button>`).join('')}</div>
      <div class="gb-tools"></div>
      <div class="gb-opt" hidden></div>
      <div class="gb-status" aria-live="polite"></div>
      <div class="gb-stage"><div class="gb-box"></div>
        <div class="gb-view"><button type="button" data-v="in" title="放大">＋</button><button type="button" data-v="out" title="縮小">－</button><button type="button" data-v="fit" title="回到原本的範圍">⤢</button></div></div>
      <div class="gb-foot"><button type="button" data-a="undo">復原</button><button type="button" data-a="redo">重做</button><button type="button" data-a="clear">清除</button><button type="button" data-a="list" aria-expanded="false">物件</button><button type="button" data-a="axes" aria-pressed="false">座標軸</button><button type="button" data-a="grid" aria-pressed="false">格線</button><button type="button" data-a="png">存成圖片</button></div>
      <div class="gb-list" hidden></div>`;
    const $ = s => host.querySelector(s);
    const box = $('.gb-box'); box.id = 'gbx' + (++uid);
    const geo = opt.geo || null;
    const spec = !geo && opt.svg ? parseSVG(opt.svg) : null;
    const gh = geo ? geo.vb[3] * 10 / geo.vb[2] / 2 : 0;
    const bbox0 = geo ? [-5.8, gh + 0.8, 5.8, -gh - 0.8] : spec ? spec.bbox : [-6, 4.5, 6, -4.5];
    const b = JXG.JSXGraph.initBoard(box.id, {
      boundingbox: bbox0, keepaspectratio: true, axis: false, showCopyright: false, showNavigation: false,
      pan: { enabled: true, needShift: false, needTwoFingers: false },
      zoom: { enabled: true, wheel: false, needShift: false, pinch: true, min: 0.05, max: 40, factorX: 1.15, factorY: 1.15 },
    });
    const fit = () => b.setBoundingBox(bbox0, true);
    /* 滾輪只在按住 Ctrl（Mac 為 ⌘）時縮放畫板，以游標為中心；沒按就照常捲動頁面。
       觸控板雙指縮放在瀏覽器裡也會以 ctrlKey 送出，一併由這裡處理。 */
    box.addEventListener('wheel', e => {
      if (!(e.ctrlKey || e.metaKey)) return;
      e.preventDefault();
      const r = box.getBoundingClientRect();
      const u = new JXG.Coords(JXG.COORDS_BY_SCREEN, [e.clientX - r.left, e.clientY - r.top], b).usrCoords;
      if (e.deltaY < 0) b.zoomIn(u[1], u[2]); else if (e.deltaY > 0) b.zoomOut(u[1], u[2]);
    }, { passive: false });
    let ro = null;
    let lastW = 0, lastH = 0;
    const resize = () => { const w = box.clientWidth, h = box.clientHeight; if (w < 20 || h < 20 || (Math.abs(w - lastW) < 2 && Math.abs(h - lastH) < 2)) return; lastW = w; lastH = h; try { b.resizeContainer(w, h, true, true); fit(); } catch (_) {} };
    if (window.ResizeObserver) { ro = new ResizeObserver(resize); ro.observe(box); }
    requestAnimationFrame(resize);

    let mode = 'move', picks = [], hist = [], redo = [], letter = 0;
    const used = new Set();
    const nextName = () => { const s = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; for (;;) { const n = s[letter % 26] + (letter >= 26 ? Math.floor(letter / 26) : ''); letter++; if (!used.has(n)) { used.add(n); return n; } } };
    const PT = (name, col) => ({ name, size: 3.5, strokeColor: col || c.fg, fillColor: col || c.fg, label: { strokeColor: col || c.fg, fontSize: 15, cssStyle: 'font-style:italic;font-family:"Times New Roman",serif' } });
    const newPoint = (xy, on, name) => { const n = name || nextName(); used.add(n); return on ? b.create('glider', [xy[0], xy[1], on], PT(n)) : b.create('point', xy, PT(n)); };
    const LINE = { strokeColor: c.fg, strokeWidth: 2, highlightStrokeColor: c.accent };
    const DERIVED = { strokeColor: c.accent, strokeWidth: 1.6, highlightStrokeColor: c.accent };
    const helper = (fx, fy) => { const o = b.create('point', [fx, fy], { visible: false, withLabel: false, name: '' }); o.gbHelper = true; return o; };

    const status = $('.gb-status');
    const setStatus = (extra) => { const t = TOOL[mode]; status.textContent = (extra || t.hint) + (picks.length ? `（已選 ${picks.length} 個）` : ''); };
    const showTools = gi => {
      host.querySelectorAll('.gb-groups button').forEach(x => x.classList.toggle('on', +x.dataset.g === gi));
      $('.gb-tools').innerHTML = GROUPS[gi].tools.map(([k, n]) => `<button type="button" data-m="${k}"${k === mode ? ' class="on"' : ''}>${n}</button>`).join('');
    };
    const setMode = m => { mode = m; picks = []; select([]); options(); box.classList.toggle('ink', INK.includes(m)); host.querySelectorAll('.gb-tools button').forEach(x => x.classList.toggle('on', x.dataset.m === m)); setStatus(); };

    const isPt = o => o.elementClass === JXG.OBJECT_CLASS_POINT;
    const isLine = o => o.elementClass === JXG.OBJECT_CLASS_LINE;
    const isCirc = o => o.elementClass === JXG.OBJECT_CLASS_CIRCLE;
    const isCurve = o => o.elementClass === JXG.OBJECT_CLASS_CURVE && o.type !== JXG.OBJECT_TYPE_ANGLE && !o.gbInk;
    const visible = o => o.visPropCalc && o.visPropCalc.visible;
    const hit = (pos, test) => { const os = Object.values(b.objects).filter(o => test(o) && visible(o) && o.hasPoint && o.hasPoint(pos[0], pos[1])); return os.find(isPt) || os[0]; };
    const push = h => { hist.push(h); redo = []; };
    const commit = els => { push(els.filter(Boolean)); picks = []; setStatus(); refreshList(); };
    const ask = (q, d) => { const v = window.prompt(q, d); if (v === null) return null; const x = parseFloat(String(v).replace('°', '')); return isFinite(x) ? x : null; };

    /* 復原、重做：物件只是藏起來，重做時再顯示；移動類的動作自己帶 undo／redo */
    const parts = o => [o].concat(o.borders || []);
    const gone = os => { const was = []; os.forEach(o => parts(o).forEach(q => { was.push([q, q.visProp.visible]); q.setAttribute({ visible: false }); q.gbGone = true; })); return () => { was.forEach(([q, v]) => { q.gbGone = false; q.setAttribute({ visible: v }); }); b.update(); }; };
    const undo1 = () => { const h = hist.pop(); if (!h) return; select([]); if (Array.isArray(h)) h.back = gone(h); else h.undo(); redo.push(h); picks = []; b.update(); setStatus(); refreshList(); };
    const redo1 = () => { const h = redo.pop(); if (!h) return; select([]); if (Array.isArray(h)) h.back(); else h.redo(); hist.push(h); picks = []; b.update(); setStatus(); refreshList(); };
    const erase = os => { let back = gone(os); push({ undo: () => back(), redo: () => { back = gone(os); } }); refreshList(); };
    const withChildren = o => { const S = new Set(), go = q => { if (S.has(q) || q.elType === 'label') return; S.add(q); Object.values(q.childElements || {}).forEach(go); }; go(o); return [...S]; };

    /* 手寫：書寫時先畫在最上層的 SVG，放開後變成畫板上的曲線，會跟著縮放和平移 */
    const NS = 'http://www.w3.org/2000/svg', ink = document.createElementNS(NS, 'svg'); ink.setAttribute('class', 'gb-ink'); box.parentNode.appendChild(ink);
    const COLORS = [['深色', c.fg], ['藍', c.accent], ['紅', '#c8322f'], ['綠', '#1f8a4c'], ['橘', '#e08a00']];
    let color = c.fg, width = 3, sel = [], cur = null, penSeen = false;
    const at = e => { const q = box.getBoundingClientRect(); return [e.clientX - q.left, e.clientY - q.top]; };
    const toU = q => new JXG.Coords(JXG.COORDS_BY_SCREEN, q, b).usrCoords.slice(1);
    const toS = (x, y) => new JXG.Coords(JXG.COORDS_BY_USER, [x, y], b).scrCoords.slice(1);
    const strokes = () => hist.filter(Array.isArray).flat().filter(o => o && o.gbInk && !o.gbGone);
    const scr = o => o.dataX.map((x, i) => toS(x, o.dataY[i]));
    const segD = (q, a, z) => { const dx = z[0] - a[0], dy = z[1] - a[1], t = Math.max(0, Math.min(1, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(q[0] - a[0] - t * dx, q[1] - a[1] - t * dy); };
    const near = (o, q, tol) => { const P = scr(o); return P.some((a, i) => segD(q, a, P[Math.min(i + 1, P.length - 1)]) <= tol + o.visProp.strokewidth / 2); };
    const addStroke = (P, st) => {
      const Q = P.map((p, i) => i && i < P.length - 1 ? [(P[i - 1][0] + 2 * p[0] + P[i + 1][0]) / 4, (P[i - 1][1] + 2 * p[1] + P[i + 1][1]) / 4] : p); if (Q.length === 1) Q.push([Q[0][0] + 0.5, Q[0][1]]);
      const U = Q.map(toU), o = b.create('curve', [U.map(u => u[0]), U.map(u => u[1])], { strokeColor: st.color, strokeWidth: st.width, strokeOpacity: st.op, lineCap: 'round', fixed: true, highlight: false, withLabel: false, name: '', layer: st.op < 1 ? 1 : 8 });
      o.gbInk = true; o.hasPoint = () => false; commit([o]);
    };
    const shift = (os, dx, dy) => { os.forEach(o => { o.dataX = o.dataX.map(x => x + dx); o.dataY = o.dataY.map(y => y + dy); }); b.fullUpdate(); };
    const drawSel = () => { ink.innerHTML = ''; if (!sel.length) return; const P = sel.flatMap(scr), X = P.map(p => p[0]), Y = P.map(p => p[1]), x = Math.min(...X) - 8, y = Math.min(...Y) - 8; ink.innerHTML = `<rect x="${x}" y="${y}" width="${Math.max(...X) + 8 - x}" height="${Math.max(...Y) + 8 - y}" rx="4" fill="none" stroke="${c.accent}" stroke-dasharray="5 4"/>`; };
    function select(os) { sel = os; drawSel(); }
    const inSel = q => { const e = ink.querySelector('rect'); if (!sel.length || !e) return false; const [x, y, w, h] = ['x', 'y', 'width', 'height'].map(k => +e.getAttribute(k)); return q[0] >= x && q[0] <= x + w && q[1] >= y && q[1] <= y + h; };
    const delSel = () => { if (!sel.length) return; const os = sel; select([]); erase(os); };
    const stop = e => { e.preventDefault(); e.stopImmediatePropagation(); };
    const inkDown = e => {
      if (!INK.includes(mode) || e.button > 0) return;
      if (e.pointerType === 'pen') penSeen = true;
      if (e.pointerType === 'touch' && penSeen) return;   // 用過觸控筆之後，手指改成平移畫面，手掌碰到也不會畫線
      stop(e); box.focus({ preventScroll: true }); if (cur) return;
      const q = at(e); cur = { id: e.pointerId, P: [q], mode };
      try { box.setPointerCapture(e.pointerId); } catch (_) {}
      if (mode === 'pen' || mode === 'marker') { cur.st = mode === 'pen' ? { color, width, op: 1 } : { color: color === c.fg ? '#f2c200' : color, width: width * 5, op: 0.35 }; ink.innerHTML = `<polyline fill="none" stroke="${cur.st.color}" stroke-width="${cur.st.width}" stroke-opacity="${cur.st.op}" stroke-linecap="round" stroke-linejoin="round" points="${q}"/>`; }
      else if (mode === 'eraser') { cur.hit = []; wipe(q); }
      else { if (!inSel(q)) select(strokes().filter(o => near(o, q, 7)).slice(-1)); cur.drag = sel.length > 0; cur.last = toU(q); cur.sum = [0, 0]; }
    };
    const wipe = q => strokes().filter(o => !cur.hit.includes(o) && near(o, q, 8)).forEach(o => { cur.hit.push(o); o.setAttribute({ visible: false }); });
    const inkMove = e => {
      if (!cur || e.pointerId !== cur.id) return; stop(e);
      const ev = e.getCoalescedEvents ? e.getCoalescedEvents() : [], q = at(e);
      if (cur.st) { (ev.length ? ev : [e]).map(at).forEach(p => { const l = cur.P[cur.P.length - 1]; if (Math.hypot(p[0] - l[0], p[1] - l[1]) > 1.2) cur.P.push(p); }); ink.firstChild.setAttribute('points', cur.P.join(' ')); }
      else if (cur.mode === 'eraser') { const l = cur.P[0], n = Math.ceil(Math.hypot(q[0] - l[0], q[1] - l[1]) / 6) || 1; for (let i = 1; i <= n; i++) wipe([l[0] + (q[0] - l[0]) * i / n, l[1] + (q[1] - l[1]) * i / n]); cur.P[0] = q; }
      else if (cur.drag) { const u = toU(q), dx = u[0] - cur.last[0], dy = u[1] - cur.last[1]; cur.last = u; cur.sum[0] += dx; cur.sum[1] += dy; shift(sel, dx, dy); drawSel(); }
      else { const [a, z] = [cur.P[0], q]; cur.box = [Math.min(a[0], z[0]), Math.min(a[1], z[1]), Math.max(a[0], z[0]), Math.max(a[1], z[1])]; const k = cur.box; ink.innerHTML = `<rect x="${k[0]}" y="${k[1]}" width="${k[2] - k[0]}" height="${k[3] - k[1]}" fill="${c.accent}" fill-opacity=".08" stroke="${c.accent}"/>`; }
    };
    const inkUp = e => {
      if (!cur || e.pointerId !== cur.id) return; stop(e); const k = cur; cur = null;
      if (k.st) { ink.innerHTML = ''; addStroke(k.P, k.st); }
      else if (k.mode === 'eraser') { if (k.hit.length) { k.hit.forEach(o => o.setAttribute({ visible: true })); erase(k.hit); } }
      else if (k.drag) { const os = sel.slice(), [dx, dy] = k.sum; if (dx || dy) push({ undo: () => shift(os, -dx, -dy), redo: () => shift(os, dx, dy) }); }
      else { const g = k.box; select(g ? strokes().filter(o => scr(o).some(p => p[0] >= g[0] && p[0] <= g[2] && p[1] >= g[1] && p[1] <= g[3])) : []); }
    };
    box.tabIndex = 0;
    box.addEventListener('pointerdown', inkDown, true); box.addEventListener('pointermove', inkMove, true); box.addEventListener('pointerup', inkUp, true); box.addEventListener('pointercancel', inkUp, true);
    b.on('boundingbox', drawSel);
    host.addEventListener('keydown', e => {
      if (/^(INPUT|TEXTAREA)$/.test(e.target.tagName)) return;
      const z = (e.ctrlKey || e.metaKey) && e.key.toLowerCase();
      if ((e.key === 'Delete' || e.key === 'Backspace') && sel.length) { e.preventDefault(); delSel(); }
      else if (z === 'z') { e.preventDefault(); if (e.shiftKey) redo1(); else undo1(); } else if (z === 'y') { e.preventDefault(); redo1(); }
    });

    /* 拖動點或圖形也能復原 */
    let before = null;
    const freePts = () => Object.values(b.objects).filter(o => isPt(o) && !o.gbHelper && !o.gbGone && (o.isDraggable || o.type === JXG.OBJECT_TYPE_GLIDER)).map(o => [o, o.X(), o.Y()]);
    const place = L => { L.forEach(([o, x, y]) => o.setPosition(JXG.COORDS_BY_USER, [x, y])); b.update(); };
    b.on('down', () => { before = mode === 'move' ? freePts() : null; });
    b.on('up', () => { if (!before) return; const a = before.filter(([o, x, y]) => Math.hypot(o.X() - x, o.Y() - y) > 1e-6), z = a.map(([o]) => [o, o.X(), o.Y()]); before = null; if (a.length) push({ undo: () => place(a), redo: () => place(z) }); });

    /* 目前工具的選項：手寫的顏色粗細、函數輸入 */
    const params = {};
    const optEl = $('.gb-opt');
    function options() {
      const draw = INK.includes(mode) && mode !== 'eraser'; optEl.hidden = !(draw || mode === 'func');
      if (draw) optEl.innerHTML = COLORS.map(([n, v]) => `<button type="button" class="sw${v === color ? ' on' : ''}" data-c="${v}" style="--sw:${v}" title="${n}" aria-label="${n}"></button>`).join('') + (mode === 'inksel' ? '<button type="button" data-a="delsel">刪除選取的筆跡</button>' : '<span class="sep"></span>' + [['細', 2], ['中', 3], ['粗', 6]].map(([n, v]) => `<button type="button" data-w="${v}"${v === width ? ' class="on"' : ''}>${n}</button>`).join(''));
      if (mode === 'func') optEl.innerHTML = '<label>y = <input type="text" class="gb-fx" autocomplete="off" spellcheck="false" placeholder="a x^2 + b"></label><button type="button" data-a="fx">畫出來</button>';
    }
    const toggles = {};
    const toggle = (k, on) => {
      const T = toggles[k] || (toggles[k] = { on: false }); T.on = on === undefined ? !T.on : on;
      if (T.on && !T.el) T.el = k === 'grid' ? [b.create('grid', [], { strokeColor: c.line, strokeOpacity: 0.55 })] : [[1, 0], [0, 1]].map(d => b.create('axis', [[0, 0], d], { strokeColor: c.muted, highlight: false, ticks: { strokeColor: c.muted, label: { strokeColor: c.muted, fontSize: 12 }, majorHeight: 8, minorTicks: 0 } }));
      (T.el || []).forEach(o => { o.gbHelper = true; o.setAttribute({ visible: T.on }); });
      $(`[data-a="${k}"]`).setAttribute('aria-pressed', T.on); b.update();
    };
    const addFn = () => {
      const inp = optEl.querySelector('.gb-fx'), src = inp.value.trim(); if (!src) return inp.focus();
      let p; try { p = parseFn(src); } catch (_) { return setStatus('看不懂這個式子。次方寫 x^2，根號寫 sqrt(x)，絕對值寫 abs(x)。'); }
      const made = [], bb = b.getBoundingBox(), W = bb[2] - bb[0], H = bb[1] - bb[3];
      p.vars.forEach(n => { if (params[n] && !params[n].gbGone) return; const k = Object.values(params).filter(o => !o.gbGone).length, y = bb[3] + H * (0.07 + 0.075 * k), x = bb[0] + W * 0.05; const o = b.create('slider', [[x, y], [x + W * 0.25, y], [-5, 1, 5]], { name: n, snapWidth: 0.1, size: 5, strokeColor: c.accent, fillColor: c.accent, baseline: { strokeColor: c.muted }, highline: { strokeColor: c.accent }, ticks: { visible: false }, label: { strokeColor: c.fg, fontSize: 14 } }); params[n] = o; made.push(o, o.baseline, o.highline); [o.baseline, o.highline].forEach(q => { q.gbHelper = true; }); });
      const S = Object.assign({}, params), scope = { x: 0 }, col = [c.accent, c.warm, '#1f8a4c', '#7b3fb5'][hist.filter(h => Array.isArray(h) && h.some(o => o.gbName)).length % 4];
      const g = b.create('functiongraph', [x => { scope.x = x; p.vars.forEach(n => { scope[n] = S[n].Value(); }); return p.f(scope); }], { strokeColor: col, strokeWidth: 2.4, highlightStrokeColor: col });
      g.gbName = 'y = ' + p.text; commit(made.concat([g])); toggle('axes', true); inp.value = ''; setStatus(`已畫出 y = ${p.text}` + (p.vars.length ? '，拖動滑桿可以改變數值。' : '。'));
    };
    optEl.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('.gb-fx')) { e.preventDefault(); addFn(); } });
    const savePNG = () => {
      const svg = box.querySelector('svg'), w = box.clientWidth, h = box.clientHeight, cp = svg.cloneNode(true); cp.setAttribute('xmlns', NS); cp.setAttribute('width', w); cp.setAttribute('height', h);
      const im = new Image(); im.onload = () => {
        const cv = document.createElement('canvas'); cv.width = w * 2; cv.height = h * 2; const x = cv.getContext('2d'); x.scale(2, 2); x.fillStyle = CSSV('--surface') || '#fff'; x.fillRect(0, 0, w, h); x.drawImage(im, 0, 0, w, h);
        const o = box.getBoundingClientRect(); x.textBaseline = 'middle';
        box.querySelectorAll('.JXGtext').forEach(t => { const st = getComputedStyle(t), q = t.getBoundingClientRect(); if (st.display === 'none' || st.visibility === 'hidden' || !q.width) return; x.font = `${st.fontStyle} ${st.fontSize} ${st.fontFamily}`; x.fillStyle = st.color; x.fillText(t.textContent, q.left - o.left, q.top - o.top + q.height / 2); });
        const a = document.createElement('a'); a.download = '畫板.png'; a.href = cv.toDataURL('image/png'); a.click();
      }; im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(cp));
    };

    /* 變換：把點映到點；線、圓、多邊形用它們的定義點去映 */
    const mapPoint = (p, f, col) => { const q = () => f(p.X(), p.Y()); const o = b.create('point', [() => q()[0], () => q()[1]], PT(nextName() , col || c.warm)); o.setAttribute({ name: (p.name || '') ? p.name + '′' : o.name }); return o; };
    const definingPoints = o => {
      if (isPt(o)) return [o];
      if (isLine(o)) return [o.point1, o.point2];
      if (isCirc(o)) { const p2 = helper(() => o.center.X() + o.Radius(), () => o.center.Y()); return [o.center, p2]; }
      if (o.type === JXG.OBJECT_TYPE_POLYGON) return o.vertices.slice(0, -1);
      return null;
    };
    const transform = (o, f) => {
      const src = definingPoints(o); if (!src) return [];
      const imgs = src.map(p => mapPoint(p, f));
      if (isPt(o)) return imgs;
      if (isLine(o)) { const st = o.visProp; return imgs.concat(b.create('line', imgs, { strokeColor: c.warm, strokeWidth: 2, straightFirst: st.straightfirst, straightLast: st.straightlast })); }
      if (isCirc(o)) { imgs[1].setAttribute({ visible: false }); return imgs.concat(b.create('circle', imgs, { strokeColor: c.warm, strokeWidth: 2 })); }
      return imgs.concat(b.create('polygon', imgs, { fillColor: c.warm, fillOpacity: 0.12, borders: { strokeColor: c.warm, strokeWidth: 2 } }));
    };
    const reflectLineF = l => (x, y) => { const x1 = l.point1.X(), y1 = l.point1.Y(), dx = l.point2.X() - x1, dy = l.point2.Y() - y1, t = ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy || 1); const fx = x1 + t * dx, fy = y1 + t * dy; return [2 * fx - x, 2 * fy - y]; };
    const reflectPtF = cp => (x, y) => [2 * cp.X() - x, 2 * cp.Y() - y];
    const rotateF = (cp, deg) => { const a = deg * Math.PI / 180, cs = Math.cos(a), sn = Math.sin(a); return (x, y) => { const dx = x - cp.X(), dy = y - cp.Y(); return [cp.X() + cs * dx - sn * dy, cp.Y() + sn * dx + cs * dy]; }; };
    const dilateF = (cp, k) => (x, y) => [cp.X() + k * (x - cp.X()), cp.Y() + k * (y - cp.Y())];
    const invF = circ => (x, y) => { const ox = circ.center.X(), oy = circ.center.Y(), r2 = circ.Radius() ** 2, dx = x - ox, dy = y - oy, d2 = dx * dx + dy * dy || 1e-12; return [ox + r2 * dx / d2, oy + r2 * dy / d2]; };
    /* 反演：點直接算；線、圓、線段用參數曲線，經過反演中心時自動變成直線或圓 */
    const invert = (o, circ) => {
      const f = invF(circ);
      if (isPt(o)) return [mapPoint(o, f)];
      let X, Y, a, z;
      if (isCirc(o)) { X = t => o.center.X() + o.Radius() * Math.cos(t); Y = t => o.center.Y() + o.Radius() * Math.sin(t); a = 0; z = 2 * Math.PI; }
      else if (isLine(o)) {
        const seg = !o.visProp.straightfirst && !o.visProp.straightlast;
        const P = t => { const s = seg ? t : Math.tan(t); return [o.point1.X() + s * (o.point2.X() - o.point1.X()), o.point1.Y() + s * (o.point2.Y() - o.point1.Y())]; };
        X = t => P(t)[0]; Y = t => P(t)[1]; a = seg ? 0 : -Math.PI / 2 + 1e-4; z = seg ? 1 : Math.PI / 2 - 1e-4;
      } else return [];
      return [b.create('curve', [t => f(X(t), Y(t))[0], t => f(X(t), Y(t))[1], a, z], { strokeColor: c.warm, strokeWidth: 2, numberPointsHigh: 1600 })];
    };

    const NEED = { segment: 2, line: 2, ray: 2, circle: 2, circle3: 3, midpoint: 2, dist: 2, angle: 3, pbis: 2, abis: 3, regpoly: 2, ellipse: 3, hyperbola: 3, conic: 5 };
    b.on('down', e => {
      if (mode === 'move' || mode === 'func' || INK.includes(mode)) return;
      const pos = b.getMousePosition(e), uc = new JXG.Coords(JXG.COORDS_BY_SCREEN, pos, b).usrCoords.slice(1);
      const curveOrLine = o => isLine(o) || isCirc(o) || isCurve(o);
      const anyObj = o => isPt(o) || curveOrLine(o) || o.type === JXG.OBJECT_TYPE_POLYGON;

      if (mode === 'hide' || mode === 'label') {
        const o = hit(pos, anyObj); if (!o) return;
        if (mode === 'hide') o.setAttribute({ visible: false }); else o.setAttribute({ withLabel: !o.visProp.withlabel });
        refreshList(); return;
      }
      if (mode === 'del') { const o = hit(pos, q => anyObj(q) || q.elementClass === JXG.OBJECT_CLASS_TEXT); if (o) erase(withChildren(o)); return; }
      if (mode === 'text') { const v = window.prompt('要寫的文字', ''); if (!v) return; const o = b.create('text', [uc[0], uc[1], v.replace(/&/g, '&amp;').replace(/</g, '&lt;')], { parse: false, fontSize: 18, strokeColor: c.fg, anchorY: 'middle' }); return commit([o]); }
      if (mode === 'area') {
        const inside = o => { const V = o.vertices.slice(0, -1); let w = false; for (let i = 0, j = V.length - 1; i < V.length; j = i++) if ((V[i].Y() > uc[1]) !== (V[j].Y() > uc[1]) && uc[0] < (V[j].X() - V[i].X()) * (uc[1] - V[i].Y()) / (V[j].Y() - V[i].Y()) + V[i].X()) w = !w; return w; };
        const all = Object.values(b.objects).filter(o => visible(o) && !o.gbGone && (o.type === JXG.OBJECT_TYPE_POLYGON ? inside(o) : isCirc(o) && Math.hypot(uc[0] - o.center.X(), uc[1] - o.center.Y()) < o.Radius())).sort((x, y) => x.Area() - y.Area());
        const o = all[0]; if (!o) return setStatus('這裡不在多邊形或圓的內部。三條線段圍成的三角形，要先用「多邊形」連過頂點。');
        const V = o.vertices && o.vertices.slice(0, -1), m = f => V.reduce((q, p) => q + p[f](), 0) / V.length;
        return commit([b.create('text', [() => V ? m('X') : o.center.X(), () => V ? m('Y') : o.center.Y() - o.Radius() / 3, () => '面積 ' + o.Area().toFixed(2)], { strokeColor: c.accent, fontSize: 14, anchorX: 'middle', anchorY: 'middle' })]);
      }
      if (mode === 'intersect') {
        const o = hit(pos, curveOrLine); if (!o || picks.includes(o)) return;
        picks.push(o); if (picks.length < 2) return setStatus();
        const two = picks.some(x => !isLine(x));
        const io = i => b.create('intersection', [picks[0], picks[1], i], PT(nextName(), c.warm));
        return commit(two ? [io(0), io(1)] : [io(0)]);
      }
      if (['parabola', 'perp', 'parallel', 'tangent', 'reflectL', 'reflectP', 'rotate', 'dilate', 'invert'].includes(mode)) {
        const first = picks.length === 0;
        let o;
        if (mode === 'perp' || mode === 'parallel' || mode === 'tangent' || mode === 'parabola') o = first ? (hit(pos, isPt) || newPoint(uc, hit(pos, curveOrLine))) : hit(pos, mode === 'tangent' ? isCirc : isLine);
        else if (first) o = hit(pos, anyObj);
        else o = hit(pos, mode === 'reflectL' ? isLine : mode === 'invert' ? isCirc : isPt);
        if (!o) return setStatus();
        picks.push(o); if (picks.length < 2) return setStatus();
        const [x, y] = picks; let els = [];
        if (mode === 'parabola') els = [b.create('parabola', [x, y], LINE)];
        if (mode === 'perp') els = [b.create('perpendicular', [y, x], DERIVED)];
        if (mode === 'parallel') els = [b.create('parallel', [y, x], DERIVED)];
        if (mode === 'tangent') {
          const M = helper(() => (x.X() + y.center.X()) / 2, () => (x.Y() + y.center.Y()) / 2);
          const th = b.create('circle', [M, x], { visible: false }); th.gbHelper = true;
          const T1 = b.create('intersection', [y, th, 0], PT(nextName(), c.warm)), T2 = b.create('intersection', [y, th, 1], PT(nextName(), c.warm));
          els = [M, th, T1, T2, b.create('line', [x, T1], DERIVED), b.create('line', [x, T2], DERIVED)];
        }
        if (mode === 'reflectL') els = transform(x, reflectLineF(y));
        if (mode === 'reflectP') els = transform(x, reflectPtF(y));
        if (mode === 'rotate') { const d = ask('旋轉角度（度，逆時針為正）', '90'); if (d === null) { picks = []; return setStatus(); } els = transform(x, rotateF(y, d)); }
        if (mode === 'dilate') { const k = ask('位似倍數（可為負數或小數）', '2'); if (k === null) { picks = []; return setStatus(); } els = transform(x, dilateF(y, k)); }
        if (mode === 'invert') els = invert(x, y);
        return commit(els);
      }

      let created = null, p = hit(pos, isPt);
      if (!p) { created = newPoint(uc, hit(pos, curveOrLine)); p = created; }
      if (mode === 'point') return commit([created]);
      if (mode === 'circler') {
        const r = ask('半徑', '2'); if (r === null || r <= 0) return commit([created]);
        return commit([created, b.create('circle', [p, r], LINE)]);
      }
      if (mode === 'polygon') {
        if (picks.length >= 3 && p === picks[0]) { const made = picks.made || []; const poly = b.create('polygon', picks.slice(), { fillColor: c.accent, fillOpacity: 0.08, borders: LINE, vertices: { visible: true } }); return commit(made.concat([poly])); }
        if (picks.includes(p)) return; picks.push(p); if (created) (picks.made = picks.made || []).push(created); return setStatus();
      }
      if (picks.includes(p)) return; picks.push(p); if (created) (picks.made = picks.made || []).push(created);
      if (picks.length < NEED[mode]) return setStatus();
      const made = picks.made || [], [p1, p2, p3] = picks; let els = [];
      if (mode === 'regpoly') { const n = ask('邊數', '5'); if (n === null || n < 3 || n > 60) return commit(made); els = [b.create('regularpolygon', [p1, p2, Math.round(n)], { fillColor: c.accent, fillOpacity: 0.08, borders: LINE, vertices: { size: 2, strokeColor: c.accent, fillColor: c.accent, withLabel: false } })]; els = els[0].vertices.slice(2, -1).concat(els); }
      if (mode === 'ellipse' || mode === 'hyperbola') els = [b.create(mode, [p1, p2, p3], LINE)];
      if (mode === 'conic') els = [b.create('conic', picks.slice(0, 5), LINE)];
      if (mode === 'segment') els = [b.create('segment', [p1, p2], LINE)];
      if (mode === 'line') els = [b.create('line', [p1, p2], DERIVED)];
      if (mode === 'ray') els = [b.create('line', [p1, p2], Object.assign({}, DERIVED, { straightFirst: false }))];
      if (mode === 'circle') els = [b.create('circle', [p1, p2], LINE)];
      if (mode === 'circle3') els = [b.create('circumcircle', [p1, p2, p3], Object.assign({}, LINE, { center: { visible: false } }))];
      if (mode === 'midpoint') els = [b.create('midpoint', [p1, p2], PT(nextName(), c.warm))];
      if (mode === 'pbis') { const M = b.create('midpoint', [p1, p2], { visible: false }), l = b.create('line', [p1, p2], { visible: false }); M.gbHelper = l.gbHelper = true; els = [M, l, b.create('perpendicular', [l, M], DERIVED)]; }
      if (mode === 'abis') els = [b.create('bisector', [p1, p2, p3], DERIVED)];
      if (mode === 'dist') els = [b.create('segment', [p1, p2], { strokeColor: c.muted, dash: 2, strokeWidth: 1 }), b.create('text', [() => (p1.X() + p2.X()) / 2, () => (p1.Y() + p2.Y()) / 2, () => p1.Dist(p2).toFixed(2)], { strokeColor: c.accent, fontSize: 14, anchorX: 'middle', anchorY: 'bottom' })];
      if (mode === 'angle') {
        const deg = () => { const ax = p1.X() - p2.X(), ay = p1.Y() - p2.Y(), bx = p3.X() - p2.X(), by = p3.Y() - p2.Y(); const v = Math.acos(Math.max(-1, Math.min(1, (ax * bx + ay * by) / (Math.hypot(ax, ay) * Math.hypot(bx, by))))) * 180 / Math.PI; return isFinite(v) ? v : 0; };
        const lab = k => { const ax = p1.X() - p2.X(), ay = p1.Y() - p2.Y(), bx = p3.X() - p2.X(), by = p3.Y() - p2.Y(); const la = Math.hypot(ax, ay) || 1, lb = Math.hypot(bx, by) || 1; const mx = ax / la + bx / lb, my = ay / la + by / lb, m = Math.hypot(mx, my) || 1, R = (b.getBoundingBox()[2] - b.getBoundingBox()[0]) / 9; return k === 0 ? p2.X() + mx / m * R : p2.Y() + my / m * R; };
        els = [b.create('nonreflexangle', [p1, p2, p3], { radius: () => (b.getBoundingBox()[2] - b.getBoundingBox()[0]) / 22, name: '', withLabel: false, strokeColor: c.accent, fillColor: c.accent, fillOpacity: 0.18 }),
               b.create('text', [() => lab(0), () => lab(1), () => deg().toFixed(1) + '°'], { strokeColor: c.accent, fontSize: 14, anchorX: 'middle', anchorY: 'middle' })];
      }
      commit(made.concat(els));
    });

    /* 物件清單（像代數區）：名稱、種類、數值，可勾選顯示 */
    const listEl = $('.gb-list');
    const KIND = o => isPt(o) ? '點' : isCirc(o) ? '圓' : isLine(o) ? (o.visProp.straightfirst || o.visProp.straightlast ? '直線' : '線段') : o.type === JXG.OBJECT_TYPE_POLYGON ? '多邊形' : isCurve(o) ? '曲線' : null;
    function refreshList() {
      if (listEl.hidden) return;
      const objs = hist.filter(Array.isArray).flat().filter(o => o && b.objects[o.id] && !o.gbGone && !o.gbHelper && KIND(o));
      listEl.innerHTML = objs.length ? `<ul>${objs.map(o => {
        const k = KIND(o), nm = o.gbName ? o.gbName : isPt(o) ? o.name : isLine(o) && o.point1 ? `${o.point1.name}${o.point2.name}` : isCirc(o) && o.center && o.center.name ? `圓心 ${o.center.name}` : o.type === JXG.OBJECT_TYPE_POLYGON ? o.vertices.slice(0, -1).map(v => v.name).join('') : '';
        const val = isPt(o) ? `(${o.X().toFixed(2)}, ${o.Y().toFixed(2)})` : isCirc(o) ? `半徑 ${o.Radius().toFixed(2)}` : k === '線段' ? `長 ${o.L().toFixed(2)}` : '';
        return `<li><label><input type="checkbox" data-id="${o.id}"${o.visProp.visible !== false ? ' checked' : ''}> <b>${nm || '—'}</b> <span>${k}</span> <span class="v">${val}</span></label></li>`; }).join('')}</ul>` : '<p>還沒有物件。</p>';
    }
    listEl.addEventListener('change', e => { const o = b.objects[e.target.dataset.id]; if (o) o.setAttribute({ visible: e.target.checked }); });
    let lt = 0; b.on('update', () => { if (listEl.hidden) return; clearTimeout(lt); lt = setTimeout(refreshList, 150); });

    host.addEventListener('click', e => {
      const t = e.target.closest('button'); if (!t || !host.contains(t)) return;
      if (t.dataset.g !== undefined) { showTools(+t.dataset.g); const first = GROUPS[+t.dataset.g].tools[0][0]; setMode(first); }
      else if (t.dataset.m) setMode(t.dataset.m);
      else if (t.dataset.v === 'in') b.zoomIn(); else if (t.dataset.v === 'out') b.zoomOut(); else if (t.dataset.v === 'fit') fit();
      else if (t.dataset.c) { color = t.dataset.c; if (sel.length) { const os = sel.slice(), was = os.map(o => o.visProp.strokecolor), v = color, set = f => os.forEach((o, k) => o.setAttribute({ strokeColor: f(k) })); set(() => v); push({ undo: () => set(k => was[k]), redo: () => set(() => v) }); } options(); }
      else if (t.dataset.w) { width = +t.dataset.w; options(); }
      else if (t.dataset.a === 'undo') undo1();
      else if (t.dataset.a === 'redo') redo1();
      else if (t.dataset.a === 'delsel') delSel();
      else if (t.dataset.a === 'fx') addFn();
      else if (t.dataset.a === 'axes' || t.dataset.a === 'grid') toggle(t.dataset.a);
      else if (t.dataset.a === 'png') savePNG();
      else if (t.dataset.a === 'clear') { if (!window.confirm('清除畫板上所有物件？清除後無法復原。')) return; select([]); hist.concat(redo).filter(Array.isArray).reverse().forEach(els => els.slice().reverse().forEach(o => { try { b.removeObject(o); } catch (_) {} })); hist = []; redo = []; picks = []; letter = 0; used.clear(); Object.keys(params).forEach(k => delete params[k]); setStatus(); refreshList(); }
      else if (t.dataset.a === 'list') { listEl.hidden = !listEl.hidden; t.setAttribute('aria-expanded', !listEl.hidden); refreshList(); }
    });

    showTools(0); setStatus();
    if (geo) buildGeo(geo); else if (spec) build(spec); else starter();

    /* 由作圖步驟（tools/geo.py 產生的 data-geo）重建：自由點可拖，其餘照步驟跟著動 */
    function buildGeo(g) {
      const vb = g.vb, sc = 10 / vb[2], X = x => (x - vb[0]) * sc - 5, Y = y => -(y - vb[1]) * sc + vb[3] * sc / 2;
      const P = {}, O = {}, made = [];
      const hidden = new Set(), dots = new Set();
      g.ops.forEach(op => { if (op.op === 'hide') op.args.forEach(a => hidden.add(a)); if (op.op === 'dot') op.args.forEach(a => dots.add(a)); });
      const named = n => /^[A-Z]/.test(n) && !hidden.has(n);
      const xy = p => [p.X(), p.Y()];
      const D = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
      const foot = (p, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy || 1e-12); return [a[0] + t * dx, a[1] + t * dy]; };
      const cc = (a, b, c) => { const d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1])) || 1e-12; const A2 = a[0] ** 2 + a[1] ** 2, B2 = b[0] ** 2 + b[1] ** 2, C2 = c[0] ** 2 + c[1] ** 2; return [(A2 * (b[1] - c[1]) + B2 * (c[1] - a[1]) + C2 * (a[1] - b[1])) / d, (A2 * (c[0] - b[0]) + B2 * (a[0] - c[0]) + C2 * (b[0] - a[0])) / d]; };
      const ll = (a, b, c, d) => { const r = [b[0] - a[0], b[1] - a[1]], s = [d[0] - c[0], d[1] - c[1]], den = r[0] * s[1] - r[1] * s[0] || 1e-12, t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / den; return [a[0] + t * r[0], a[1] + t * r[1]]; };
      const lc = (a, b, o, r) => { const d = [b[0] - a[0], b[1] - a[1]], f = [a[0] - o[0], a[1] - o[1]], A = d[0] * d[0] + d[1] * d[1] || 1e-12, B = 2 * (f[0] * d[0] + f[1] * d[1]), C = f[0] * f[0] + f[1] * f[1] - r * r, q = Math.sqrt(Math.max(B * B - 4 * A * C, 0)); return [[a[0] + d[0] * (-B - q) / (2 * A), a[1] + d[1] * (-B - q) / (2 * A)], [a[0] + d[0] * (-B + q) / (2 * A), a[1] + d[1] * (-B + q) / (2 * A)]]; };
      const c2 = (o1, r1, o2, r2) => { const d = D(o1, o2) || 1e-12, a = (r1 * r1 - r2 * r2 + d * d) / (2 * d), h = Math.sqrt(Math.max(r1 * r1 - a * a, 0)), m = [o1[0] + (o2[0] - o1[0]) * a / d, o1[1] + (o2[1] - o1[1]) * a / d], u = [(o2[0] - o1[0]) / d, (o2[1] - o1[1]) / d]; return [[m[0] - u[1] * h, m[1] + u[0] * h], [m[0] + u[1] * h, m[1] - u[0] * h]]; };
      const geom = n => { const o = O[n]; return o.type === 'line' ? ['line', xy(P[o.a]), xy(P[o.b])] : ['circle', o.c(), o.r()]; };
      const hits = (n1, n2) => { const a = geom(n1), bb = geom(n2); if (a[0] === 'line' && bb[0] === 'line') return [ll(a[1], a[2], bb[1], bb[2])]; if (a[0] === 'line') return lc(a[1], a[2], bb[1], bb[2]); if (bb[0] === 'line') return lc(bb[1], bb[2], a[1], a[2]); return c2(a[1], a[2], bb[1], bb[2]); };
      /* 有兩個解時，選離上一次位置最近的，拖動時才不會突然跳到另一個交點 */
      const sticky = (init, all) => { let last = init; return () => { const s = all(); let best = s[0], bd = Infinity; s.forEach(q => { const d = D(q, last); if (isFinite(d) && d < bd) { bd = d; best = q; } }); last = best; return best; }; };
      const derived = (n, f) => { let cache = null, stamp = -1; const get = () => { const t = b.updateQuality + ':' + (b._gbTick || 0); return f(); }; const o = b.create('point', [() => get()[0], () => get()[1]], Object.assign(PT(named(n) ? n : ''), { fixed: true, visible: !hidden.has(n), withLabel: named(n) && !dots.has(n), size: named(n) || dots.has(n) ? 3 : 0 })); if (!named(n) && !dots.has(n)) o.setAttribute({ visible: false }); return o; };
      const num = s => String(s).includes('/') ? s.split('/').reduce((a, b2) => a / b2) : parseFloat(s);
      for (const op of g.ops) {
        const n = op.name, a = op.args || [];
        try {
          if (op.op === 'free') { const o = b.create('point', [X(op.xy[0]), Y(op.xy[1])], Object.assign(PT(named(n) ? n : '', c.accent), { visible: !hidden.has(n), withLabel: named(n) && !dots.has(n) })); P[n] = o; made.push(o); used.add(n); }
          else if (op.op === 'on') { const host = O[a[0]].el; const o = b.create('glider', [X(op.xy[0]), Y(op.xy[1]), host], Object.assign(PT(named(n) ? n : '', c.accent), { visible: !hidden.has(n), withLabel: named(n) && !dots.has(n) })); P[n] = o; made.push(o); used.add(n); }
          else if (['mid', 'along', 'circumcenter', 'centroid', 'incenter', 'orthocenter', 'foot', 'inter', 'second', 'meet', 'tangent', 'reflect', 'reflectp', 'rotate', 'scale'].includes(op.op)) {
            const p = i => xy(P[a[i]]); let f;
            if (op.op === 'mid') f = () => { const A = p(0), B = p(1); return [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2]; };
            if (op.op === 'along') { const t = num(a[2]); f = () => { const A = p(0), B = p(1); return [A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])]; }; }
            if (op.op === 'circumcenter') f = () => cc(p(0), p(1), p(2));
            if (op.op === 'centroid') f = () => [(p(0)[0] + p(1)[0] + p(2)[0]) / 3, (p(0)[1] + p(1)[1] + p(2)[1]) / 3];
            if (op.op === 'incenter') f = () => { const A = p(0), B = p(1), C = p(2), la = D(B, C), lb = D(C, A), lc2 = D(A, B), s = la + lb + lc2; return [(la * A[0] + lb * B[0] + lc2 * C[0]) / s, (la * A[1] + lb * B[1] + lc2 * C[1]) / s]; };
            if (op.op === 'orthocenter') f = () => { const A = p(0), B = p(1), C = p(2), Oc = cc(A, B, C); return [A[0] + B[0] + C[0] - 2 * Oc[0], A[1] + B[1] + C[1] - 2 * Oc[1]]; };
            if (op.op === 'foot') f = () => foot(p(0), p(1), p(2));
            if (op.op === 'inter') f = () => ll(p(0), p(1), p(2), p(3));
            if (op.op === 'second') f = () => { const gc = geom(a[0]), A = p(1), two = lc(A, p(2), gc[1], gc[2]); return D(two[0], A) > D(two[1], A) ? two[0] : two[1]; };
            if (op.op === 'meet') f = sticky([X(num(a[2])), Y(num(a[3]))], () => hits(a[0], a[1]));
            if (op.op === 'tangent') f = sticky([X(num(a[2])), Y(num(a[3]))], () => { const Pp = p(0), gc = geom(a[1]), m = [(Pp[0] + gc[1][0]) / 2, (Pp[1] + gc[1][1]) / 2]; return c2(gc[1], gc[2], m, D(Pp, gc[1]) / 2); });
            if (op.op === 'reflect') f = () => { const q = p(0), ft = foot(q, p(1), p(2)); return [2 * ft[0] - q[0], 2 * ft[1] - q[1]]; };
            if (op.op === 'reflectp') f = () => [2 * p(1)[0] - p(0)[0], 2 * p(1)[1] - p(0)[1]];
            if (op.op === 'rotate') { const t = num(a[2]) * Math.PI / 180; f = () => { const q = p(0), o = p(1), v = [q[0] - o[0], q[1] - o[1]]; return [o[0] + v[0] * Math.cos(t) - v[1] * Math.sin(t), o[1] + v[0] * Math.sin(t) + v[1] * Math.cos(t)]; }; }
            if (op.op === 'scale') { const k = num(a[2]); f = () => { const q = p(0), o = p(1); return [o[0] + k * (q[0] - o[0]), o[1] + k * (q[1] - o[1])]; }; }
            P[n] = derived(n, f); made.push(P[n]); used.add(n);
          }
          else if (op.op === 'line') { const el = b.create('line', [P[a[0]], P[a[1]]], Object.assign({}, DERIVED, { visible: false })); O[n] = { type: 'line', a: a[0], b: a[1], el }; made.push(el); }
          else if (op.op === 'circle' || op.op === 'circle3' || op.op === 'circler') {
            let el, cf, rf;
            if (op.op === 'circle') { el = b.create('circle', [P[a[0]], P[a[1]]], Object.assign({}, LINE, { visible: false })); cf = () => xy(P[a[0]]); rf = () => D(xy(P[a[0]]), xy(P[a[1]])); }
            if (op.op === 'circle3') { cf = () => cc(xy(P[a[0]]), xy(P[a[1]]), xy(P[a[2]])); rf = () => D(cf(), xy(P[a[0]])); el = b.create('circle', [b.create('point', [() => cf()[0], () => cf()[1]], { visible: false, name: '' }), () => rf()], Object.assign({}, LINE, { visible: false })); }
            if (op.op === 'circler') { const r = num(a[1]) * sc; el = b.create('circle', [P[a[0]], r], Object.assign({}, LINE, { visible: false })); cf = () => xy(P[a[0]]); rf = () => r; }
            O[n] = { type: 'circle', c: cf, r: rf, el }; made.push(el);
          }
          else if (op.op === 'draw') {
            const kind = a[0], rest = a.slice(1), dash = rest.includes('dash'), acc = rest.includes('accent'), fill = rest.includes('fill');
            const names = rest.filter(w => !['dash', 'accent', 'fill'].includes(w));
            const st = Object.assign({}, LINE, dash ? { dash: 2, strokeWidth: 1.5 } : {}, acc ? { strokeColor: c.warm } : {});
            if (kind === 'seg') for (let i = 1; i < names.length; i++) made.push(b.create('segment', [P[names[i - 1]], P[names[i]]], st));
            if (kind === 'poly') made.push(b.create('polygon', names.map(x => P[x]), { fillColor: fill ? c.fg : 'none', fillOpacity: fill ? 0.07 : 0, borders: st, vertices: { visible: false }, hasInnerPoints: false }));
            if (kind === 'line' || kind === 'ray') made.push(b.create('line', [P[names[0]], P[names[1]]], Object.assign({}, st, kind === 'ray' ? { straightFirst: false } : {})));
            if (kind === 'circle') O[names[0]].el.setAttribute(Object.assign({ visible: true }, st));
            if (kind === 'arrow') made.push(b.create('segment', [P[names[0]], P[names[1]]], Object.assign({}, st, { lastArrow: { type: 2, size: 6 } })));
          }
          else if (op.op === 'text') {
            /* 任意文字（邊長、面積、z = x + iy…），跟著錨點走 */
            const DIRS = { n: [0, -1], ne: [0.75, -0.75], e: [1, 0], se: [0.75, 0.75], s: [0, 1], sw: [-0.75, 0.75], w: [-1, 0], nw: [-0.75, -0.75], c: [0, 0] };
            const d = DIRS[a[1]] || [0, 0], q = P[a[0]], off = 13 * sc;
            made.push(b.create('text', [() => q.X() + d[0] * off, () => q.Y() - d[1] * off, a[2]], { anchorX: 'middle', anchorY: 'middle', fixed: true, fontSize: 15, strokeColor: c.fg, cssStyle: /[　-鿿]/.test(a[2]) ? '' : 'font-style:italic;font-family:"Times New Roman",serif', highlight: false }));
          }
          else if (op.op === 'right') made.push(b.create('angle', [P[a[0]], P[a[1]], P[a[2]]], { type: 'square', radius: 0.35, withLabel: false, name: '', fillOpacity: 0, strokeColor: c.fg, strokeWidth: 1 }));
          else if (op.op === 'angle') made.push(b.create('nonreflexangle', [P[a[0]], P[a[1]], P[a[2]]], { radius: 0.45, withLabel: false, name: '', strokeColor: a.includes('accent') ? c.warm : c.fg, fillColor: a.includes('accent') ? c.warm : c.fg, fillOpacity: 0.12 }));
        } catch (err) { console.warn('作圖步驟失敗', op, err); }
      }
      // 自由點畫在最上層，方便拖
      Object.values(P).forEach(p => { if (p.elType !== 'point' || p.visProp.fixed) return; try { p.setAttribute({ layer: 9 }); } catch (_) {} });
      hist.push(made);
    }

    function starter() {
      const A = newPoint([-3, -2]), B = newPoint([3, -2]), C = newPoint([0.6, 2.6]);
      hist.push([A, B, C, b.create('segment', [A, B], LINE), b.create('segment', [B, C], LINE), b.create('segment', [C, A], LINE)]);
    }

    /* 由解析好的 SVG 建圖：圓上的點變成可沿圓滑動的點、線段內的點沿線段滑動 */
    function build(sp) {
      const P = new Array(sp.points.length), made = [], segObj = new Array(sp.segs.length), circObj = new Array(sp.circles.length);
      sp.points.forEach(p => { if (p.name) used.add(p.name); });
      const mk = (i, host) => { const p = sp.points[i]; const o = host ? b.create('glider', [p.x, p.y, host], PT(p.name || '')) : b.create('point', [p.x, p.y], PT(p.name || '')); if (!p.name) o.setAttribute({ size: 2.5, withLabel: false }); P[i] = o; made.push(o); };
      for (let round = 0; round < 8; round++) {
        sp.points.forEach((p, i) => {
          if (P[i]) return;
          if (p.host == null) return mk(i);
          const h = p.host.kind === 'c' ? circObj[p.host.i] : segObj[p.host.i];
          if (h) mk(i, h);
        });
        sp.circles.forEach((ci, k) => {
          if (circObj[k]) return;
          const st = Object.assign({}, LINE, ci.dash ? { dash: 2 } : {}, ci.warm ? { strokeColor: c.warm } : {});
          if (ci.thru && ci.thru.length >= 3 && ci.thru.slice(0, 3).every(i => P[i])) circObj[k] = b.create('circumcircle', ci.thru.slice(0, 3).map(i => P[i]), Object.assign(st, { center: { visible: false } }));
          else if (ci.center != null && ci.thru && ci.thru.length && P[ci.center] && P[ci.thru[0]]) circObj[k] = b.create('circle', [P[ci.center], P[ci.thru[0]]], st);
          else if (ci.center != null && (!ci.thru || !ci.thru.length) && P[ci.center]) { const q = b.create('point', [ci.cx + ci.r, ci.cy], { size: 2, strokeColor: c.muted, fillColor: c.muted, withLabel: false, name: '' }); made.push(q); circObj[k] = b.create('circle', [P[ci.center], q], st); }
          else if (ci.center == null && (!ci.thru || ci.thru.length < 3)) { const o = b.create('point', [ci.cx, ci.cy], { visible: false, name: '' }); const q = b.create('point', [ci.cx + ci.r, ci.cy], { size: 2, strokeColor: c.muted, fillColor: c.muted, withLabel: false, name: '' }); made.push(o, q); circObj[k] = b.create('circle', [o, q], st); }
          if (circObj[k]) made.push(circObj[k]);
        });
        sp.segs.forEach((s, k) => {
          if (segObj[k] || !P[s.a] || !P[s.b]) return;
          segObj[k] = b.create('segment', [P[s.a], P[s.b]], Object.assign({}, LINE, s.dash ? { dash: 2, strokeWidth: 1.6 } : {}, s.warm ? { strokeColor: c.warm } : {}));
          made.push(segObj[k]);
        });
      }
      sp.points.forEach((p, i) => { if (!P[i]) mk(i); });
      sp.segs.forEach((s, k) => { if (!segObj[k] && P[s.a] && P[s.b]) made.push(b.create('segment', [P[s.a], P[s.b]], LINE)); });
      hist.push(made);
    }

    /* 切換深淺色：畫好的東西由 theme.js 換色，這裡更新之後要用的顏色 */
    const onTheme = () => { const was = c.fg, wa = c.accent; Object.assign(c, pal()); color = color === was ? c.fg : color === wa ? c.accent : color; COLORS[0][1] = c.fg; COLORS[1][1] = c.accent; options(); drawSel(); };
    addEventListener('themechange', onTheme);
    return { board: b, destroy() { removeEventListener('themechange', onTheme); try { if (ro) ro.disconnect(); JXG.JSXGraph.freeBoard(b); } catch (_) {} host.innerHTML = ''; host.classList.remove('gb'); } };
  }

  /* ---------- SVG 附圖解析 ---------- */
  const LABEL = /^[A-Z][′'’″]*[0-9₀-₉]?[′'’]*$|^[A-Z]_?[0-9]$/;
  function parseSVG(svg) {
    const vb = (svg.getAttribute('viewBox') || '0 0 320 220').split(/[\s,]+/).map(Number);
    const vt = [], segRaw = [], circRaw = [], labels = [];
    const attr = (el, k) => { for (let e = el; e && e !== svg.parentNode; e = e.parentNode) { const v = e.getAttribute && e.getAttribute(k); if (v != null) return v; } return null; };
    const dashed = el => { const d = attr(el, 'stroke-dasharray'); return !!d && d !== 'none'; };
    const warm = el => { const s = attr(el, 'stroke'); return !!s && s !== 'currentColor' && s !== 'none' && !/^#?0+$|black/i.test(s); };
    const num = (el, k) => parseFloat(el.getAttribute(k) || '0');
    const addSeg = (x1, y1, x2, y2, el) => { if (Math.hypot(x2 - x1, y2 - y1) < 12) return; segRaw.push({ x1, y1, x2, y2, dash: dashed(el), warm: warm(el) }); };
    const offset = el => { let dx = 0, dy = 0; for (let e = el; e && e !== svg; e = e.parentNode) { const t = e.getAttribute && e.getAttribute('transform'); const m = t && /translate\(\s*([-\d.]+)[\s,]*([-\d.]+)?\s*\)/.exec(t); if (m) { dx += +m[1]; dy += +(m[2] || 0); } } return [dx, dy]; };
    svg.querySelectorAll('line').forEach(el => { const [dx, dy] = offset(el); addSeg(num(el, 'x1') + dx, num(el, 'y1') + dy, num(el, 'x2') + dx, num(el, 'y2') + dy, el); });
    svg.querySelectorAll('polygon, polyline').forEach(el => {
      const [dx, dy] = offset(el), ps = (el.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number), pts = [];
      for (let i = 0; i + 1 < ps.length; i += 2) pts.push([ps[i] + dx, ps[i + 1] + dy]);
      if (pts.length > 8) return;  // 折線很多點多半是函數圖形，不匯入
      let len = 0; for (let i = 1; i < pts.length; i++) len += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      if (len < 30) return;        // 直角記號等小標記
      for (let i = 1; i < pts.length; i++) addSeg(pts[i - 1][0], pts[i - 1][1], pts[i][0], pts[i][1], el);
      if (el.tagName.toLowerCase() === 'polygon' && pts.length > 2) addSeg(pts[pts.length - 1][0], pts[pts.length - 1][1], pts[0][0], pts[0][1], el);
    });
    svg.querySelectorAll('path').forEach(el => {
      const d = el.getAttribute('d') || ''; if (/[AaCcQqSsTt]/.test(d)) return;
      const [dx, dy] = offset(el), tk = d.match(/[MmLlHhVvZz]|-?[\d.]+(?:e-?\d+)?/g) || [];
      let i = 0, cmd = 'M', x = 0, y = 0, sx = 0, sy = 0; const nx = () => parseFloat(tk[i++]);
      while (i < tk.length) {
        if (/[A-Za-z]/.test(tk[i])) cmd = tk[i++];
        if (cmd === 'Z' || cmd === 'z') { addSeg(x + dx, y + dy, sx + dx, sy + dy, el); x = sx; y = sy; continue; }
        let X = x, Y = y;
        if (cmd === 'M' || cmd === 'L') { X = nx(); Y = nx(); } else if (cmd === 'm' || cmd === 'l') { X = x + nx(); Y = y + nx(); }
        else if (cmd === 'H') X = nx(); else if (cmd === 'h') X = x + nx(); else if (cmd === 'V') Y = nx(); else if (cmd === 'v') Y = y + nx();
        else { i++; continue; }
        if (cmd === 'M' || cmd === 'm') { sx = X; sy = Y; cmd = cmd === 'M' ? 'L' : 'l'; } else addSeg(x + dx, y + dy, X + dx, Y + dy, el);
        x = X; y = Y;
      }
    });
    svg.querySelectorAll('circle, ellipse').forEach(el => {
      const [dx, dy] = offset(el), cx = num(el, 'cx') + dx, cy = num(el, 'cy') + dy, r = el.tagName.toLowerCase() === 'circle' ? num(el, 'r') : (num(el, 'rx') + num(el, 'ry')) / 2;
      if (r <= 4.5) vt.push([cx, cy, true]); else circRaw.push({ cx, cy, r, dash: dashed(el), warm: warm(el) });
    });
    svg.querySelectorAll('text').forEach(el => {
      const s = (el.textContent || '').trim(); if (!LABEL.test(s)) return;
      const [dx, dy] = offset(el), x = num(el, 'x') + dx, y = num(el, 'y') + dy, fs = parseFloat(attr(el, 'font-size') || '14'), anc = attr(el, 'text-anchor') || 'start';
      const w = fs * 0.6 * s.length, cx = anc === 'middle' ? x : anc === 'end' ? x - w / 2 : x + w / 2;
      labels.push({ s, x: cx, y: y - fs * 0.35 });
    });
    segRaw.forEach(s => { vt.push([s.x1, s.y1]); vt.push([s.x2, s.y2]); });

    // 合併相近的頂點
    const pts = [];
    const find = (x, y, tol) => pts.findIndex(p => Math.hypot(p.x - x, p.y - y) <= tol);
    vt.forEach(([x, y]) => { if (find(x, y, 3) < 0) pts.push({ x, y, name: '' }); });
    // 名稱：每個標籤配最近的頂點
    labels.sort((a, b) => a.s.localeCompare(b.s));
    labels.forEach(l => {
      let best = -1, bd = 30; pts.forEach((p, i) => { if (p.name) return; const d = Math.hypot(p.x - l.x, p.y - l.y); if (d < bd) { bd = d; best = i; } });
      if (best >= 0) pts[best].name = l.s;
      else circRaw.forEach(ci => { if (Math.hypot(ci.cx - l.x, ci.cy - l.y) < 26 && find(ci.cx, ci.cy, 3) < 0) pts.push({ x: ci.cx, y: ci.cy, name: l.s }); });
    });
    const segs = []; segRaw.forEach(s => { const a = find(s.x1, s.y1, 3), b2 = find(s.x2, s.y2, 3); if (a >= 0 && b2 >= 0 && a !== b2 && !segs.some(t => (t.a === a && t.b === b2) || (t.a === b2 && t.b === a))) segs.push({ a, b: b2, dash: s.dash, warm: s.warm }); });
    // 圓：找圓心與圓上的點
    const circles = circRaw.map(ci => {
      const on = pts.map((p, i) => [i, Math.abs(Math.hypot(p.x - ci.cx, p.y - ci.cy) - ci.r)]).filter(([, d]) => d < 3).map(([i]) => i);
      on.sort((i, j) => (pts[j].name ? 1 : 0) - (pts[i].name ? 1 : 0));
      const center = find(ci.cx, ci.cy, 3);
      return Object.assign({}, ci, { thru: on, center: center >= 0 ? center : null });
    });
    // 依附：圓上多出來的點沿圓滑動；落在線段內部的點沿線段滑動
    const usedDef = new Set(); circles.forEach(ci => (ci.thru.length >= 3 ? ci.thru.slice(0, 3) : ci.thru.slice(0, 1)).forEach(i => usedDef.add(i)));
    circles.forEach((ci, k) => { const def = ci.thru.length >= 3 ? 3 : (ci.center != null ? 1 : 0); ci.thru.slice(def).forEach(i => { if (pts[i].host == null && !usedDef.has(i)) pts[i].host = { kind: 'c', i: k }; }); });
    pts.forEach((p, i) => {
      if (p.host != null || usedDef.has(i)) return;
      segs.forEach((s, k) => {
        if (p.host != null || s.a === i || s.b === i) return;
        const A = pts[s.a], B = pts[s.b], L = Math.hypot(B.x - A.x, B.y - A.y), t = ((p.x - A.x) * (B.x - A.x) + (p.y - A.y) * (B.y - A.y)) / (L * L);
        if (t <= 0.02 || t >= 0.98) return;
        const d = Math.abs((B.x - A.x) * (A.y - p.y) - (A.x - p.x) * (B.y - A.y)) / L;
        const onSeg = q => q.host && q.host.kind === 's';
        if (d < 2.5 && !onSeg(pts[s.a]) && !onSeg(pts[s.b])) p.host = { kind: 's', i: k };
      });
    });
    // 座標：SVG 寬度對應 10 個單位，y 軸翻轉
    const sc = 10 / (vb[2] || 320), X = x => (x - vb[0]) * sc - 5, Y = y => -(y - vb[1]) * sc + (vb[3] || 220) * sc / 2;
    pts.forEach(p => { p.x = X(p.x); p.y = Y(p.y); });
    circles.forEach(ci => { ci.cx = X(ci.cx); ci.cy = Y(ci.cy); ci.r *= sc; });
    const h = (vb[3] || 220) * sc / 2, pad = 0.8;
    return { points: pts, segs, circles, bbox: [-5 - pad, h + pad, 5 + pad, -h - pad] };
  }

  /* 適合匯入的圖：至少兩個大寫字母標籤，而且有線段或圓 */
  function importable(svg) {
    const n = [...svg.querySelectorAll('text')].filter(t => LABEL.test((t.textContent || '').trim())).length;
    if (n < 2 || !svg.querySelector('line, polygon, polyline, path, circle')) return false;
    try { const sp = parseSVG(svg); return sp.segs.length + sp.circles.length > 0 && sp.points.some(p => p.name); } catch (_) { return false; }
  }

  window.GeoBoard = { mount, importable, parseSVG };
})();
