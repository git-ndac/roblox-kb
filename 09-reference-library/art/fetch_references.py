"""Download icons and gallery images for the games in references.csv into a local folder that git ignores.

WARNING (checked 27 Dec 2026): Roblox's Terms of Use, effective 1 Nov 2026, say not to "harvest any Content
or data on the Services for any purpose". Running this tool may breach them. Read the current terms first:
https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use

  python3 fetch_references.py --dry-run            show what would be asked for, contact nothing
  python3 fetch_references.py --group storm        fetch one group
  python3 fetch_references.py                      fetch every row (only files you don't already have)
  python3 fetch_references.py --refresh --group storm    download again and replace

Python standard library only. Files go to 09-reference-library/_cache/<universe id>/ with manifest.csv and gallery.html.
The images belong to their creators. They are for looking at on your own machine: don't commit, share or train on them,
and check Roblox's current terms before you run this. It uses public web endpoints with no login, and gives up early
if Roblox refuses or limits it. Don't work around a refusal.

NOT TESTED AGAINST ROBLOX (28 Dec 2026): those hosts were blocked where this was written. It passed against a local mock server.
"""
import argparse, csv, hashlib, html, json, re, struct, sys, time
import urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent / "_cache"
USER_AGENT = "reference-image-cache/1.0 (personal reference; low volume; python-urllib)"
UNIVERSE = "https://apis.roblox.com/universes/v1/places/{}/universe"
ICONS = "https://thumbnails.roblox.com/v1/games/icons"
MEDIA = "https://thumbnails.roblox.com/v1/games/multiget/thumbnails"
API_HOSTS = {"apis.roblox.com", "thumbnails.roblox.com"}
IMAGE_DOMAIN = ".rbxcdn.com"
BATCH, MAX_ROWS, MAX_REQUESTS = 10, 80, 400
MAX_JSON, MAX_IMAGE = 2_000_000, 6_000_000
TRIES, MAX_WAIT = 3, 60
FIELDS = ["file", "universe_id", "place_id", "name", "kind", "position", "source_url", "found_via", "fetched_utc",
          "content_type", "width", "height", "bytes", "sha256"]


class Refused(Exception):
    """This one item failed; carry on with the next."""


class Stop(Exception):
    """Stop the whole run."""


