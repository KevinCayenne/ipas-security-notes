"""從 tools/terms.txt 產生 glossary.md，並更新每章的「本章名詞」與內文連結。

用法：python3 tools/build_glossary.py
可重複執行；講義內容改過之後再跑一次就好。
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEAD = "## 本章名詞"


def anchor(name: str) -> str:
    return "t-" + re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", name.lower()).strip("-")


def load():
    terms = []
    for line in (ROOT / "tools/terms.txt").read_text("utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        name, full, zh, plain, label, url, chapters = line.split(" ~ ")
        terms.append(dict(name=name, full=full, zh=zh, plain=plain, label=label, url=url,
                          chapters=[int(c) for c in chapters.split(",")]))
    return terms


def lectures():
    return {int(p.name[:2]): p for d in ("planning", "defense") for p in sorted((ROOT / d).glob("[0-9][0-9]-*.md"))}


def pattern(name: str) -> re.Pattern:
    if re.search(r"[\u4e00-\u9fff]", name):
        return re.compile(re.escape(name))
    tail = r"(?! 2\b)" if name == "SOC" else ""
    return re.compile(r"(?<![A-Za-z0-9/&_.\-])" + re.escape(name) + r"(?![A-Za-z0-9_&/\-])" + tail)


# 這些片段裡面不加連結：行內程式碼、既有連結、網址
SKIP = re.compile(r"`[^`]*`|\[[^\]]*\]\([^)]*\)|<https?://[^>]+>|https?://\S+")


def link_first(lines, term):
    pat, target = pattern(term["name"]), f"../glossary.md#{anchor(term['name'])}"
    fenced = False
    for i, line in enumerate(lines):
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced or line.startswith("#") or line.startswith("> 整理日期"):
            continue
        blocked = [m.span() for m in SKIP.finditer(line)]
        for m in pat.finditer(line):
            if any(a <= m.start() < b for a, b in blocked):
                continue
            lines[i] = f"{line[:m.start()]}[{term['name']}]({target}){line[m.end():]}"
            return True
    return False


def update_lecture(path, number, terms):
    text = path.read_text("utf-8")
    text = re.sub(rf"^{HEAD}\n.*?(?=^## )", "", text, flags=re.S | re.M)
    text = re.sub(r"\[([^\]]+)\]\(\.\./glossary\.md#t-[^)]*\)", r"\1", text)
    mine = [t for t in terms if number in t["chapters"]]
    lines = text.split("\n")
    # 名稱長的先處理，避免 SOC 吃掉 SOC 2
    missing = [t["name"] for t in sorted(mine, key=lambda t: -len(t["name"])) if not link_first(lines, t)]
    rows = [f"| **{t['name']}** | {t['full']}<br>{t['zh']} | {t['plain']} | [{t['label']}]({t['url']}) |" for t in mine]
    block = "\n".join([HEAD, "", "不用先背，讀到不懂的縮寫再回來查。內文第一次出現時可以點連結到[名詞總表](../glossary.md)。", "",
                       "| 名詞 | 全名與中文 | 白話說明 | 參考 |", "| --- | --- | --- | --- |", *rows, "", ""])
    text = "\n".join(lines)
    at = re.search(r"^## ", text, re.M).start()
    path.write_text(text[:at] + block + text[at:], "utf-8")
    return missing


def main():
    terms, files = load(), lectures()
    names = [t["name"] for t in terms]
    assert len(names) == len(set(names)), "名詞重複"
    for n, p in files.items():
        missing = update_lecture(p, n, terms)
        print(n, p.name, sum(n in t["chapters"] for t in terms), "未出現在內文：" + "、".join(missing) if missing else "")
    out = ["# 名詞總表", "", "[← 回目錄](README.md)", "",
           f"共 {len(terms)} 個縮寫和專有名詞，依英文字母排序。用瀏覽器的搜尋（Ctrl 或 Cmd 加 F）最快。", "",
           "| 名詞 | 全名與中文 | 白話說明 | 講義 | 參考 |", "| --- | --- | --- | --- | --- |"]
    for t in sorted(terms, key=lambda t: (bool(re.match(r"[\u4e00-\u9fff]", t["name"])), t["name"].lower())):
        ch = "、".join(f"[{c}]({files[c].relative_to(ROOT)})" for c in t["chapters"])
        out.append(f"| <a id=\"{anchor(t['name'])}\"></a>**{t['name']}** | {t['full']}<br>{t['zh']} | {t['plain']} | {ch} | [{t['label']}]({t['url']}) |")
    (ROOT / "glossary.md").write_text("\n".join(out) + "\n", "utf-8")
    print("glossary", len(terms))


if __name__ == "__main__":
    main()
