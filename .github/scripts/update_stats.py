"""Refresh the product and extension numbers in README.md and the banners.

Standard library only. A source that can't be read, or a number that jumps
implausibly, keeps its old value and makes the run exit 1.
"""
import html
import json
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
README = "README.md"
BANNERS = ["assets/banner-dark.svg", "assets/banner-light.svg"]
CHROME = "https://chromewebstore.google.com/detail/"
FIREFOX = "https://addons.mozilla.org/firefox/addon/"

# name: (page, pattern on the page text, [(file, pattern around the number)])
PRODUCTS = {
    "FileGizmo tools": ("https://filegizmo.com/", r"Search all (\d+) tools", [
        (README, r"(FileGizmo )\d+( file tools)"),
        (README, r"(<b>)\d+( tools</b>)"),
        (README, r"(filegizmo\.com\)\*\*: )\d+( file tools)"),
        *[(b, r"(FileGizmo )\d+( tools)") for b in BANNERS],
        *[(b, r"(>filegizmo\.com\s*</tspan><tspan[^>]*>)\d+(<)") for b in BANNERS],
    ]),
    "FileGizmo MCP tools": ("https://filegizmo.com/mcp/", r"All (\d+) tools", [
        (README, r"(gives Claude and Cursor )\d+( tools)"),
        (README, r"(an MCP server with )\d+( tools)"),
    ]),
    "Wobbleyard games": ("https://wobbleyard.com/", r"All (\d+) games", [
        (README, r"(Wobbleyard )\d+( original games)"),
        (README, r"(<b>)\d+( original games</b>)"),
        (README, r"(wobbleyard\.com\)\*\*: )\d+( original browser games)"),
        *[(b, r"(Wobbleyard )\d+( games)") for b in BANNERS],
        *[(b, r"(>wobbleyard\.com\s*</tspan><tspan[^>]*>)\d+(<)") for b in BANNERS],
    ]),
}
TOTAL_SPOTS = [
    (README, r"(extensions )\d+( users on Chrome and Firefox)"),
    *[(b, r"(extensions )\d+( users)") for b in BANNERS],
    *[(b, r"(>extensions\s*</tspan><tspan[^>]*>)\d+(<)") for b in BANNERS],
]
CELL = re.compile(r"\[(\d+) users?(?: · ★ [\d.]+ \(\d+\))?\]\(((?:%s|%s)[^)]+)\)" % (re.escape(CHROME), re.escape(FIREFOX)))


def fetch(url):
    for attempt in (1, 2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en"})
            with urllib.request.urlopen(req, timeout=12) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2)


def page_text(url):
    body = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", fetch(url))
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))


def product(spec):
    return int(re.search(spec[1], page_text(spec[0])).group(1))


def store(url):
    """Return (users, average rating, rating count)."""
    if url.startswith(FIREFOX):
        slug = url[len(FIREFOX):].strip("/")
        d = json.loads(fetch(f"https://addons.mozilla.org/api/v5/addons/addon/{slug}/"))
        return d["average_daily_users"], d["ratings"]["average"], d["ratings"]["count"]
    text = page_text(url + "?hl=en")
    users = int(re.search(r"([\d,]+) users?\b", text).group(1).replace(",", ""))
    rating = re.search(r"([\d.]+) out of 5 .{0,80}?(\d+) ratings?\b", text)
    if rating:
        return users, float(rating.group(1)), int(rating.group(2))
    if re.search(r"\b(No|0) ratings\b", text):
        return users, 0, 0
    raise ValueError("no rating found")


def attempt(fn, arg):
    try:
        return fn(arg), None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"


def main():
    files = {f: Path(f).read_text(encoding="utf-8") for f in [README, *BANNERS]}
    before = dict(files)
    problems = []

    def put(spots, value):
        for f, pattern in spots:
            files[f], n = re.subn(pattern, rf"\g<1>{value}\g<2>", files[f])
            if n != 1:
                problems.append(f"{f}: expected 1 match for {pattern}, got {n}")

    cells = {m.group(2): int(m.group(1)) for m in CELL.finditer(files[README])}
    if len(cells) != 6:
        sys.exit(f"expected 6 extension links in {README}, found {len(cells)}")

    with ThreadPoolExecutor(9) as pool:
        prods = {k: pool.submit(attempt, product, v) for k, v in PRODUCTS.items()}
        stores = {u: pool.submit(attempt, store, u) for u in cells}

    for name, job in prods.items():
        value, err = job.result()
        spots = PRODUCTS[name][2]
        old = re.search(spots[0][1].replace(r"\d+", r"(?P<n>\d+)"), files[README])
        if err or not old:
            problems.append(f"{name}: {err or 'not found in README'}")
        elif not 0.8 * int(old["n"]) <= value <= 1.6 * int(old["n"]):
            problems.append(f"{name}: {old['n']} -> {value} looks wrong, kept the old number")
        else:
            print(f"{name}: {old['n']} -> {value}")
            put(spots, value)

    for url, job in stores.items():
        result, err = job.result()
        old = cells[url]
        if not err and abs(result[0] - old) > max(50, old * 0.5):
            err = f"{old} -> {result[0]} looks wrong, kept the old number"
        if err:
            problems.append(f"{url}: {err}")
            continue
        users, average, count = result
        label = f"{users} user{'' if users == 1 else 's'}" + (f" · ★ {average:.1f} ({count})" if count else "")
        print(f"{url.split('/')[-2]}: {label}")
        files[README] = re.sub(r"\[[^\]]*\](?=\(" + re.escape(url) + r"\))", lambda _: f"[{label}]", files[README])
        cells[url] = users

    put(TOTAL_SPOTS, sum(cells.values()))
    print("extensions total:", sum(cells.values()))

    for f, text in files.items():
        if text != before[f]:
            Path(f).write_bytes(text.encode("utf-8"))
            print("updated", f)
    for p in problems:
        print(f"::error::{p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
