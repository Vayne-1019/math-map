"""AMC 8 四領域內容：amc8/src/*.txt → amc8/course.js（math-map.html 的 #amc8）。

amc8/src/<A|N|C|G>.txt 一個領域一檔：
  %domain <代號> <名稱>        下一行「目標 …」
  %topic <觀念名稱>            後面每行一個欄位：重點（可多行）、原因、例題、英文、步驟（可多行）、
                               講義／練習／延伸（題號，用空格隔開）
  %words                       單字表：英文 | 中文 | 說明
amc8/src/problems.txt 題目：
  %q <年>-<題號>               後面每行一個欄位：領域、中文、英文、提示、步驟（可多行）、答案、選項、單字、附圖（svg 一行）

數學用 $…$，附圖顏色只用變數（--fg、--surface、--g1…），深色模式才看得清楚。
用法：python -I tools/build_amc8.py，再 python -I tools/stamp.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "amc8", "src")
MULTI = {"重點", "步驟"}
Q_KEYS = {"領域", "中文", "英文", "提示", "步驟", "答案", "選項", "單字", "附圖"}
T_KEYS = {"重點", "原因", "例題", "英文", "步驟", "講義", "練習", "延伸"}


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


def blocks(name):
    text = open(os.path.join(SRC, name), encoding="utf-8").read()
    for b in re.split(r"^%", text, flags=re.M)[1:]:
        lines = [x for x in b.split("\n") if x.strip()]
        kind, _, arg = lines[0].partition(" ")
        yield kind, arg, lines[1:]


def main():
    qs = {}
    for _, no, lines in blocks("problems.txt"):
        f = fields(lines, Q_KEYS, no)
        assert no not in qs, ("題號重複", no)
        qs[no] = {"no": no, "d": f["領域"], "zh": f["中文"], "en": f["英文"], "hint": f["提示"], "st": f["步驟"], "ans": f["答案"],
                  "w": [x.split("=", 1) for x in f["單字"].split("；")] if "單字" in f else [], "fig": f.get("附圖", "")}
    out, used = [], []
    for d in "ANCG":
        dom = {"d": d, "topics": [], "words": []}
        for kind, arg, lines in blocks(d + ".txt"):
            if kind == "domain":
                assert arg[0] == d
                dom["name"], dom["goal"] = arg[2:], lines[0].split(" ", 1)[1]
            elif kind == "topic":
                f = fields(lines, T_KEYS, arg)
                t = {"name": arg, "pts": f["重點"], "why": f.get("原因", ""), "ex": {"zh": f["例題"], "en": f["英文"], "st": f["步驟"]}}
                for key, name in (("lec", "講義"), ("prac", "練習"), ("ext", "延伸")):
                    t[key] = f.get(name, "").split()
                    for n in t[key]:
                        assert qs[n]["d"] == d, (arg, n, "領域不同")
                    used += t[key]
                dom["topics"].append(t)
            else:
                dom["words"] = [[x.strip() for x in line.split(" | ")] for line in lines]
        out.append(dom)
    assert len(used) == len(set(used)) and set(used) == set(qs), ("題目重複或漏放", sorted(set(qs) - set(used)))
    with open(os.path.join(ROOT, "amc8", "course.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write("window.AMC8=" + json.dumps({"domains": out, "q": qs}, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("amc8/course.js ", "、".join(f"{x['name']} {len(x['topics'])} 個觀念 {sum(q['d'] == x['d'] for q in qs.values())} 題" for x in out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
