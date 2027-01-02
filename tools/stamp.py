"""在 math-map.html 寫入各資料檔的版本號，避免瀏覽器沿用舊快取。

GitHub Pages 會讓檔案快取 10 分鐘，網址不變時瀏覽器可能一直拿舊的 books/*.js。
這支程式依每個檔案的內容算出短雜湊：
  - <script src="curric.js"> 這類固定載入的檔案，改成 curric.js?v=<雜湊>
  - 延遲載入的檔案（books/*.js、bank/zh.js），寫進 const DATA_V = {...}，need() 載入時加上 ?v=
  - school/ 各頁載入的 nav.js、hub/*.js、study/*.js，同樣加上 ?v=<雜湊>
內容沒變，雜湊就不變，快取照常有效。

用法：python -I tools/stamp.py   （build_books.py 結束時會自動執行）
"""
import glob
import hashlib
import json
import os
import re
import sys

PAGE = "math-map.html"
STATIC = ["theme.js", "curric.js", "board.js"]
SCHOOL = ["school/index.html", "school/study.html", "school/calculus.html", "own/angle-c.html"]
LAZY = sorted(glob.glob("books/*.js")) + ["bank/zh.js", "amc/course.js", "amc8/course.js", "aime/course.js", "school/hub/contests.js"]


def short_hash(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:10]


def main():
    s = open(PAGE, encoding="utf-8").read()
    for name in STATIC:
        if os.path.exists(name):
            s = re.sub(r'<script src="%s(\?v=[0-9a-f]*)?"></script>' % re.escape(name),
                       '<script src="%s?v=%s"></script>' % (name, short_hash(name)), s)
    lazy = {p.replace(os.sep, "/"): short_hash(p) for p in LAZY if os.path.exists(p)}
    line = "const DATA_V = " + json.dumps(lazy, ensure_ascii=False) + ";"
    s, n = re.subn(r"^const DATA_V = .*;$", line.replace("\\", "\\\\"), s, flags=re.M)
    if n != 1:
        sys.exit("math-map.html 裡找不到 const DATA_V = ...; 這一行")
    open(PAGE, "w", encoding="utf-8", newline="").write(s)
    for page in SCHOOL:
        h = open(page, encoding="utf-8", newline="").read()
        h = re.sub(r'<script src="((?:\.\./|hub/|study/)?\w+\.js)(?:\?v=[0-9a-f]*)?"></script>',
                   lambda m: '<script src="%s?v=%s"></script>' % (m[1], short_hash(os.path.join(os.path.dirname(page), m[1]))), h)
        h = re.sub(r'href="site\.css(?:\?v=[0-9a-f]*)?"', 'href="site.css?v=%s"' % short_hash("school/site.css"), h)
        open(page, "w", encoding="utf-8", newline="").write(h)
    print(f"{PAGE}  版本號已更新（{len(lazy)} 個延遲載入檔、{len(STATIC)} 個固定載入檔）")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
