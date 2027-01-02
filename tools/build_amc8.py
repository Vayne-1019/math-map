"""AMC 8 四領域內容：amc8/src/*.txt → amc8/course.js（math-map.html 的 #amc8）。

amc8/src/<A|N|C|G>.txt 一個領域一檔：
  %domain <代號> <名稱>        下一行「目標 …」
  %topic <觀念名稱>            後面每行一個欄位：
                               小例（可多行，從最小的例子一步一步看懂）、重點（可多行）、原因、注意（可多行，常見錯誤）
                               例題、習題：各可多題，每題後面接自己的 英文、附圖、提示、步驟（可多行）、答案、驗算
                               講義／練習（題號，用空格隔開；第 21～25 題自動移到「挑戰」）
  驗算是一行 Python 判斷式，建置時要成立，不會放上網頁（可用 math、F＝Fraction、C＝math.comb、P＝itertools）
  %words                       單字表：英文 | 中文 | 說明
amc8/src/problems-<領域>.txt 題目：
  %q <年>-<題號>               後面每行一個欄位：領域、中文、英文、提示、步驟（可多行）、答案、選項、單字、附圖（svg 一行）

數學用 $…$，附圖顏色只用變數（--fg、--surface、--g1…），深色模式才看得清楚。
用法：python -I tools/build_amc8.py（只檢查一個領域加 --check N），再 python -I tools/stamp.py
"""
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "amc8", "src")
MULTI = {"重點", "步驟", "小例", "注意"}
Q_KEYS = {"領域", "中文", "英文", "提示", "步驟", "答案", "選項", "單字", "附圖"}
T_KEYS = {"小例", "重點", "原因", "注意", "講義", "練習"}
E_KEYS = {"例題", "習題", "英文", "附圖", "提示", "步驟", "答案", "驗算"}
ENV = {"math": math, "F": Fraction, "C": math.comb, "P": itertools}


def fields(lines, keys, where):
    out = {}
    for line in lines:
        k, _, v = line.partition(" ")
        assert k in keys and v, (where, line[:60])
        if k in MULTI:
            out.setdefault(k, []).append(v)
        else:
            assert k not in out, (where, "欄位重複", k)
            out[k] = v
    for v in out.values():
        for s in v if isinstance(v, list) else [v]:
            assert s.count("$") % 2 == 0, (where, "$ 沒有成對", s[:80])
            assert not re.search(r"#[0-9a-fA-F]{3,6}\b|binom|計數", s), (where, "寫死的顏色或不用的寫法", s[:80])
    return out


def topic(lines, name):
    """把觀念的各行分成：觀念自己的欄位，和一題一題的例題、習題。"""
    own, items = [], []
    for line in lines:
        k = line.partition(" ")[0]
        if k in ("例題", "習題"):
            items.append([line])
        elif k in E_KEYS:
            assert items, (name, "要接在例題或習題後面", line[:60])
            items[-1].append(line)
        else:
            own.append(line)
    ex, ho = [], []
    for it in items:
        f = fields(it, E_KEYS, name)
        kind = "例題" if "例題" in f else "習題"
        assert all(k in f for k in ("英文", "步驟", "答案", "驗算")), (name, "少欄位", it[0][:60])
        assert eval(f["驗算"], dict(ENV)) is True, (name, "驗算不成立", it[0][:60])
        (ex if kind == "例題" else ho).append({"zh": f[kind], "en": f["英文"], "st": f["步驟"], "ans": f["答案"], "hint": f.get("提示", ""), "fig": f.get("附圖", "")})
    return fields(own, T_KEYS, name), ex, ho


def blocks(name):
    text = open(os.path.join(SRC, name), encoding="utf-8").read()
    for b in re.split(r"^%", text, flags=re.M)[1:]:
        lines = [x for x in b.split("\n") if x.strip()]
        kind, _, arg = lines[0].partition(" ")
        yield kind, arg, lines[1:]


def main():
    only = sys.argv[2] if sys.argv[1:2] == ["--check"] else ""
    ds = only or "ANCG"
    qs = {}
    for _, no, lines in (b for d in ds for b in blocks(f"problems-{d}.txt")):
        f = fields(lines, Q_KEYS, no)
        assert no not in qs, ("題號重複", no)
        qs[no] = {"no": no, "d": f["領域"], "zh": f["中文"], "en": f["英文"], "hint": f["提示"], "st": f["步驟"], "ans": f["答案"],
                  "w": [x.split("=", 1) for x in f["單字"].split("；")] if "單字" in f else [], "fig": f.get("附圖", "")}
    out, used = [], []
    for d in ds:
        dom = {"d": d, "topics": [], "words": []}
        for kind, arg, lines in blocks(d + ".txt"):
            if kind == "domain":
                assert arg[0] == d
                dom["name"], dom["goal"] = arg[2:], lines[0].split(" ", 1)[1]
            elif kind == "topic":
                f, ex, ho = topic(lines, arg)
                l, r = f.get("講義", "").split(), f.get("練習", "").split()
                hard = [n for n in l + r if int(n.split("-")[1]) > 20]
                t = {"name": arg, "sm": f.get("小例", []), "pts": f["重點"], "why": f.get("原因", ""), "no": f.get("注意", []), "ex": ex, "ho": ho,
                     "lec": [n for n in l if n not in hard], "prac": [n for n in r if n not in hard], "ext": hard}
                for n in l + r:
                    assert qs[n]["d"] == d, (arg, n, "領域不同")
                used += l + r
                dom["topics"].append(t)
            else:
                dom["words"] = [[x.strip() for x in line.split(" | ")] for line in lines]
        out.append(dom)
    assert len(used) == len(set(used)) and set(used) == set(qs), ("題目重複或漏放", sorted(set(qs) - set(used)))
    if only:
        for t in (t for x in out for t in x["topics"]):
            print(t["name"], "小例", len(t["sm"]), "例題", len(t["ex"]), "練習", len(t["ho"]), "講義", *t["lec"], "｜歷屆", *t["prac"], "｜挑戰", *t["ext"])
        return
    with open(os.path.join(ROOT, "amc8", "course.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write("window.AMC8=" + json.dumps({"domains": out, "q": qs}, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("amc8/course.js ", "、".join(f"{x['name']} {len(x['topics'])} 個觀念 {sum(q['d'] == x['d'] for q in qs.values())} 題" for x in out))
    print("自編例題", sum(len(t["ex"]) for x in out for t in x["topics"]), "自編練習", sum(len(t["ho"]) for x in out for t in x["topics"]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
