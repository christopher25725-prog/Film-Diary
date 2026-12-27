"""Reads MrGalahad's public Letterboxd feed and adds new entries to new.json. Run once a day by GitHub (.github/workflows/letterboxd.yml)."""
import datetime, email.utils, html, json, os, re, sys, unicodedata, urllib.request
import xml.etree.ElementTree as ET

FEED = "https://letterboxd.com/mrgalahad/rss/"
LB = "{https://letterboxd.com}"
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
load = lambda p: json.load(open(p, encoding="utf-8"))
key = lambda f, y, w: (re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", str(f)).lower()), str(y), w)
loose = lambda t: re.sub(r"\W+", "", unicodedata.normalize("NFKC", t)).lower()


def sync(ok, added, note, **more):
    json.dump({"checkedAt": now, "ok": ok, "added": added, "note": note, **more}, open("sync.json", "w", encoding="utf-8"), ensure_ascii=False)


def review(desc):
    """The feed's HTML as plain text: a blank line between paragraphs, single line breaks kept."""
    out = []
    for p in re.findall(r"<p>(.*?)</p>|<blockquote>(.*?)</blockquote>", desc or "", re.S):
        t = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"\s*<br\s*/?>\s*", "\n", p[0] or p[1]))).strip()
        if t:
            out.append(t)
    if out and re.fullmatch(r"This review may contain spoilers\.", out[0]):
        out = out[1:]
    return "\n\n".join(out)


def feed():
    if len(sys.argv) > 1:
        return open(sys.argv[1], "rb").read()
    req = urllib.request.Request(FEED, headers={"User-Agent": "FilmDiary/1.0 (personal, once a day; +https://github.com/christopher25725-prog/Film-Diary)"})
    return urllib.request.urlopen(req, timeout=60).read()


try:
    items = ET.fromstring(feed()).findall("./channel/item")
    films = [i for i in items if i.findtext(LB + "filmTitle") and i.findtext(LB + "watchedDate")]
    if not films:
        raise ValueError("the feed holds no films")
except Exception as e:
    sync(False, 0, "Letterboxd could not be read: " + str(e)[:120])
    print("failed:", e)
    sys.exit(0)

new = load("new.json")
before = len(new)
by_url = {e["url"]: e for e in new}
seen = {key(e["f"], e["y"], e["w"]) for e in load("entries.json")} | {key(e["film"], e["year"], e["watched"]) for e in new}
added, changed, same, stored = [], [], 0, 0
for i in reversed(films):
    get = lambda n: i.findtext(LB + n)
    text = review(i.findtext("description")) if "review" in (i.findtext("guid") or "") else ""
    rating = float(get("memberRating")) if get("memberRating") else None
    url = i.findtext("link").strip()
    old = by_url.get(url)
    if old:
        stored += 1
        same += loose(old["review"]) == loose(text)
        if old["rating"] != rating:
            old["rating"] = rating
            changed.append(old["film"])
        if text and not old["review"]:
            old["review"] = text
            old.pop("needsReview", None)
            changed.append(old["film"])
        continue
    if key(get("filmTitle"), get("filmYear"), get("watchedDate")) in seen:
        continue
    logged = email.utils.parsedate_to_datetime(i.findtext("pubDate")).astimezone(datetime.timezone.utc)
    new.append({"film": get("filmTitle"), "year": get("filmYear") or "", "watched": get("watchedDate"), "rating": rating,
                "rewatch": get("rewatch") == "Yes", "review": text, "url": url, "logged": logged.strftime("%Y-%m-%dT%H:%M:%SZ")})
    added.append(get("filmTitle"))
assert len(new) == before + len(added)
if added or changed:
    new.sort(key=lambda e: e["logged"])
    open("new.json", "w", encoding="utf-8").write("[\n" + ",\n".join(json.dumps(e, ensure_ascii=False) for e in new) + "\n]\n")
sync(True, len(added), "Added " + ", ".join(added) if added else "Nothing new", feed=len(films), reviewsMatch=f"{same}/{stored}")
print("added:", added, "changed:", changed, "stored reviews that match the feed:", f"{same}/{stored}")
if os.environ.get("GITHUB_OUTPUT"):
    open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8").write("films=" + re.sub(r"[\r\n]+", " ", ", ".join(added)) + "\n")