class Client:
    def __init__(self, delay, mock=None):
        self.delay, self.mock, self.last, self.count, self.bad = delay, mock, 0.0, 0, 0
        client = self

        class SafeRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, newurl):
                client.check(newurl, req.roblox_kind)
                new = super().redirect_request(req, fp, code, msg, headers, newurl)
                if new:
                    new.roblox_kind = req.roblox_kind
                return new

        handlers = [SafeRedirect()] + ([urllib.request.ProxyHandler({})] if mock else [])
        self.opener = urllib.request.build_opener(*handlers)

    def check(self, url, kind):
        u = urllib.parse.urlsplit(url)
        host = (u.hostname or "").lower()
        if self.mock:
            if f"{u.scheme}://{u.netloc}" != self.mock:
                raise Refused(f"mock run may only contact {self.mock}")
        elif u.scheme != "https" or u.port not in (None, 443) or u.username:
            raise Refused(f"unexpected address: {url[:80]}")
        elif not (host in API_HOSTS if kind == "json" else host.endswith(IMAGE_DOMAIN)):
            raise Refused(f"host not on the allowed list: {host}")

    def get(self, url, kind):
        if self.mock and kind == "json":
            p = urllib.parse.urlsplit(url)
            url = f"{self.mock}{p.path}" + (f"?{p.query}" if p.query else "")
        self.check(url, kind)
        limit, why = (MAX_JSON if kind == "json" else MAX_IMAGE), ""
        for attempt in range(TRIES):
            if self.count >= MAX_REQUESTS:
                raise Stop(f"reached the limit of {MAX_REQUESTS} requests for one run")
            time.sleep(max(0, self.last + self.delay - time.monotonic()))
            self.count += 1
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json" if kind == "json" else "image/*"})
            req.roblox_kind = kind
            wait = 2.0 * 2 ** attempt
            try:
                with self.opener.open(req, timeout=20) as r:
                    ctype = r.headers.get_content_type()
                    body = r.read(limit + 1)
                if len(body) > limit:
                    raise Refused(f"larger than {limit:,} bytes")
                self.bad = 0
                return body, ctype
            except urllib.error.HTTPError as e:
                why = f"HTTP {e.code}"
                if e.code in (401, 403):
                    raise Stop(f"{why}: Roblox or your network refused the request. Not retrying.")
                if e.code != 429 and e.code < 500:
                    raise Refused(why)
                asked = e.headers.get("Retry-After", "")
                if asked.isdigit():
                    if int(asked) > MAX_WAIT:
                        raise Stop(f"asked to wait {asked} seconds. Try again later.")
                    wait = max(wait, int(asked))
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                why = str(getattr(e, "reason", e))
                if "Tunnel connection failed: 403" in why:
                    raise Stop("your network's proxy blocks this host. Run this on your own computer, or allow the host.")
            finally:
                self.last = time.monotonic()
            if attempt < TRIES - 1:
                time.sleep(wait if not self.mock else 0.01)
        self.bad += 1
        if self.bad >= 3:
            raise Stop(f"three addresses in a row failed (last: {why})")
        raise Refused(f"gave up after {TRIES} tries: {why}")

    def json(self, url, params=None):
        body, _ = self.get(url + ("?" + urllib.parse.urlencode(params) if params else ""), "json")
        try:
            data = json.loads(body)
        except ValueError:
            raise Refused("reply was not JSON")
        if not isinstance(data, dict):
            raise Refused("unexpected JSON shape")
        return data


def image_info(body, ctype):
    """Trust the bytes, not the label. Returns (extension, width, height) or raises Refused."""
    w = h = 0
    if body[:8] == b"\x89PNG\r\n\x1a\n" and len(body) > 24:
        ext, (w, h) = "png", struct.unpack(">II", body[16:24])
    elif body[:3] == b"\xff\xd8\xff":
        ext, i = "jpg", 2
        while i + 9 < len(body) and body[i] == 0xFF:
            if 0xC0 <= body[i + 1] <= 0xCF and body[i + 1] not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", body[i + 5:i + 9])
                break
            i += 2 + struct.unpack(">H", body[i + 2:i + 4])[0]
    elif body[:4] == b"RIFF" and body[8:12] == b"WEBP":
        ext = "webp"
    else:
        raise Refused(f"not a PNG, JPEG or WebP image (labelled {ctype})")
    if not ctype.startswith("image/") and ctype not in ("application/octet-stream", "binary/octet-stream"):
        raise Refused(f"wrong content type {ctype}")
    if w > 4096 or h > 4096:
        raise Refused(f"unexpected size {w}x{h}")
    return ext, w, h


def write_inside(cache, relative, data):
    """Write via a temporary file. Refuses links and anything that would land outside the cache."""
    target = cache / relative
    for p in [target, *target.parents]:
        if p == cache:
            break
        if p.is_symlink():
            raise Stop(f"{p} is a link; refusing to write through it")
    if not target.resolve().is_relative_to(cache.resolve()):
        raise Stop(f"{relative} is outside the cache")
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(target.name + ".part")
    if tmp.is_symlink():
        raise Stop(f"{tmp} is a link")
    tmp.write_bytes(data)
    tmp.replace(target)


def read_references(path, group):
    out = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            place, uni = (r.get("place_id") or "").strip(), (r.get("universe_id") or "").strip()
            if not re.fullmatch(r"[0-9]{0,20}", place, re.A) or not re.fullmatch(r"[0-9]{0,20}", uni, re.A) or not (place or uni):
                print(f"line {n}: needs a numeric place_id or universe_id, skipped")
                continue
            if group and group not in (r.get("groups") or "").split():
                continue
            out.append({"place_id": place, "universe_id": uni, "name": (r.get("name") or "").strip()})
    return out


def load_manifest(cache):
    p = cache / "manifest.csv"
    if not p.exists():
        return {}
    with open(p, newline="", encoding="utf-8") as f:
        return {r["file"]: r for r in csv.DictReader(f)}


def save_manifest(cache, man):
    import io
    buf = io.StringIO()
    w = csv.DictWriter(buf, FIELDS, extrasaction="ignore")
    w.writeheader()
    items = sorted(man.values(), key=lambda r: r["file"])
    w.writerows(items)
    write_inside(cache, "manifest.csv", buf.getvalue().encode())
    page, last = ["<!doctype html><meta charset=utf-8><title>Reference cache</title><style>body{font:16px sans-serif;margin:24px}"
                  "img{height:180px;margin:4px;vertical-align:top}</style><h1>Reference cache (private, do not share)</h1>"], None
    for r in items:
        if r["universe_id"] != last:
            last = r["universe_id"]
            page.append(f"<h2>{html.escape(r['name'])} <small>{html.escape(last)}</small></h2>")
        page.append(f"<img loading=lazy src='{html.escape(r['file'], quote=True)}' alt='{html.escape(r['kind'] + ' ' + r['position'])}'>")
    write_inside(cache, "gallery.html", "\n".join(page).encode())


def main():
    ap = argparse.ArgumentParser(description="Fetch reference icons and gallery images into a git-ignored folder.")
    ap.add_argument("--references", type=Path, default=HERE / "references.csv")
    ap.add_argument("--group", help="only rows whose groups column contains this word")
    ap.add_argument("--gallery", type=int, default=3, choices=range(0, 11), metavar="0-10", help="gallery images per game (default 3)")
    ap.add_argument("--delay", type=float, default=1.5, help="seconds between requests (minimum 1)")
    ap.add_argument("--refresh", action="store_true", help="download again and replace files already in the cache")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--mock", help=argparse.SUPPRESS)       # http://127.0.0.1:<port>, for the offline test
    ap.add_argument("--mock-cache", type=Path, help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.mock and not re.fullmatch(r"http://127\.0\.0\.1:\d+", a.mock):
        ap.error("--mock must be http://127.0.0.1:<port>")
    if bool(a.mock) != bool(a.mock_cache):
        ap.error("--mock and --mock-cache go together")
    cache = a.mock_cache or CACHE

    refs = read_references(a.references, a.group)
    if len(refs) > MAX_ROWS:
        print(f"{len(refs)} rows; only the first {MAX_ROWS} are done in one run. Use --group.")
        refs = refs[:MAX_ROWS]
    if not refs:
        sys.exit("No matching rows.")
    if a.dry_run:
        for r in refs:
            print(f"would look up {r['name']} (place {r['place_id'] or '-'}, universe {r['universe_id'] or 'to resolve'})")
        print(f"{len(refs)} games, 1 icon and up to {a.gallery} gallery images each, into {cache}")
        return

    if cache.is_symlink():
        sys.exit(f"{cache} is a link; refusing to use it.")
    cache.mkdir(parents=True, exist_ok=True)
    guard = cache / ".gitignore"
    if not guard.exists():
        guard.write_text("*\n!.gitignore\n")
    if guard.read_text().split() != ["*", "!.gitignore"]:
        sys.exit(f"{guard} should contain exactly '*' and '!.gitignore', so images can't be committed. Fix it first.")

    web, man, saved, kept, problems = Client(0 if a.mock else max(1.0, a.delay), a.mock), load_manifest(cache), 0, 0, []
    try:
        for r in refs:
            if not r["universe_id"]:
                try:
                    uid = str(web.json(UNIVERSE.format(r["place_id"])).get("universeId") or "")
                    if not re.fullmatch(r"[0-9]{1,20}", uid, re.A):
                        raise Refused("no universe id returned")
                    r["universe_id"] = uid
                except Refused as e:
                    problems.append(f"{r['name']}: {e}")
        ready = list({r["universe_id"]: r for r in refs if r["universe_id"]}.values())
        for i in range(0, len(ready), BATCH):
            part = {r["universe_id"]: r for r in ready[i:i + BATCH]}
            common = {"universeIds": ",".join(part), "format": "Png", "isCircular": "false"}
            jobs = []
            try:
                for x in web.json(ICONS, {**common, "size": "512x512", "returnPolicy": "PlaceHolder"}).get("data") or []:
                    jobs.append((str(x.get("targetId")), "icon", 0, x, ICONS))
            except Refused as e:
                problems.append(f"icons for {len(part)} games: {e}")
            if a.gallery:
                try:
                    for g in web.json(MEDIA, {**common, "size": "768x432", "countPerUniverse": a.gallery, "defaults": "true"}).get("data") or []:
                        for n, x in enumerate((g.get("thumbnails") or [])[:a.gallery]):
                            jobs.append((str(g.get("universeId")), "gallery", n, x, MEDIA))
                except Refused as e:
                    problems.append(f"gallery for {len(part)} games: {e}")
            for uid, kind, n, x, via in jobs:
                if uid not in part:
                    continue                                     # never act on an id we didn't ask for
                stem = f"{uid}/{kind}-{n}"
                have = [f for f in man if f.rsplit(".", 1)[0] == stem and (cache / f).is_file()]
                if have and not a.refresh:
                    kept += 1
                    continue
                if x.get("state") != "Completed" or not isinstance(x.get("imageUrl"), str):
                    problems.append(f"{part[uid]['name']} {kind} {n}: state {x.get('state')}")
                    continue
                try:
                    body, ctype = web.get(x["imageUrl"], "image")
                    ext, w, h = image_info(body, ctype)
                except Refused as e:
                    problems.append(f"{part[uid]['name']} {kind} {n}: {e}")
                    continue
                name = f"{stem}.{ext}"
                write_inside(cache, name, body)
                for old in [f for f in man if f.rsplit(".", 1)[0] == stem]:
                    man.pop(old)
                man[name] = {"file": name, **part[uid], "kind": kind, "position": str(n), "source_url": x["imageUrl"], "found_via": via,
                             "fetched_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "content_type": ctype,
                             "width": w or "", "height": h or "", "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}
                saved += 1
            if man:
                save_manifest(cache, man)
    except Stop as e:
        problems.append(f"STOPPED: {e}")
    if man:
        save_manifest(cache, man)
    print(f"saved {saved}, already had {kept}, problems {len(problems)}, requests {web.count}. Folder: {cache}")
    for p in problems:
        print(" -", p)
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
