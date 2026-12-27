"""檢查一篇文章：時間碼、引文、簡體字、中英文版連結是否一致。

python3 -I tools/check.py <slug> <來源檔>...       來源是逐字稿或文章（.txt、.vtt），不要放進 repo
python3 -I tools/check.py -v <slug> <來源檔>...    另外列出每個時間碼當時說了什麼（要有 <影片 ID>*.vtt）
"""
import html, os, re, sys

args = sys.argv[1:]
verbose = "-v" in args
slug, *sources = [a for a in args if a != "-v"]
LINK = r"\[([\d:]+)\]\(https://youtu\.be/([\w-]+)\?t=(\d+)\)"


def cues(path):
    out, t, last = [], 0, ""
    for line in open(path):
        m = re.match(r"(\d+):(\d+):(\d+)\.\d+ -->", line)
        if m:
            t = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
            continue
        line = html.unescape(re.sub(r"<[^>]+>", "", line)).strip()
        if line and line != last and not line.startswith(("WEBVTT", "Kind:", "Language:")):
            out.append((t, line))
            last = line
    return out


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", re.sub(r"[’']", "", text.lower())).strip()


vtt = {p: cues(p) for p in sources if p.endswith(".vtt")}
texts = [" ".join(l for _, l in c) for c in vtt.values()]
texts += [re.sub(r"[\[(]\d+:\d+(:\d+)?[\])]", " ", open(p).read()) for p in sources if not p.endswith(".vtt")]
source = " ".join(norm(t) for t in texts)

links, failed = {}, False
for lang in ("zh", "en"):
    path = f"_interviews/{lang}/{slug}.md"
    if not os.path.exists(path):
        print(lang, "沒有這個檔案")
        continue
    s = open(path).read()
    found = re.findall(LINK, s)
    links[lang] = sorted(re.findall(r"\]\((https?://[^)]+)\)", s))
    secs = lambda a: sum(int(x) * 60**k for k, x in enumerate(reversed(a.split(":"))))
    wrong = [f for f in found if secs(f[0]) != int(f[2])]
    quotes = re.findall(r'^> [「"“]([A-Za-z].*?)[」"”]\s*$', s, re.M)
    missing = [q for q in quotes if not all(norm(part) in source for part in re.split(r"\.\.\.|…", q))]
    simplified = {c for c in s if "\u4e00" <= c <= "\u9fff" and not c.encode("big5", "ignore")}
    print(f"{lang}: {len(found)} 個時間碼，標示跟秒數不合：{wrong or '無'}；"
          f"{len(quotes)} 段引文，來源裡找不到：{missing or '無'}；非繁體字：{simplified or '無'}")
    failed |= bool(wrong or missing or simplified)
    if verbose and lang == "zh":
        for label, video, t in found:
            for p, c in vtt.items():
                if video in p:
                    print(f"  [{label}]", " ".join(l for x, l in c if int(t) - 3 <= x <= int(t) + 20))
if len(links) == 2:
    same = links["zh"] == links["en"]
    print("中英文版的連結", "一致" if same else f"不一致：{set(links['zh']) ^ set(links['en']) or '次數不同'}")
    failed |= not same
sys.exit(failed)
