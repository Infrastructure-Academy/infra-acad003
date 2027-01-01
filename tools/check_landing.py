#!/usr/bin/env python3
"""Read-only Academy landing check against Nigel Dearden's recorded standard.

Compares the rendered landing page with tools/landing_standard.json.
Does not compare with yesterday's copy. Does not write to the site.

Exit 0 if every Nigel requirement passes. Exit 1 if any Nigel requirement fails.
Proposal notes are printed separately and do not change the exit code.

Usage:
  python3 tools/check_landing.py --base https://www.infrastructure-academy.com
  python3 tools/check_landing.py --docs docs
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
from datetime import datetime
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STANDARD_PATH = HERE / "landing_standard.json"


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").replace("\xa0", " ")).strip()


class LandingParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = {}
        self.images = []
        self.i18n = {}
        self.journey = []
        self.text_chunks = []
        self.in_script = False
        self.in_style = False
        self.current_i18n = None
        self.i18n_buf = []
        self.hero_book = False
        self.book_covers = 0
        self.trilogy = False
        self.knowledge_hidden = False
        self.clock_imgs = []
        self.manus_images = []
        self.summaries = []
        self._summary = False
        self._summary_buf = []
        self._in_journey = False
        self._journey_buf = []

    def handle_starttag(self, tag, attrs):
        ad = dict(attrs)
        self.stack.append(tag)
        if tag in ("script", "style"):
            if tag == "script":
                self.in_script = True
            else:
                self.in_style = True
        if "id" in ad:
            self.ids[ad["id"]] = ad
            if ad["id"] == "section-knowledge" and ("hidden" in ad or ad.get("aria-hidden") == "true"):
                self.knowledge_hidden = True
            if ad["id"] == "section-trilogy":
                self.trilogy = True
        if tag == "img":
            src = ad.get("src") or ad.get("data-src") or ""
            alt = ad.get("alt") or ""
            self.images.append({"src": src, "alt": alt, "onerror": ad.get("onerror") or ""})
            if "Front and Back Cover" in alt:
                self.book_covers += 1
            if "ELE_planetary_clock" in src or "Four_Clocks" in src or "Civilisation_Clock" in src or "GRID_IMAGE" in src or "clock_image_4" in src:
                self.clock_imgs.append(src)
            blob = " ".join([src, ad.get("data-src") or "", ad.get("srcset") or "", ad.get("onerror") or ""])
            if "files.manuscdn.com" in blob and not src.endswith((".mp4", ".MP4")):
                found = re.findall(r"https://files\.manuscdn\.com[^'\"\s]+", blob)
                self.manus_images.extend(found or [src or blob])
        if tag in ("source", "video"):
            poster = ad.get("poster") or ad.get("data-poster") or ""
            src = ad.get("src") or ad.get("data-src") or ""
            if "files.manuscdn.com" in poster:
                self.manus_images.append(poster)
        if "data-i18n" in ad:
            self.current_i18n = ad["data-i18n"]
            self.i18n_buf = []
        classes = ad.get("class") or ""
        if "inheritance-journey" in classes:
            self._in_journey = True
        if tag == "summary":
            self._summary = True
            self._summary_buf = []
        if tag == "p" and ad.get("data-i18n") == "home.hero.book":
            self.hero_book = True

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False
        if tag == "style":
            self.in_style = False
        if self.current_i18n and tag not in ("br", "img", "strong", "span", "em"):
            self.i18n.setdefault(self.current_i18n, []).append(norm("".join(self.i18n_buf)))
            self.current_i18n = None
            self.i18n_buf = []
        if tag == "summary" and self._summary:
            self.summaries.append(norm("".join(self._summary_buf)))
            self._summary = False
        if tag == "div" and self._in_journey:
            # journey anchors collected from text
            self._in_journey = False
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_data(self, data):
        if self.in_script or self.in_style:
            return
        self.text_chunks.append(data)
        if self.current_i18n:
            self.i18n_buf.append(data)
        if self._summary:
            self._summary_buf.append(data)
        if self._in_journey:
            self._journey_buf.append(data)


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=40) as resp:
        return resp.read()


def render_dom(url: str, width: int = 1280, height: int = 1800) -> str:
    chrome = os.environ.get("CHROME", "google-chrome")
    cmd = [
        "timeout", "25",
        chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
        f"--window-size={width},{height}",
        "--virtual-time-budget=8000", "--dump-dom", url,
    ]
    proc = subprocess.run(cmd, capture_output=True, timeout=40)
    html = proc.stdout.decode("utf-8", "replace")
    if "<html" not in html.lower():
        raise RuntimeError(proc.stderr.decode("utf-8", "replace")[-500:] or "Chrome dump-dom returned no HTML")
    return html


def serve_docs(docs: Path):
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(docs), **kwargs)

        def log_message(self, format, *args):
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def add(results, name, ok, actual, expected=None, kind="nigel"):
    item = {"check": name, "status": "PASS" if ok else "FAIL", "actual": actual, "kind": kind}
    if expected is not None and not ok:
        item["expected"] = expected
    results.append(item)


def visible_text(parser: LandingParser) -> str:
    return norm(" ".join(parser.text_chunks))


def strip_tags(fragment: str) -> str:
    return norm(re.sub(r"<[^>]+>", " ", fragment or ""))


def count_presentations(html: str) -> dict:
    """Count rendered presentations. Short navigation links are not presentations."""
    book = []
    if re.search(r'data-i18n="home\.hero\.book"', html):
        book.append("Book, Movie and Game row")
    covers = re.findall(r'alt="[^"]*Front and Back Cover[^"]*"', html)
    if covers:
        book.append(f"Front and Back Cover x{len(covers)}")
    if 'id="section-book"' in html and not covers and not book:
        book.append("section-book")

    episodes = {1: [], 2: [], 3: []}

    book_block = ""
    m = re.search(r'id="section-book"[\s\S]*?(?=<div class="separator-thick"|id="section-framework")', html)
    if m:
        book_block = m.group(0)
        book_text = strip_tags(book_block)
        if re.search(r"\bEpisode\s*1\b", book_text, re.I):
            episodes[1].append("book section")

    for hm in re.finditer(r"<h[1-3][^>]*>([\s\S]*?)</h[1-3]>", html, re.I):
        heading = strip_tags(hm.group(1))
        for n in (1, 2, 3):
            if re.search(rf"\bEpisode\s*{n}\b", heading, re.I):
                # The book title block is already counted as the book section.
                if "section-book" in html[max(0, hm.start() - 400):hm.start()]:
                    continue
                episodes[n].append("heading: " + heading)

    for n in (1, 2, 3):
        cards = re.findall(rf'class="card-title"[^>]*>\s*EPISODE\s*{n}\s*<', html, re.I)
        for _ in cards:
            episodes[n].append(f"episode card {n}")

    footer = ""
    fm = re.search(r'<footer[\s\S]*?</footer>', html, re.I)
    if fm:
        footer = fm.group(0)
        # Spans or plain footer lines count. Short navigation links do not.
        for n, label in ((1, r"Episode\s*1"), (2, r"Episode\s*2"), (3, r"Episode\s*3")):
            if re.search(rf"<span[^>]*>[^<]*{label}", footer, re.I):
                episodes[n].append("footer line")

    return {"book": book, "episode1": episodes[1], "episode2": episodes[2], "episode3": episodes[3]}


def check_page(label, html, std, results, image_loader):
    parser = LandingParser()
    parser.feed(html)
    text = visible_text(parser)

    for key, expected in std["english"].items():
        vals = parser.i18n.get(key) or []
        add(results, f"{label}: {key}", bool(vals) and all(norm(v) == norm(expected) for v in vals), vals, expected)

    plate = std["plate"]["path"]
    plate_refs = [im["src"] for im in parser.images if "ELE_planetary_clock" in im["src"]]
    add(results, f"{label}: dominion plate references", bool(plate_refs) and all(v.split("?")[0] == plate for v in plate_refs), plate_refs, plate)

    add(results, f"{label}: no rejected dominance wording", not re.search(r"\b(?:lose|losing)\s+dominance\b", text, re.I),
        re.findall(r".{0,40}(?:lose|losing)\s+dominance.{0,20}", text, re.I))

    presentations = count_presentations(html)
    add(results, f"{label}: book presented once", len(presentations["book"]) == 1, presentations["book"], ["one book presentation"])
    for n in (1, 2, 3):
        hits = presentations[f"episode{n}"]
        add(results, f"{label}: Episode {n} presented once", len(hits) == 1, hits, [f"one Episode {n} presentation"])
    add(results, f"{label}: presentation inventory", True, presentations)

    clocks = std["clocks"]
    srcs = [im["src"] for im in parser.images]
    add(results, f"{label}: elemental / four clocks plate visible", any(clocks["elemental_plate"] in s for s in srcs), srcs)
    add(results, f"{label}: ELE planetary clock visible", any(clocks["ele_plate"] in s for s in srcs), plate_refs)
    add(results, f"{label}: continuity grid visible", any(clocks["continuity_grid"] in s for s in srcs), srcs)
    add(results, f"{label}: civilisation clock plate visible", any(clocks["civilisation_plate"] in s for s in srcs), srcs)
    add(results, f"{label}: reading the civilisation clock visible", any(clocks["reading_civilisation_clock"] in s for s in srcs), srcs)
    add(results, f"{label}: mobilisation clock destination present", clocks["mobilisation_href"] in html, clocks["mobilisation_href"])
    add(results, f"{label}: civilisation clock destination present", clocks["civilisation_href"] in html, clocks["civilisation_href"])
    add(results, f"{label}: history of writing remains open", std["history_of_writing_id"] in parser.ids and not parser.knowledge_hidden,
        "present" if std["history_of_writing_id"] in parser.ids else "missing")

    journey = ""
    m = re.search(r'class="inheritance-journey"[^>]*>(.*?)</div>', html, re.S)
    if m:
        journey = norm(re.sub(r"<[^>]+>", " ", m.group(1)))
    explorer_at = journey.find("Explorer")
    student_at = journey.find("Student")
    add(results, f"{label}: Explorer before Student", explorer_at != -1 and student_at != -1 and explorer_at < student_at, journey)

    add(results, f"{label}: no older Manus-hosted landing images", not parser.manus_images,
        {"count": len(parser.manus_images), "unique": sorted(set(parser.manus_images))})
    manus_media = sorted(set(re.findall(r"https://files\.manuscdn\.com[^\"'\s]+", html)))
    add(results, f"{label}: Manus media inventory", True, {"count": len(manus_media), "urls": manus_media})

    broken = []
    for im in parser.images:
        src = im["src"]
        if not src or src.startswith("data:"):
            continue
        try:
            image_loader(src)
        except Exception as exc:
            broken.append({"src": src, "error": str(exc)})
    add(results, f"{label}: landing images load", not broken, broken[:12])

    # Proposal only.
    missing_groups = [g for g in std["proposal_groups"] if parser.summaries.count(g) != 1]
    add(results, f"{label}: proposal six landing groups present once", not missing_groups, missing_groups, kind="proposal")


def translation_value(text, key):
    vals = []
    for m in re.finditer(r'"' + re.escape(key) + r'"\s*:\s*("(?:[^"\\]|\\.)*")', text):
        try:
            vals.append(json.loads(m.group(1)))
        except ValueError:
            vals.append(m.group(1))
    return vals


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--standard", default=str(STANDARD_PATH))
    ap.add_argument("--base", help="Live or preview origin, for example https://www.infrastructure-academy.com")
    ap.add_argument("--docs", help="Local docs directory to serve and check")
    ap.add_argument("--output", help="Write a new JSON report; refuses to overwrite")
    ap.add_argument("--no-browser", action="store_true", help="Check source HTML instead of Chrome-rendered DOM")
    ap.add_argument("--width", type=int, default=1280, help="Browser width in pixels for the rendered check")
    ap.add_argument("--height", type=int, default=1800, help="Browser height in pixels for the rendered check")
    args = ap.parse_args()
    std = json.loads(Path(args.standard).read_text(encoding="utf-8"))
    results = []
    server = None
    if args.docs:
        docs = Path(args.docs).resolve()
        server = serve_docs(docs)
        base = f"http://127.0.0.1:{server.server_address[1]}"
        plate_bytes = (docs / std["plate"]["path"].lstrip("/")).read_bytes()
    elif args.base:
        base = args.base.rstrip("/")
        plate_bytes = fetch(base + std["plate"]["path"])
    else:
        raise SystemExit("Provide --base or --docs")

    digest = hashlib.sha256(plate_bytes).hexdigest()
    add(results, "Corrected dominion plate loads", True, digest)

    def load_image(src):
        if src.startswith("//"):
            url = "https:" + src
        elif src.startswith("http"):
            url = src
        else:
            url = base + (src if src.startswith("/") else "/" + src)
        data = fetch(url)
        if len(data) < 32:
            raise RuntimeError("image too small")
        return data

    stamp = str(time.time_ns())
    for label, path in (("home", "/"), ("site", "/site.html")):
        url = f"{base}{path}?check={stamp}"
        try:
            html = fetch(url).decode("utf-8", "replace") if args.no_browser else render_dom(url, args.width, args.height)
        except Exception as exc:
            add(results, f"{label}: fetch", False, str(exc))
            continue
        check_page(label, html, std, results, load_image)

    for lang, expected_vals in std["translations_expected_after_pr82"].items():
        try:
            text = fetch(f"{base}/js/lang-{lang}.js?check={stamp}").decode("utf-8", "replace")
        except Exception as exc:
            add(results, f"lang-{lang}: fetch", False, str(exc))
            continue
        for key, expected in expected_vals.items():
            vals = translation_value(text, key)
            add(results, f"lang-{lang}: {key}", len(vals) == 1 and vals[0] == expected, vals, expected)

    if server:
        server.shutdown()

    nigel = [r for r in results if r["kind"] == "nigel"]
    proposal = [r for r in results if r["kind"] == "proposal"]
    failed = sum(r["status"] == "FAIL" for r in nigel)
    report = {
        "time": datetime.now(ZoneInfo("Asia/Hong_Kong")).isoformat(timespec="seconds"),
        "standard": str(Path(args.standard).resolve()),
        "base": base,
        "browser": not args.no_browser,
        "width": args.width,
        "height": args.height,
        "nigel_failed": failed,
        "nigel_total": len(nigel),
        "proposal_failed": sum(r["status"] == "FAIL" for r in proposal),
        "results": results,
    }
    for r in results:
        prefix = "PROPOSAL " if r["kind"] == "proposal" else ""
        print(f'{r["status"]}: {prefix}{r["check"]}')
        if r["status"] == "FAIL":
            print("  actual:", json.dumps(r["actual"], ensure_ascii=False)[:800])
    print(f"Nigel-requirement failures: {failed} of {len(nigel)}.")
    print("Translation failures remain until PR 82 is merged, unless those files already match the standard.")
    if args.output:
        with open(args.output, "x", encoding="utf-8") as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
