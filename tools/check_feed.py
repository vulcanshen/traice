"""檢查中英文 RSS：格式、每一則的內容是否完整、站內連結是否打得開。

python3 -I tools/check_feed.py <建好的網站資料夾>                      上線前
python3 -I tools/check_feed.py https://vulcanshen.github.io/traice    上線後
"""
import os, re, sys, time
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

SITE = "https://vulcanshen.github.io/traice"
base = sys.argv[1].rstrip("/")
live = base.startswith("http")
A = "{http://www.w3.org/2005/Atom}"
DATE = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(Z|[+-]\d\d:\d\d)"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=20).read()


def opens(url):
    if not live:
        path = base + url.split("#")[0][len(SITE):]
        return os.path.isfile(path) or os.path.isfile(os.path.join(path, "index.html"))
    try:
        return bool(fetch(url))
    except OSError:
        return False


failed = False
for name in ("feed.xml", "en/feed.xml"):
    bad, links, ids = [], set(), []
    try:
        root = ET.fromstring(fetch(f"{base}/{name}?t={int(time.time())}") if live else open(f"{base}/{name}", "rb").read())
    except (OSError, ET.ParseError) as e:
        print(f"{name}: 讀不到或格式錯誤：{e}")
        failed = True
        continue
    text = lambda node, tag: (node.findtext(A + tag) or "").strip()
    entries = root.findall(A + "entry")
    if root.tag != A + "feed" or not entries:
        bad.append("不是 Atom，或一則都沒有")
    if not re.fullmatch(DATE, text(root, "updated")):
        bad.append("整份的 updated 不對")
    for e in entries:
        title, body = text(e, "title"), text(e, "content")
        ids.append(text(e, "id"))
        link = e.find(A + "link")
        links |= {link.get("href") if link is not None else "", *re.findall(r'href="([^"]+)"', body)}
        for tag in ("title", "id", "summary", "content"):
            if not text(e, tag):
                bad.append(f"{title}：{tag} 是空的")
        for tag in ("published", "updated"):
            if not re.fullmatch(DATE, text(e, tag)):
                bad.append(f"{title}：{tag} 不對")
        if "<li>" not in body:
            bad.append(f"{title}：沒有問題、備註或主題清單")
        if re.search(r"[：:]\s*</p>\s*$|<li>\s*</li>|<(p|ul|ol|h2)>\s*</\1>", body):
            bad.append(f"{title}：有空的段落或清單")
        if re.search(r"\{\{|\{%|\{:|\]\(", body):
            bad.append(f"{title}：有沒轉換的語法")
    if len(ids) != len(set(ids)):
        bad.append("id 重複")
    bad += [f"不是完整網址：{u!r}" for u in links if not u.startswith("http")]
    inside = sorted(u for u in links if u.startswith(SITE))
    with ThreadPoolExecutor(8) as pool:
        bad += [f"打不開：{u}" for u, ok in zip(inside, pool.map(opens, inside)) if not ok]
    print(f"{name}: {len(entries)} 則，第一則「{text(entries[0], 'title') if entries else ''}」，{len(inside)} 個站內連結；問題：{'無' if not bad else ''}")
    for b in bad:
        print("  -", b)
    failed |= bool(bad)
sys.exit(failed)
