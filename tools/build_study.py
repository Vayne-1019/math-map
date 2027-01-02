"""把 school/study/src/<年級>/*.txt 建成 school/study/<年級>.js，給 school/study.html 用。

來源分兩種檔：
  M9.txt、A2-M4.txt    一章的重點整理
  U3.txt               一個單元的每週小考與單元考
格式寫在 docs/學習站編寫規範.md。每題的「~」行是驗算式（sympy），建置時會真的執行，不成立就失敗。

用法：python -I tools/build_study.py [--check 檔案 ...]
"""
import glob, html, json, math, os, re, sys

SRC, OUT = "school/study/src", "school/study"
errors = []


def err(where, msg):
    errors.append(f"{where}: {msg}")


# ---------------- 圖 ----------------
def fnum(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


def figure(spec, where):
    cmds = [re.findall(r'"[^"]*"|\S+', c) for c in spec.split(";") if c.strip()]
    if not cmds or cmds[0][0] != "win":
        err(where, "%fig 第一個指令必須是 win"); return ""
    x0, x1, y0, y1 = map(float, cmds[0][1:5])
    opt = cmds[0][5:]
    axes, equal = "noaxes" not in opt, "equal" in opt
    W = 340.0
    H = min(420.0, W * (y1 - y0) / (x1 - x0)) if equal else 260.0
    if equal:
        W = H * (x1 - x0) / (y1 - y0)
    L, B, T, R = (46, 40, 14, 16) if axes else (14, 14, 14, 14)
    X = lambda x: L + (x - x0) / (x1 - x0) * W
    Y = lambda y: T + (y1 - y) / (y1 - y0) * H
    o, lab = [], []
    sx = sy = 1.0
    xl = yl = ""
    for c in cmds[1:]:
        if c[0] == "step": sx, sy = float(c[1]), float(c[2])
        if c[0] == "xl": xl = c[1].strip('"')
        if c[0] == "yl": yl = c[1].strip('"')

    def ln(a, b, c, d, cls):
        return f'<line class="{cls}" x1="{fnum(X(a))}" y1="{fnum(Y(b))}" x2="{fnum(X(c))}" y2="{fnum(Y(d))}"/>'

    def text(px, py, s, anchor="middle", cls="t"):
        s = re.sub(r"\s?deg\b", "°", re.sub(r"\broot (\d+)", r"√\1", s)).replace("x * x", "x²")
        return f'<text class="{cls}" x="{fnum(px)}" y="{fnum(py)}" text-anchor="{anchor}">{html.escape(s)}</text>'

    if axes:
        if (x1 - x0) / sx > 42 or (y1 - y0) / sy > 42:
            err(where, "刻度太密，請設 step"); return ""
        ax, ay = min(max(0, x0), x1), min(max(0, y0), y1)
        k = math.ceil(x0 / sx - 1e-9)
        while k * sx <= x1 + 1e-9:
            v = k * sx; o.append(ln(v, y0, v, y1, "g"))
            if not (abs(v) < 1e-9 and x0 < 0): lab.append(text(X(v), Y(ay) + 14, fnum(v), cls="k"))
            k += 1
        k = math.ceil(y0 / sy - 1e-9)
        while k * sy <= y1 + 1e-9:
            v = k * sy; o.append(ln(x0, v, x1, v, "g"))
            if abs(v) > 1e-9 or y0 >= 0 and x0 >= 0: lab.append(text(X(ax) - 5, Y(v) + 4, fnum(v), "end", "k"))
            k += 1
        o += [ln(x0, ay, x1, ay, "a"), ln(ax, y0, ax, y1, "a")]
        if xl: lab.append(text(L + W / 2, T + H + 33, xl))
        if yl: lab.append(f'<text class="t" transform="translate(11 {fnum(T + H / 2)}) rotate(-90)" text-anchor="middle">{html.escape(yl)}</text>')
    env = {k: getattr(math, k) for k in ("sqrt", "sin", "cos", "tan", "exp", "log", "pi")}
    env["abs"] = abs

    def ev(e, x):
        try: v = eval(e, {"__builtins__": {}}, {**env, "x": x}); return v if isinstance(v, (int, float)) else None
        except (ValueError, ZeroDivisionError, OverflowError): return None
    for c in cmds[1:]:
        k, a = c[0], c[1:]
        dash = " dash" if "dash" in a else ""
        a = [v for v in a if v != "dash"]
        try:
            if k in ("step", "xl", "yl"): continue
            if k == "fn":
                lo, hi = (float(a[1]), float(a[2])) if len(a) > 2 else (x0, x1)
                run, segs = [], []
                for i in range(241):
                    x = lo + (hi - lo) * i / 240; y = ev(a[0], x)
                    if y is None or not y0 - 1e-6 <= y <= y1 + 1e-6:
                        if len(run) > 1: segs.append(run)
                        run = []
                    else: run.append((x, y))
                if len(run) > 1: segs.append(run)
                if not segs: err(where, f"函數 {a[0]} 沒有落在圖內")
                for r in segs:
                    if abs(sum(((r[i-1][1] + r[i+1][1]) - 2 * r[i][1]) ** 2 for i in range(1, len(r) - 1))) < 1e-12: r = [r[0], r[-1]]
                    o.append(f'<polyline class="c{dash}" points="{" ".join(fnum(X(p)) + "," + fnum(Y(q)) for p, q in r)}"/>')
            elif k == "vline": o.append(ln(float(a[0]), y0, float(a[0]), y1, "c" + dash))
            elif k == "shade":
                pts = [(x0 + (x1 - x0) * i / 120) for i in range(121)]
                ys = [min(max(ev(a[1], p), y0), y1) for p in pts]; edge = y1 if a[0] == ">" else y0
                o.append('<polygon class="s" points="' + " ".join(f"{fnum(X(p))},{fnum(Y(q))}" for p, q in list(zip(pts, ys)) + [(x1, edge), (x0, edge)]) + '"/>')
            elif k == "pt":
                x, y = float(a[0]), float(a[1]); op = "open" in a; a = [v for v in a if v != "open"]
                o.append(f'<circle class="{"po" if op else "p"}" cx="{fnum(X(x))}" cy="{fnum(Y(y))}" r="3.6"/>')
                if len(a) > 2: lab.append(text(X(x) + 7, Y(y) - 7, a[2].strip('"'), "start"))
            elif k == "seg": o.append(ln(*map(float, a[:4]), "c" + dash))
            elif k == "poly":
                fill = "fill" in a; v = [float(t) for t in a if t != "fill"]
                o.append(f'<polygon class="c{" s2" if fill else ""}{dash}" points="' + " ".join(f"{fnum(X(v[i]))},{fnum(Y(v[i+1]))}" for i in range(0, len(v), 2)) + '"/>')
            elif k == "circ":
                x, y, r = map(float, a[:3]); o.append(f'<ellipse class="c{dash}" cx="{fnum(X(x))}" cy="{fnum(Y(y))}" rx="{fnum(r / (x1 - x0) * W)}" ry="{fnum(r / (y1 - y0) * H)}"/>')
            elif k == "arc":
                x, y, r, s, e = map(float, a[:5])
                q = [(x + r * math.cos(math.radians(s + (e - s) * i / 40)), y + r * math.sin(math.radians(s + (e - s) * i / 40))) for i in range(41)]
                o.append(f'<polyline class="c{dash}" points="{" ".join(fnum(X(p)) + "," + fnum(Y(w)) for p, w in q)}"/>')
            elif k == "right":   # right x y 角度：在 (x,y) 畫直角記號，第一邊朝該角度
                x, y, d = map(float, a[:3]); u = math.radians(d); s = (x1 - x0) * .035
                p = [(math.cos(u) * s, math.sin(u) * s), (math.cos(u) * s - math.sin(u) * s, math.sin(u) * s + math.cos(u) * s), (-math.sin(u) * s, math.cos(u) * s)]
                o.append('<polyline class="m" points="' + " ".join(f"{fnum(X(x + i))},{fnum(Y(y + j))}" for i, j in p) + '"/>')
            elif k == "tick":    # tick x1 y1 x2 y2 n：線段中點畫 n 道等長記號
                ax_, ay_, bx, by = [X(float(a[0])), Y(float(a[1])), X(float(a[2])), Y(float(a[3]))]
                d = math.hypot(bx - ax_, by - ay_); ux, uy = (bx - ax_) / d, (by - ay_) / d; n = int(a[4])
                for i in range(n):
                    s = (i - (n - 1) / 2) * 4; mx, my = (ax_ + bx) / 2 + ux * s, (ay_ + by) / 2 + uy * s
                    o.append(f'<line class="m" x1="{fnum(mx - uy * 5)}" y1="{fnum(my + ux * 5)}" x2="{fnum(mx + uy * 5)}" y2="{fnum(my - ux * 5)}"/>')
            elif k == "txt": lab.append(text(X(float(a[0])), Y(float(a[1])) + 4, a[2].strip('"')))
            elif k == "bar":     # bar 左 右 高
                l, r, h = map(float, a[:3]); o.append(f'<rect class="c s2" x="{fnum(X(l))}" y="{fnum(Y(h))}" width="{fnum(X(r) - X(l))}" height="{fnum(Y(0) - Y(h))}"/>')
            elif k == "box":     # box min q1 med q3 max y 高
                m, q1, md, q3, mx, y, h = map(float, a[:7])
                o += [ln(m, y, q1, y, "c"), ln(q3, y, mx, y, "c"), ln(md, y - h / 2, md, y + h / 2, "c"), ln(m, y - h / 4, m, y + h / 4, "c"), ln(mx, y - h / 4, mx, y + h / 4, "c"),
                      f'<rect class="c" x="{fnum(X(q1))}" y="{fnum(Y(y + h / 2))}" width="{fnum(X(q3) - X(q1))}" height="{fnum(Y(y - h / 2) - Y(y + h / 2))}"/>']
            else: err(where, f"不認得的圖形指令 {k}")
        except (ValueError, IndexError, TypeError) as e: err(where, f"圖形指令 {' '.join(c)}：{e}")
    w, h = W + L + R, H + T + B
    top = 0.0
    if not axes and "<path" not in "".join(o + lab):   # 沒有坐標軸的圖：裁掉上下空白
        ys = []
        for t in o + lab:
            r = float((re.search(r' ry?="([\d.]+)"', t) or [0, 0])[1])
            for v in re.findall(r' (?:y|y1|y2|cy)="(-?[\d.]+)"', t): ys += [float(v) - r - (14 if "<text" in t else 0), float(v) + r]
            for p in re.findall(r'points="([^"]*)"', t): ys += [float(q.split(",")[1]) for q in p.split()]
        if ys:
            top = max(0.0, min(ys) - 10); h = min(h, max(ys) + 10) - top
    return f'<svg class="fig" viewBox="0 {fnum(top)} {fnum(w)} {fnum(h)}" style="max-width:{fnum(w)}px" role="img">{"".join(o)}{"".join(lab)}</svg>'


# ---------------- 文字 ----------------
def inline(s, where):
    if len(re.findall(r"(?<!\\)\$", s)) % 2: err(where, f"$ 沒有成對：{s[:60]}")
    for bad in re.findall(r"[²³⁴√≤≥×÷⁻¹₁₂½⅓]", re.sub(r"(?<!\\)\$.*?(?<!\\)\$", "", s)): err(where, f"數學要寫成 $LaTeX$，不要用 {bad}：{s[:50]}")
    parts = re.split(r"((?<!\\)\$.*?(?<!\\)\$)", s)
    for i, p in enumerate(parts):
        p = html.escape(p, quote=False)
        parts[i] = p
    math_ = parts[1::2]   # 粗體可以跨過數學：先把數學換成記號，套完粗體再放回去
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", "\0".join(parts[::2]))
    return re.sub("\0", lambda _: math_.pop(0), s)


# 題目的中文對照：src/zh/*.txt，兩行一組「= 英文原句」「中文」，用英文原句配對
MATH = r"(?<!\\)\$.*?(?<!\\)\$"
ZH, MISSING = {}, {}


def load_zh():
    for f in sorted(glob.glob(f"{SRC}/zh/*.txt")):
        key = None
        for l in open(f, encoding="utf-8-sig").read().splitlines():
            if l.startswith("= "): key = l[2:].strip()
            elif l.strip() and key: ZH[key] = l.strip(); key = None


def facts(s):
    """式子和數字：中英文要完全一樣（順序可以不同）"""
    t = re.sub(MATH, " ", s)
    return sorted(re.findall(MATH, s)), sorted(re.findall(r"\d+(?:[.,:]\d+)*", t))


def zh(s, where):
    s = s.strip(); t = re.sub(MATH, " ", re.sub(r"\$\$.*?\$\$", " ", s))   # 整行算式不用翻
    if re.search(r"[\u4e00-\u9fff]", t) or not re.search(r"[a-z]{3}", t): return ""
    if s not in ZH: MISSING.setdefault(s, where); return ""
    if facts(s) != facts(ZH[s]): err(where, f"中文對照的式子或數字和英文不同：{s[:60]}")
    return inline(ZH[s], where)


def block(lines, where, bi=False):
    """多行題目：%fig、%table 開頭是圖表；(a) 開頭是小題。"""
    out, tbl = [], []

    def wrap(s, tag):
        z = zh(s, where) if bi else ""
        return f'<{tag} class="zh">{z}</{tag}>' if z else ""

    def flush():
        if tbl:
            out.append('<div class="tw"><table class="dt">' + "".join("<tr>" + "".join(f"<{'th' if j == 0 else 'td'}>{inline(c.strip(), where)}{wrap(c, "span")}</{'th' if j == 0 else 'td'}>" for j, c in enumerate(r.split("|"))) + "</tr>" for r in tbl) + "</table></div>"); tbl.clear()
    for l in lines:
        if l.startswith("%table"): tbl.append(l[6:].strip()); continue
        flush()
        if l.startswith("%fig"): out.append(figure(l[4:].strip(), where))
        elif l.startswith("%line"): out.append('<div class="wl"></div>' * int(l[5:]))   # 書寫橫線
        elif l.startswith("%space win"): out.append(f'<div class="sp gr">{figure(l[6:].strip() + ("" if "step" in l else " equal"), where)}</div>')   # 空白坐標格
        elif l.startswith("%space"): out.append('<div class="sp"></div>')   # 畫圖用的空白
        elif m := re.match(r"\(([a-z]+)\)\s*(.*)", l): out.append(f'<p class="sub"><i>({m[1]})</i><span>{inline(m[2], where)}{wrap(m[2], "span")}</span></p>')
        elif l.strip(): out.append(f"<p>{inline(l, where)}</p>" + wrap(l, "p"))
    flush()
    return "".join(out)


_env = None


def check(expr, where):
    global _env
    if _env is None:
        import sympy
        _env = {k: getattr(sympy, k) for k in dir(sympy) if not k.startswith("_")}
        _env.update({c: sympy.Symbol(c, real=True) for c in "abcdhkmnprstuvwxyz"})
        _env.update(R=sympy.Rational, abs=abs, round=round, sum=sum, sorted=sorted, set=set, len=len, max=max, min=min, all=all, any=any, tuple=tuple, dict=dict, zip=zip, enumerate=enumerate, map=map, str=str, bool=bool, range=range, list=list, float=float, int=int)
    try: ok = eval(expr, {"__builtins__": {}, **_env})
    except Exception as e: err(where, f"驗算式出錯 {expr}：{type(e).__name__} {e}"); return
    if ok is not True and str(ok) != "True": err(where, f"驗算不成立：{expr} → {ok}")


def questions(lines, where):
    """#15 題目… / ! 答案 / ~ 驗算；@crit A 換評量規準"""
    qs, crit, cur = [], "", None
    for l in lines:
        if l.startswith("@crit"): crit = l[5:].strip(); continue
        if m := re.match(r"#(\d+)\s*(.*)", l):
            cur = {"p": int(m[1]), "c": crit, "q": [m[2]], "a": [], "k": []}; qs.append(cur)
        elif cur is None:
            if l.strip(): err(where, f"題目前有多餘文字：{l[:40]}")
        elif l.startswith("!"): cur["a"].append(l[1:].strip())
        elif l.startswith("~"): cur["k"].append(l[1:].strip())
        elif cur["a"] and l.strip(): err(where, f"答案後面又出現題目文字：{l[:40]}")
        else: cur["q"].append(l)
    for i, q in enumerate(qs, 1):
        w = f"{where} 第 {i} 題"
        if not q["a"]: err(w, "沒有答案")
        if not q["k"]: err(w, "沒有驗算式（真的無法驗算才寫 ~ True）")
        for e in q["k"]: check(e, w)
        q["q"], q["a"] = block(q["q"], w, True), block(q["a"], w); del q["k"]
    return qs


def sections(path):
    head, secs = [], []
    for l in open(path, encoding="utf-8-sig").read().splitlines():
        if l.startswith("//"): continue
        if l.startswith("@") and not l.startswith("@crit"): secs.append((l[1:].strip(), []))
        elif secs: secs[-1][1].append(l.rstrip())
        else: head.append(l.rstrip())
    return head, secs


def module(path):
    w = os.path.relpath(path, SRC); head, secs = sections(path)
    t = [x.strip() for x in head[0].lstrip("# ").split("|")]
    if len(t) != 3: err(w, "第一行要是：# 代碼 | 英文名 | 中文名")
    d = {"code": t[0], "en": t[1], "zh": t[2], "sum": inline(" ".join(l[1:].strip() for l in head if l.startswith(">")), w), "voc": [], "les": [], "fill": [], "ask": [], "err": [], "ext": [], "papers": []}
    if t[0] != os.path.basename(path)[:-4]: err(w, "代碼和檔名不同")
    for name, ls in secs:
        if name == "voc": d["voc"] = [[c.strip() for c in l.split("|")] for l in ls if l.strip()]
        elif name.startswith("les"):
            p = [x.strip() for x in name[3:].split("|")]
            if len(p) != 3: err(w, f"@les 要有 編號 | 英文 | 中文：{name}"); continue
            L = {"n": p[0], "en": p[1], "zh": p[2], "pts": [], "eg": [], "pr": []}
            cut = next((i for i, l in enumerate(ls) if l.startswith("& ")), len(ls))   # & 開頭是練習題
            L["pr"] = questions([re.sub(r"^& ", "#0 ", l) for l in ls[cut:]], f"{w} {p[0]} 練習")
            for l in ls[:cut]:
                if l.startswith("- "): L["pts"].append(inline(l[2:], w))
                elif l.startswith("? "): L["eg"].append({"q": [l[2:]], "s": []})
                elif l.startswith("= "): L["eg"][-1]["s"].append(inline(l[2:], w))
                elif l.startswith("~"): check(l[1:].strip(), f"{w} {p[0]}")
                elif l.startswith("%fig") and not L["eg"]: L["pts"].append(figure(l[4:].strip(), w))
                elif l.startswith("%table") and not L["eg"]:   # 重點區的表格，連續幾行併成一個
                    t = block([l], w)
                    if L["pts"] and L["pts"][-1].startswith("<div"): L["pts"][-1] = L["pts"][-1].replace("</table>", t[t.index("<tr>"):t.index("</table>")] + "</table>")
                    else: L["pts"].append(t)
                elif l.strip() and L["eg"]: L["eg"][-1]["q"].append(l)
                elif l.strip(): err(w, f"看不懂的行：{l[:40]}")
            for e in L["eg"]:
                e["q"] = block(e["q"], w)
                if not e["s"]: err(w, f"{p[0]} 例題沒有步驟")
            if not L["pts"] or not (L["eg"] or L["pr"]): err(w, f"{p[0]} 要有重點，以及例題或練習題")
            d["les"].append(L)
        elif name == "err":
            for l in ls:
                if l.startswith("- "):
                    q = l[2:].split("=>"); d["err"].append([inline(x.strip(), w) for x in q])
                    if len(q) != 2: err(w, f"易錯要寫 錯法 => 正確：{l[:40]}")
        elif name in ("sum", "ask"):   # 自己整理／想一想：題目 => 參考答案
            for l in ls:
                if l.startswith("- "):
                    q = l[2:].split("=>"); d["fill" if name == "sum" else name].append([inline(x.strip(), w) for x in q])
                    if len(q) != 2: err(w, f"@{name} 要寫 題目 => 參考答案：{l[:40]}")
        elif name.startswith("paper"):
            d["papers"].append({"name": name[5:].strip(), "qs": questions(ls, w + " 練習卷")})
            if sum(q["p"] for q in d["papers"][-1]["qs"]) != 100: err(w, "練習卷總分要是 100")
        elif name.startswith("ext"):
            d["ext"] = questions(ls, w + " 延伸")
        else: err(w, f"不認得的段落 @{name}")
    if not (d["voc"] and d["les"] and d["err"]): err(w, "缺 @voc、@les 或 @err")
    return d


def unit(path):
    w = os.path.relpath(path, SRC); head, secs = sections(path); out = {"id": os.path.basename(path)[:-4], "quiz": [], "test": None}
    for name, ls in secs:
        k, _, rest = name.partition(" "); p = [x.strip() for x in rest.split("|")]
        if k == "quiz" and len(p) == 4:
            q = {"n": int(p[0]), "w": int(p[1]), "scope": p[2], "mods": p[3].split(), "qs": questions(ls, f"{w} Quiz {p[0]}")}
            if [x["p"] for x in q["qs"]] != [15, 15, 15, 15, 20, 20]: err(w, f"Quiz {p[0]} 配分要是 15 15 15 15 20 20")
            out["quiz"].append(q)
        elif k == "test" and len(p) == 4:
            out["test"] = {"name": p[0], "w": int(p[1]), "scope": p[2], "crit": p[3], "qs": questions(ls, f"{w} 單元考")}
        else: err(w, f"段落格式不對 @{name}")
    if not out["test"]: err(w, "沒有單元考")
    return out


def main():
    load_zh()
    only = [a.replace("\\", "/") for a in sys.argv[1:] if not a.startswith("--")]
    if "--check" in sys.argv:
        for p in only: (unit if re.search(r"/U[\d-]+\.txt$", p) else module)(p)
    else:
        index = {}   # 總覽頁「本週小考」用：[代號, 週次, 範圍]
        for g in ("G7", "G8", "G9"):
            fs = sorted(glob.glob(f"{SRC}/{g}/*.txt"))
            ms, us = {}, {}
            for f in fs:
                if re.match(r"U[\d-]+\.txt$", os.path.basename(f)): u = unit(f); us[u["id"]] = u
                else: m = module(f); ms[m["code"]] = m
            with open(f"{OUT}/{g}.js", "w", encoding="utf-8", newline="\n") as fo:
                fo.write(f"// 建置產物，不要手改；來源在 school/study/src/{g}/\n(window.STUDY??={{}}).{g}=" + json.dumps({"mods": ms, "units": us}, ensure_ascii=False, separators=(",", ":")) + ";\n")
            index[g] = {i: [[f"q{q['n']}", q["w"], q["scope"]] for q in u["quiz"]] + [["test", u["test"]["w"], u["test"]["scope"]]] for i, u in us.items() if u["test"]}
            print(g, len(ms), "章", sum(len(u["quiz"]) for u in us.values()), "份小考", sum(bool(u["test"]) for u in us.values()), "份單元考")
        with open(f"{OUT}/index.js", "w", encoding="utf-8", newline="\n") as fo:
            fo.write("// 建置產物\nwindow.STUDY_INDEX=" + json.dumps(index, ensure_ascii=False, separators=(",", ":")) + ";\n")
    if "--missing" in sys.argv: print("\n".join(f"{w}\t{s}" for s, w in MISSING.items())); return
    if MISSING: err(next(iter(MISSING.values())), f"有 {len(MISSING)} 句題目沒有中文對照（列出：--missing）：{next(iter(MISSING))[:60]}")
    if errors: print("\n".join(errors)); sys.exit(f"{len(errors)} 個問題")
    print("檢查通過")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main()
