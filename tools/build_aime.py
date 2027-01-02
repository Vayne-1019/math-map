"""把 aime/src/ 組成網站裡的 AIME 專題（#aime，資料檔 aime/course.js）。

  aime/src/<單元>.html   觀念與證明；[[12]] 表示第 12 題接在這裡
  aime/src/problems.py   第 1–18 題的題目、提示、答案、另解
  aime/src/handout.txt   第 1–18 題的分步詳解：@@ 題號，之後和 bank/*.txt 一樣用「# 步驟標題」「圖 名稱」；附圖在 figs.py 和 bankfigs/handout.py
  aime/src/figs.py       附圖（座標由題目條件算出並檢查）
  aime/src/lesson<N>.txt 第 N 堂課：@ 代號 | 小節名稱；<li>觀念</li>；{{單元|觀念開頭幾個字}} 引用單元的觀念；[[題號]]；練習 題號 題號；
                         單獨一行「=== 補充」之前照講義排（先重點、後題目，題號連續），之後是補充，放在頁面最下面
  aime/src/bank/*.txt    第 19 題起的題目，一小節一檔，格式見 read_bank()；要加題就加在這裡，再到 lesson<N>.txt 放題號
  aime/src/bankfigs/*.py 這些題目的附圖：F['名稱']=svg(...)，可直接用 figs.py 的 V、svg、circ
  aime/src/vocab.txt     數學單字表

網站上由 math-map.html 的 viewAime／viewAimeUnit 顯示，版面和 AMC 10／12 相同；aime/index.html 只負責把舊網址轉過去。
CSS、card()、page() 給本機的上課講義用（沿用 AIME 上課講義的版面），不要另做一套。
用法：python -I tools/build_aime.py，再 python -I tools/stamp.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "aime", "src")
sys.dont_write_bytecode = True
sys.path.insert(0, SRC)
import problems  # noqa: E402

UNITS = [("bijection", "組合", "組合：一一對應（bijection）"), ("trig", "三角與複數", "三角函數與複數"),
         ("centers", "五心", "三角形的五心"), ("circle", "圓", "圓與圓冪"),
         ("algebra", "代數", "代數與數列"), ("numbers", "數論", "數論：次方的循環")]

CSS = r'''
:root{color-scheme:light;--bg:#fafaf7;--ink:#1d2433;--mut:#5b6476;--sub:#3b4760;--line:#e3e6ec;--card:#fff;--btn:#1d2433;--btnt:#fff;--pre:#eef3ff;--preb:#c9d6f5;--pfb:#8aa0d6;--use:#c2410c;--green:#0f6a52;--red:#c2410c;--chip:#cfd5df;--hs:#fff1e6;--hsb:#f3b98a;--cell:#e9e3d6}
:root[data-theme=dark]{color-scheme:dark;--bg:#11151c;--ink:#e5e9f0;--mut:#9aa4b5;--sub:#b8c2d3;--line:#2b3441;--card:#19202a;--btn:#dfe5ef;--btnt:#11151c;--pre:#1a2438;--preb:#31436a;--pfb:#6f88c4;--use:#f0a06c;--green:#62cfae;--red:#f0956c;--chip:#3a4555;--hs:#3a2a1e;--hsb:#7a5233;--cell:#8b8678}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;font:16px/1.75 "Noto Sans TC","Microsoft JhengHei",sans-serif;color:var(--ink);background:var(--bg)}
a{color:inherit}header.top{max-width:900px;margin:0 auto;padding:10px 20px 2px;min-height:50px;display:flex;gap:6px 18px;align-items:center;flex-wrap:wrap}header.top a{text-decoration:none;color:var(--mut)}header.top a:first-child{font-weight:700;color:var(--ink)}header.top a:hover{text-decoration:underline}
.wrap{max-width:900px;margin:0 auto;padding:0 20px 80px}
h1{font-size:26px;line-height:1.4;margin:14px 0 2px}.lead{margin:0 0 6px;color:var(--mut)}
.tabs{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--chip);display:flex;gap:28px;padding-top:8px;overflow-x:auto}
.tabs button{border:0;background:none;font:inherit;font-size:19px;padding:8px 2px;color:var(--mut);cursor:pointer;border-bottom:3px solid transparent;white-space:nowrap}
.tabs button.on{color:var(--ink);font-weight:700;border-color:var(--ink)}
button:focus-visible,summary:focus-visible,a:focus-visible{outline:2px solid var(--use);outline-offset:2px}
.pane{display:none}.pane.on{display:block}
h2{font-size:21px;margin:28px 0 8px;border-bottom:2px solid var(--ink);padding-bottom:4px}.tm{font-size:14px;color:var(--mut);font-weight:400;margin-right:10px}
.pre{background:var(--pre);border:1px solid var(--preb);border-radius:8px;padding:8px 16px;margin:10px 0}.pre>ul{padding-left:20px;margin:4px 0}.pre>ul>li{margin:8px 0}
.pf{background:var(--card);border-left:3px solid var(--pfb);padding:6px 12px;margin:6px 0 10px;font-size:15.5px}.clr{clear:both}
.fig{float:right;max-width:42%;height:auto;margin:0 0 4px 10px}.fig text{font:italic 14px Georgia,serif;fill:var(--ink)}.fig text.s{fill:var(--use)}
article{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 16px;margin:12px 0;scroll-margin-top:70px}
article header{display:flex;gap:4px 12px;align-items:baseline;flex-wrap:wrap}.hw{background:var(--btn);color:var(--btnt);border-radius:4px;padding:0 8px;font-size:14px}.use{color:var(--use);font-size:14.5px}
.tools{font-size:13px;color:var(--mut);margin:2px 0 6px}.tool{display:inline-block;border:1px solid var(--chip);border-radius:4px;padding:0 6px;margin-right:4px}
.en{font-family:Georgia,"Times New Roman",serif;color:var(--sub);border-left:3px solid var(--preb);padding-left:10px}.zh{margin-top:6px}
details{margin-top:8px}summary{cursor:pointer;display:inline-block;background:var(--btn);color:var(--btnt);border-radius:6px;padding:2px 12px;font-size:14px}.zhd>summary{background:var(--card);color:var(--ink);border:1px solid var(--mut)}.zhd ol{margin:6px 0;padding-left:24px}
.sol{margin-top:6px;border-top:1px dashed var(--chip);padding-top:6px}.sol p{margin:6px 0}.sol p.st{font-weight:700;margin:16px 0 4px}.sol ul{margin:4px 0;padding-left:22px}.ans{color:var(--green)}
figure{margin:12px auto;text-align:center}figure svg{max-width:100%;height:auto}figcaption{font-size:14px;color:var(--mut)}
.katex-display{overflow-x:auto;overflow-y:hidden;padding:2px 0}
@media(max-width:600px){header.top{padding:8px 12px 0}.wrap{padding:0 12px 60px}.tabs{gap:18px}.tabs button{font-size:17px;min-height:44px}article{padding:10px 12px}.pre{padding:6px 10px}.fig{float:none;display:block;max-width:100%;margin:0 auto 6px}.theme-btn span{display:none}}
@media print{.tabs,header.top{display:none}.pane{display:block}article{break-inside:auto}}
'''

JS = r'''
const opt={delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false},done={};
const ids=[...document.querySelectorAll('.pane')].map(p=>p.id);
function show(){
  let t=location.hash.slice(1),el=t&&document.getElementById(t),p=el&&el.closest('.pane');if(!p)p=document.getElementById(ids[0]);
  document.querySelectorAll('.tabs button').forEach(b=>{const on=b.dataset.t===p.id;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
  document.querySelectorAll('.pane').forEach(q=>q.classList.toggle('on',q===p));
  if(window.renderMathInElement&&!done[p.id]){done[p.id]=1;renderMathInElement(p,opt)}
  if(el&&el!==p)el.scrollIntoView();
}
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{history.replaceState(null,'','#'+b.dataset.t);show();scrollTo(0,0)});
addEventListener('hashchange',show);
addEventListener('beforeprint',()=>{document.querySelectorAll('.pane').forEach(p=>{if(!done[p.id]){done[p.id]=1;renderMathInElement(p,opt)}});document.querySelectorAll('details').forEach(d=>d.open=true)});
show();
'''


def card(p, label="第 %d 題", extra="", en=""):
    """一題的卡片。en 有給時（本機備課用）放英文原題，中文收進「看中文」。"""
    q = f'<div class="zh">{p["q"]}</div>'
    if en:
        q = f'<div class="en">{en}</div><details class="zhd"><summary>看中文</summary>{q}</details>'
    chips = "".join(f'<span class="tool">{t}</span>' for t in problems.TOOLS[p["no"]])
    asks = "".join(f"<li>{a}</li>" for a in p["ask"])
    src = p["src"]
    return (f'<article id="p{p["no"]}"><header><span class="hw">{label % p["no"]}</span><b>{src}</b><span class="use">{p["topic"]}</span>{extra}</header>'
            f'<div class="tools">用到：{chips}</div>{q}{p["fig"] if p["figq"] else ""}'
            f'<details class="zhd"><summary>看提示</summary><ol>{asks}</ol></details>'
            f'<details><summary>看解答</summary><div class="sol"><b class="ans">答案：{p["ans"]:03d}</b>'
            f'{"" if p["figq"] else p["fig"]}{p["sol"]}{p["more"]}</div></details></article>')


def units(render, times=None):
    """回傳 (分頁按鈕, 各單元內容)。render(題號) 給出題目卡片。"""
    read_handout()
    tabs, panes, seen = "", "", []
    for key, short, name in UNITS:
        s = open(os.path.join(SRC, key + ".html"), encoding="utf-8").read().strip()

        def put(m):
            seen.append(int(m[1]))
            return "</ul></div>" + render(int(m[1])) + '<div class="pre"><ul>'
        s = re.sub(r"\s*\[\[(\d+)\]\]\s*", put, f'<div class="pre">{s}</div>')
        s = re.sub(r'<div class="pre">(?:\s*<ul>\s*</ul>\s*|\s*<ul>\s*)</div>', "", s)
        s = s.replace("</ul></div></ul></div>", "</ul></div>")
        tm = f'<span class="tm">{times[key]}</span>' if times else ""
        tabs += f'<button type="button" data-t="{key}">{short}</button>'
        panes += f'<div class="pane" id="{key}"><section><h2>{tm}{name}</h2>{s}</section></div>\n'
    assert sorted(seen) == sorted(problems.PR), ("題目沒有剛好各出現一次", seen)
    return tabs, panes


def page(title, top, intro, tabs, panes):
    return f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex, nofollow">
{top}<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" onload="show()"></script>
<style>{CSS}</style></head>
<body>
{intro}<div class="tabs" role="group" aria-label="單元">{tabs}</div>
{panes}</div>
<script>{JS}</script>
</body></html>
'''


DOMAIN = {"bijection": "C", "trig": "A", "centers": "G", "circle": "G", "algebra": "A", "numbers": "N"}
ORDER = ["algebra", "trig", "numbers", "bijection", "centers", "circle"]  # 和全站相同：代數、數論、組合、幾何
REDIRECT = """<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><title>AIME</title>
<script>location.replace('../math-map.html#aime'+(location.hash?'-'+location.hash.slice(1):''))</script></head>
<body><a href="../math-map.html#aime">AIME</a></body></html>
"""


def top_items(ul):
    """取出最外層的 <li>（觀念裡面可能還有小清單）。"""
    out, depth, start = [], 0, 0
    for m in re.finditer(r"<(/?)li>", ul):
        if not m[1]:
            if depth == 0:
                start = m.end()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append(ul[start:m.start()].strip())
    assert depth == 0, "li 沒有成對"
    return out


def concept(li):
    """一則觀念 → {title, body}；證明收進「證明」。"""
    title = ""
    m = re.match(r"<b>((?:(?!</b>).)*)</b>：", li)
    if m:
        title, li = m[1], li[m.end():]
    n = li.count('<div class="pf">')
    li = li.replace('<div class="clr"></div>', "")
    li, k = re.subn(r'<div class="pf">((?:(?!<div|</div>).)*)</div>',
                    lambda x: "<details><summary>證明</summary><div>" + x[1].replace("<b>證明</b>　", "", 1) + "</div></details>", li, flags=re.S)
    assert n == k, ("證明區塊裡有別的 div", li[:80])
    return {"title": title, "body": li}


def course():
    read_handout()
    names, out, seen = {k: (s, n) for k, s, n in UNITS}, [], []
    for key in ORDER:
        s = open(os.path.join(SRC, key + ".html"), encoding="utf-8").read()
        parts = []
        for bit in re.split(r"(\[\[\d+\]\])", s):
            m = re.fullmatch(r"\[\[(\d+)\]\]", bit)
            if not m:
                parts += [concept(x) for x in top_items(bit)]
                continue
            p = problems.PR[int(m[1])]
            seen.append(p["no"])
            parts.append({"no": p["no"], "src": p["src"], "topic": p["topic"], "tools": problems.TOOLS[p["no"]],
                          "q": p["q"] + (p["fig"] if p["figq"] else ""), "ask": p["ask"], "ans": f'{p["ans"]:03d}',
                          "sol": ("" if p["figq"] else p["fig"]) + p["sol"] + p["more"]})
        out.append({"key": key, "domain": DOMAIN[key], "short": names[key][0], "name": re.sub("^(組合|數論)：", "", names[key][1]), "parts": parts})
    assert sorted(seen) == sorted(problems.PR), ("題目沒有剛好各出現一次", seen)
    return out


def read_figs():
    import figs
    out = {}
    for path in sorted(glob.glob(os.path.join(SRC, "bankfigs", "*.py"))):
        env = {k: v for k, v in vars(figs).items() if not k.startswith("__")}
        env.update(F={}, CHK=[])
        exec(compile(open(path, encoding="utf-8").read(), path, "exec"), env)
        assert all(env["CHK"]), ("附圖座標檢查沒過", path, env["CHK"])
        assert not set(out) & set(env["F"]), ("附圖名稱重複", path)
        out.update(env["F"])
    return out


def block(text, figs):
    """空行分段；整段是 HTML 或 $$ 算式就照放，單獨一行「圖 名稱」換成附圖，其他包成 <p>。"""
    out = ""
    for b in re.split(r"\n\s*\n", text.strip()):
        b = b.strip()
        m = re.fullmatch(r"圖 (\S+)", b)
        out += figs[m[1]] if m else b if re.match(r"<(p|ul|ol|table|div|figure|details)\b|\$\$", b) else f"<p>{b}</p>" if b else ""
    return out


def steps_html(steps, figs):
    return "".join(f'<p class="st">第 {i} 步　{t}</p>{block(b, figs)}' for i, (t, _, b) in enumerate((x.partition("\n") for x in steps), 1))


def read_handout():
    """handout.txt 的分步詳解接到 problems.PR。"""
    if "sol" in problems.PR[1]:
        return
    import figs
    pics = {**figs.F, **read_figs()}
    for raw in re.split(r"(?m)^@@ ", open(os.path.join(SRC, "handout.txt"), encoding="utf-8").read())[1:]:
        no, _, body = raw.partition("\n")
        pre, *steps = re.split(r"(?m)^# ", body)
        assert not pre.strip() and steps and "sol" not in problems.PR[int(no)], ("詳解格式不對或重複", no)
        problems.PR[int(no)]["sol"] = steps_html(steps, pics)
    assert all("sol" in p for p in problems.PR.values()), "有題目缺詳解"


def read_bank():
    """aime/src/bank/*.txt → {題號: 題目}。一題的格式：
    @@ 題號 | 出處 | 主題 | 用到的工具, 用逗號分開 | 答案
    題目（空行分段；「圖 名稱」放附圖）
    ? 提示（一行一個）
    # 步驟標題
    這一步的內容
    + 補充標題（可省略；放在詳解下面，另外收合，內容也可以用「# 步驟標題」）
    """
    figs, out = read_figs(), {}
    for path in sorted(glob.glob(os.path.join(SRC, "bank", "*.txt"))):
        for raw in re.split(r"(?m)^@@ ", open(path, encoding="utf-8").read())[1:]:
            head, _, body = raw.partition("\n")
            no, src, topic, tools, ans = [x.strip() for x in head.split(" | ")]
            no = int(no)
            assert no not in out and no not in problems.PR, ("題號重複", no, path)
            body, *extra = re.split(r"(?m)^\+ ", body)
            q, *steps = re.split(r"(?m)^# ", body)
            ask = re.findall(r"(?m)^\? (.+)$", q)
            q = re.sub(r"(?m)^\? .+$", "", q)
            assert steps and 0 <= int(ans) <= 999, ("缺詳解或答案", no)
            sol = steps_html(steps, figs)
            out[no] = {"no": no, "src": src, "topic": topic, "tools": [x.strip() for x in tools.split(",")],
                       "q": block(q, figs), "ask": ask, "ans": f"{int(ans):03d}", "sol": sol}
            if extra:
                assert len(extra) == 1, ("補充只能一段", no)
                title, _, text = extra[0].partition("\n")
                pre, *more = re.split(r"(?m)^# ", text)
                out[no]["note"] = {"title": title.strip(), "body": block(pre, figs) + steps_html(more, figs)}
    return out


def lessons(bank):
    """每堂課的小節。18 題單元題只放題號，網頁再去單元裡拿，不存兩份。"""
    ideas = {k: [x for b in re.split(r"\[\[\d+\]\]", open(os.path.join(SRC, k + ".html"), encoding="utf-8").read()) for x in top_items(b)] for k, _, _ in UNITS}
    out, seen = [], []

    def item(n):
        n = int(n)
        seen.append(n)
        return {"ref": n} if n in problems.PR else bank[n]

    def idea(m):
        hit = [x for x in ideas[m[1]] if re.sub(r"<[^>]+>", "", x.replace("<br>", "")).startswith(m[2].strip())]
        assert len(hit) == 1, ("單元裡找不到、或不只一則這樣開頭的觀念", m[0], len(hit))
        return "<li>" + hit[0] + "</li>"
    for path in sorted(glob.glob(os.path.join(SRC, "lesson*.txt"))):
        main, mark, extra = open(path, encoding="utf-8").read().partition("\n=== 補充\n")
        secs, n_main = [], len(re.findall(r"(?m)^@ ", main))
        for raw in re.split(r"(?m)^@ ", main + "\n" + extra)[1:]:
            head, _, body = raw.partition("\n")
            key, name = [x.strip() for x in head.split(" | ")]
            ex = re.search(r"(?m)^練習 (.+)$", body)
            body = re.sub(r"(?m)^練習 .+$", "", body)
            body = re.sub(r"\{\{(\w+)\|(.+?)\}\}", idea, body)
            parts = []
            for bit in re.split(r"(\[\[\d+\]\])", body):
                m = re.fullmatch(r"\[\[(\d+)\]\]", bit)
                parts += [item(m[1])] if m else [concept(x) for x in top_items(bit)]
            if mark and len(secs) < n_main:  # 照講義排：重點在上、講義題目在下
                assert [("no" in p or "ref" in p) for p in parts] == sorted(("no" in p or "ref" in p) for p in parts) and not ex, ("講義小節要先重點、後題目", key)
            secs.append({"key": key, "name": name, "parts": parts, "ex": [item(n) for n in ex[1].split()] if ex else []})
        les = {"no": int(re.search(r"lesson(\d+)", path)[1]), "secs": secs}
        if mark:
            les["main"] = n_main  # 前 n_main 節是講義，其餘是補充
        out.append(les)
    assert len(seen) == len(set(seen)) and not set(bank) - set(seen), ("課堂題目重複或漏放", sorted(set(bank) - set(seen)))
    return out


def vocab():
    out = []
    for line in open(os.path.join(SRC, "vocab.txt"), encoding="utf-8"):
        line = line.strip()
        if line.startswith("# "):
            out.append([line[2:], []])
        elif line:
            out[-1][1].append([x.strip() for x in line.split(" | ")])
    return out


def main():
    c = course()
    bank = read_bank()
    les = lessons(bank)
    with open(os.path.join(ROOT, "aime", "course.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write("window.AIME_COURSE=" + json.dumps(c, ensure_ascii=False, separators=(",", ":")) + ";\n")
        f.write("window.AIME_LESSONS=" + json.dumps(les, ensure_ascii=False, separators=(",", ":")) + ";\n")
        f.write("window.AIME_VOCAB=" + json.dumps(vocab(), ensure_ascii=False, separators=(",", ":")) + ";\n")
    with open(os.path.join(ROOT, "aime", "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(REDIRECT)
    print(f"aime/course.js  {len(problems.PR)} 題、{sum('body' in p for u in c for p in u['parts'])} 則觀念、{len(c)} 個單元；{len(les)} 堂課，另有 {len(bank)} 題")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
