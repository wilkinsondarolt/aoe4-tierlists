"""Looks for new AoE4 patches and new tier list videos that the site doesn't have yet.

python3 .github/check_updates.py data            print what is new
python3 .github/check_updates.py data --issues   open one GitHub issue per new item (needs the gh CLI)

Closing an issue is enough to dismiss an item: it is never reported twice.
"""
import json, re, subprocess, sys, urllib.request, datetime as dt
import xml.etree.ElementTree as ET

CHANNELS = {
    "Beastyqt": "UCo4EukJcKyZL6oXoLfsWxfA",
    "VortiX": "UCYk9AH19xF7dtzM9OY7obmA",
    "Valdy": "UCyzgM7IMV8AXN8suRSyNhiQ",
    "Marinelord": "UCHheEmSTX_NaAHSq2uwmlMg",
}
TIER = re.compile(r"tier\s*-?\s*list|\branking\b|\brank(ed)? (all|every)|rankeando|civ(ilization)?s? ranked|classement", re.I)
OTHER = re.compile(r"dawn of war|dow ?4|warhammer|starcraft|sc2|warcraft|\b[234]v[234]\b|\bffa\b|unidades|\bunits?\b|landmarks?|\bmaps\b|cartes", re.I)
PATCH = re.compile(r"(?:patch|update)\s+(\d+\.\d+[\d.]*)", re.I)

def get(url):
    r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (update checker)"})
    return urllib.request.urlopen(r, timeout=30).read()

def videos(known):
    ns = {"a": "http://www.w3.org/2005/Atom", "y": "http://www.youtube.com/xml/schemas/2015"}
    for who, cid in CHANNELS.items():
        for e in ET.fromstring(get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}")).findall("a:entry", ns):
            vid, title, day = e.find("y:videoId", ns).text, e.find("a:title", ns).text, e.find("a:published", ns).text[:10]
            if vid not in known and TIER.search(title) and not OTHER.search(title):
                yield vid, f"New tier list? {who}, {day}", f"{title}\n\nhttps://www.youtube.com/watch?v={vid}"

def patches(last):
    url = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1466860&count=20&maxlength=1&feeds=steam_community_announcements"
    for x in json.loads(get(url))["appnews"]["newsitems"]:
        day = dt.datetime.fromtimestamp(x["date"], dt.timezone.utc).date().isoformat()
        m = PATCH.search(x["title"])
        if day > last and (m or re.search(r"available now", x["title"], re.I)):
            yield x["gid"], f"New {'patch ' + m[1] if m else 'release'}, {day}", f"{x['title']}\n\n{x['url']}"

def main():
    d = sys.argv[1].rstrip("/")
    known = {l["video"].split("v=")[1] for l in json.load(open(f"{d}/tier-lists.json"))}
    last = max(p["date"] for p in json.load(open(f"{d}/patches.json")))
    found, failed = [], []
    for name, fn, arg in (("YouTube", videos, known), ("Steam", patches, last)):
        try: found += list(fn(arg))
        except Exception as e: failed.append(f"{name}: {e}")
    seen = ""
    if "--issues" in sys.argv:
        seen = subprocess.run(["gh", "issue", "list", "--state", "all", "--limit", "500", "--json", "body"], check=True, capture_output=True, text=True).stdout
    for key, title, body in found:
        if key in seen: continue
        print(f"{title}\n  {body.replace(chr(10) * 2, chr(10) + '  ')}")
        if "--issues" in sys.argv:
            subprocess.run(["gh", "issue", "create", "--title", title, "--body", f"{body}\n\nid: {key}"], check=True)
    if not found: print("Nothing new.")
    if failed: sys.exit("Could not check " + "; ".join(failed))

main()
