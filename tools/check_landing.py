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
import urllib.error
import urllib.request
from urllib.parse import urljoin, urlparse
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
        if self.current_i18n and tag not in ("br", "img", "strong", "em"):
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


def render_dom(url: str, width: int = 1280, height: int = 1800, lang: str = "en") -> str:
    helper = HERE / "render_landing_dom.mjs"
    proc = subprocess.run(
        ["node", str(helper), url, str(width), str(height), lang],
        capture_output=True,
        timeout=60,
    )
    html = proc.stdout.decode("utf-8", "replace")
    if proc.returncode != 0 or "<html" not in html.lower():
        raise RuntimeError(proc.stderr.decode("utf-8", "replace")[-800:] or "Chrome render returned no HTML")
    return html


def serve_docs(docs: Path):
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(docs), **kwargs)

        def translate_path(self, path):
            translated = super().translate_path(path)
            if os.path.isdir(translated) or os.path.exists(translated):
                return translated
            # GitHub Pages serves /race from race.html and /nodes from nodes.html.
            if not os.path.splitext(translated)[1]:
                html_path = translated + ".html"
                if os.path.exists(html_path):
                    return html_path
            return translated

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


# Words printed on landing images, verified by reading the pictures.
# These plates stay on the landing. A credit line or poster title is reported,
# not treated as a repeated presentation block.
VERIFIED_PLATE_TEXT = {
    "trilogy_vision_new-cVhA5ww5itpBerYTHoBLkm.png": "EPISODE 1; EPISODE 2; EPISODE 3; THE LINEAGE — EPISODE 1; THE LINEAGE — EPISODE 2; THE LINEAGE — EPISODE 3",
    "TMCfiwGkUBtperTy.jpg": "EPISODE 1: CALORIES TO CONSCIOUSNESS",
    "IMG_5623_e381b5c4.PNG": "An Infrastructure Odyssey Episode 1",
    "Expansion_to_Consolidation_Timeline_f24ca2cd_c9f9975b.png": "Episode 2",
    "la_menara_doc_poster_7851b3f9.jpg": "Episode 1: Calories to Consciousness",
    "la_menara_trailer_poster_2a54c010.jpg": "Episode 1: Calories to Consciousness",
}

OCR_CACHE = {}
IMAGE_CACHE = {}
OCR_DISK_CACHE = Path(os.environ.get("LANDING_OCR_CACHE", "/tmp/landing-ocr-cache"))
EPISODE_RE = re.compile(r".{0,48}\bEpisode\s*[123]\b.{0,48}", re.I)
STILL_EXT = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".JPG", ".JPEG", ".PNG", ".WEBP")


def plate_key(src: str) -> str:
    return (src or "").split("?")[0].rstrip("/").split("/")[-1]


def is_still(url: str) -> bool:
    path = (url or "").split("?")[0]
    if not path or path.startswith("data:"):
        return False
    lower = path.lower()
    if lower.endswith((".mp4", ".webm", ".mov")):
        return False
    return True


def collect_displayed_stills(html: str) -> list[str]:
    """Every displayed image and video poster, including lazy and lightbox copies."""
    found = []
    seen = set()

    def add(url: str):
        url = (url or "").strip()
        if not is_still(url):
            return
        key = url.split("?")[0]
        if key not in seen:
            seen.add(key)
            found.append(key)

    for tag in re.findall(r"<(?:img|video|source|div)\b[^>]*>", html, flags=re.I):
        attrs = dict(re.findall(r'([:\w-]+)="([^"]*)"', tag))
        for attr in ("src", "data-src", "poster", "data-poster", "data-full-src"):
            add(attrs.get(attr) or "")
        srcset = attrs.get("srcset") or ""
        for part in srcset.split(","):
            add(part.strip().split(" ")[0])
    return found


def resolve_url(base: str, src: str) -> str:
    if src.startswith("//"):
        return "https:" + src
    if src.startswith("http"):
        return src
    return base + (src if src.startswith("/") else "/" + src)


def ocr_image(data: bytes, suffix: str) -> str:
    digest = hashlib.sha256(data).hexdigest()
    if digest in OCR_CACHE:
        return OCR_CACHE[digest]
    OCR_DISK_CACHE.mkdir(parents=True, exist_ok=True)
    cached = OCR_DISK_CACHE / f"{digest}.txt"
    if cached.exists():
        text = cached.read_text(encoding="utf-8")
        OCR_CACHE[digest] = text
        return text

    tesseract = os.environ.get("TESSERACT", "tesseract")
    env = os.environ.copy()
    env["OMP_THREAD_LIMIT"] = "1"
    with tempfile.TemporaryDirectory(prefix="landing-ocr-") as tmp:
        raw = Path(tmp) / f"plate{suffix or '.img'}"
        raw.write_bytes(data)
        prepared = raw
        try:
            from PIL import Image
            im = Image.open(raw)
            im = im.convert("RGB")
            im.thumbnail((1600, 1600))
            prepared = Path(tmp) / "plate.jpg"
            im.save(prepared, quality=90)
        except Exception:
            prepared = raw
        texts = []
        for psm in ("6", "11"):
            last_error = None
            for _attempt in range(2):
                try:
                    proc = subprocess.run(
                        [tesseract, str(prepared), "stdout", "--psm", psm, "-l", "eng"],
                        capture_output=True,
                        timeout=90,
                        env=env,
                    )
                    texts.append(proc.stdout.decode("utf-8", "replace"))
                    last_error = None
                    break
                except subprocess.TimeoutExpired as exc:
                    last_error = exc
            if last_error is not None:
                raise last_error
        text = "\n".join(texts)
    cached.write_text(text, encoding="utf-8")
    OCR_CACHE[digest] = text
    return text


def printed_episode_words(ocr_text: str) -> list[str]:
    hits = []
    seen = set()
    for match in EPISODE_RE.finditer(ocr_text or ""):
        phrase = norm(match.group(0))
        key = phrase.lower()
        if key not in seen:
            seen.add(key)
            hits.append(phrase)
    return hits


def inventory_images(html: str, base: str, image_loader) -> dict:
    stills = collect_displayed_stills(html)
    items = []
    unread = []
    printed = []
    for src in stills:
        key = plate_key(src)
        try:
            data = image_loader(src)
            suffix = Path(key).suffix or ".img"
            ocr_text = ocr_image(data, suffix)
            ocr_hits = printed_episode_words(ocr_text)
            verified = VERIFIED_PLATE_TEXT.get(key)
            words = verified or ("; ".join(ocr_hits) if ocr_hits else "")
            item = {
                "image": src,
                "file": key,
                "read": True,
                "printed_episode_words": words or None,
                "ocr_episode_words": ocr_hits,
            }
            if verified and not ocr_hits:
                item["note"] = "verified by reading the picture; OCR did not recover the printed words"
            items.append(item)
            if words:
                printed.append({"image": src, "printed": words})
        except Exception as exc:
            unread.append({"image": src, "error": str(exc)})
            items.append({"image": src, "file": key, "read": False, "error": str(exc)})
    return {
        "displayed_stills": len(stills),
        "read": len(stills) - len(unread),
        "unread": unread,
        "printed_episode_words": printed,
        "images": items,
    }


def repeated_blocks(html: str) -> dict:
    trilogy = ""
    m = re.search(r'id="section-trilogy"[\s\S]*?(?=<div class="separator-thick"|id="section-media")', html)
    if m:
        trilogy = m.group(0)
    footer = ""
    m = re.search(r"<footer[\s\S]*?</footer>", html, flags=re.I)
    if m:
        footer = m.group(0)
    relay_heading = bool(re.search(r"EPISODE\s*1\s*(?:[—\-]|\&mdash;).{0,80}(?:12\s+CIVILISATIONAL\s+RELAYS|Civilisational Relays)", html, re.I))
    trilogy_cards = re.findall(r'data-i18n="home\.ep[123]\.title"', trilogy)
    footer_lines = re.findall(r"Episode\s*[123]\s*:", footer, flags=re.I)
    return {
        "hero_book_panel": bool(re.search(r'data-i18n="home\.hero\.book"', html)),
        "book_cover_in_section": bool(re.search(r'id="section-book"[\s\S]*TMCfiwGkUBtperTy\.jpg', html)),
        "relay_heading_episode_1": relay_heading,
        "trilogy_episode_cards": trilogy_cards,
        "footer_episode_lines": footer_lines,
    }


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

    blocks = repeated_blocks(html)
    add(results, f"{label}: book cover shown in the book section", blocks["book_cover_in_section"], blocks)
    add(results, f"{label}: repeated hero book panel is off", not blocks["hero_book_panel"], blocks)
    add(results, f"{label}: relay heading does not begin EPISODE 1", not blocks["relay_heading_episode_1"], blocks)
    add(results, f"{label}: trilogy episode cards are not repeated beside the plate", not blocks["trilogy_episode_cards"], blocks["trilogy_episode_cards"])
    add(results, f"{label}: footer does not repeat Episode 1 to 3 lines", not blocks["footer_episode_lines"], blocks["footer_episode_lines"])

    heading_vals = parser.i18n.get("home.relays.title") or []
    expected_heading = std["relays_heading"]["en"]
    add(results, f"{label}: relay heading restored",
        bool(heading_vals) and all(norm(v) == norm(expected_heading) for v in heading_vals)
        and "FRACTAL CONNECTOR" in text,
        heading_vals, expected_heading)

    unique_ok = all(norm(std["english"][key]) in text for key in (
        "home.ep1.subtitle", "home.ep1.desc", "home.ep2.subtitle", "home.ep2.desc",
        "home.ep3.subtitle", "home.ep3.desc"))
    add(results, f"{label}: unique trilogy descriptions remain reachable", unique_ok, {
        key: std["english"][key] for key in (
            "home.ep1.subtitle", "home.ep1.desc", "home.ep2.subtitle", "home.ep2.desc",
            "home.ep3.subtitle", "home.ep3.desc")
    })
    dest = std["episode_destinations"]
    add(results, f"{label}: episode destinations remain reachable",
        dest["ep1"] in html and dest["ep2"] in html and dest["ep3"] in html, dest)
    add(results, f"{label}: race tracker link present", std["race"]["nav_href"] in html, std["race"]["nav_href"])

    inventory = inventory_images(html, image_loader.base, image_loader)
    add(results, f"{label}: every displayed image and poster inventoried",
        inventory["displayed_stills"] > 0 and not inventory["unread"] and inventory["read"] == inventory["displayed_stills"],
        {"displayed_stills": inventory["displayed_stills"], "read": inventory["read"], "unread": inventory["unread"],
         "images": [{"image": item["image"], "file": item["file"], "read": item["read"],
                     "printed_episode_words": item.get("printed_episode_words")} for item in inventory["images"]]})
    add(results, f"{label}: printed episode words on displayed images",
        not inventory["unread"] and inventory["read"] == inventory["displayed_stills"], {
        "displayed_stills": inventory["displayed_stills"],
        "read": inventory["read"],
        "images_with_episode_words": inventory["printed_episode_words"],
        "images_without_episode_words": inventory["read"] - len(inventory["printed_episode_words"]),
        "unread": inventory["unread"],
    })
    missing_verified = []
    displayed_keys = {plate_key(src) for src in collect_displayed_stills(html)}
    reported_keys = {plate_key(item["image"]) for item in inventory["printed_episode_words"]}
    for key, words in VERIFIED_PLATE_TEXT.items():
        if key in displayed_keys and key not in reported_keys:
            missing_verified.append({"image": key, "printed": words})
    add(results, f"{label}: verified plate episode words are reported", not missing_verified, missing_verified)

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
    for src in collect_displayed_stills(html):
        try:
            image_loader(src)
        except Exception as exc:
            broken.append({"src": src, "error": str(exc)})
    add(results, f"{label}: landing images load", not broken, broken[:12])

    links = check_links_and_anchors(html, image_loader.base)
    add(results, f"{label}: landing links and anchors work", not links["broken"], links)
    add(results, f"{label}: landing unresolved links", not links["unresolved"], links["unresolved"])
    for name, ok, actual in check_public_routes(image_loader.base, std, html):
        add(results, f"{label}: {name}", ok, actual)

    # Proposal only.
    missing_groups = [g for g in std["proposal_groups"] if parser.summaries.count(g) != 1]
    add(results, f"{label}: proposal six landing groups present once", not missing_groups, missing_groups, kind="proposal")


def collect_hrefs(html: str) -> list[str]:
    return re.findall(r'''(?:href|src|data-src|data-full-src|poster|data-poster)=["']([^"']+)["']''', html, flags=re.I)


def request_status(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.status, resp.geturl(), None
    except urllib.error.HTTPError as exc:
        return exc.code, url, str(exc)
    except Exception as exc:
        return None, url, str(exc)


def check_links_and_anchors(html: str, base: str) -> dict:
    parser = LandingParser()
    parser.feed(html)
    ids = set(parser.ids)
    broken = []
    unresolved = []
    checked = []
    seen = set()
    origin = urlparse(base)
    for href in collect_hrefs(html):
        href = (href or "").strip()
        if not href or href in seen:
            continue
        seen.add(href)
        if href.startswith(("mailto:", "javascript:", "data:", "tel:")):
            continue
        if href.startswith("#"):
            target = href[1:]
            ok = (not target) or target in ids
            checked.append({"href": href, "ok": ok})
            if not ok:
                broken.append({"href": href, "error": "missing anchor"})
            continue
        if href.startswith("site.html#") or href.startswith("/site.html#") or href.startswith("/#"):
            target = href.split("#", 1)[1]
            ok = target in ids
            checked.append({"href": href, "ok": ok})
            if not ok:
                broken.append({"href": href, "error": "missing anchor"})
            continue
        full = href if href.startswith("http") else urljoin(base + "/", href)
        parsed = urlparse(full)
        same_origin = parsed.netloc == origin.netloc
        status, final, error = request_status(full)
        item = {"href": href, "url": full, "status": status, "final": final, "error": error}
        checked.append(item)
        if same_origin and status != 200:
            broken.append(item)
        elif (not same_origin) and status in (404, 410):
            broken.append(item)
    return {"checked": len(checked), "broken": broken, "unresolved": unresolved}


def fetch_text(url: str) -> tuple[int | None, str, str]:
    status, final, error = request_status(url)
    if status != 200:
        return status, "", error or final
    try:
        return status, fetch(url).decode("utf-8", "replace"), final
    except Exception as exc:
        return status, "", str(exc)


def check_public_routes(base: str, std: dict, landing_html: str) -> list[tuple[str, bool, object]]:
    results = []
    race_std = std["race"]
    nodes_std = std["nodes"]
    landing_has_race = 'href="/race"' in landing_html or "href='/race'" in landing_html
    landing_has_nodes = 'href="/nodes"' in landing_html or "href='/nodes'" in landing_html
    results.append(("landing keeps RACE TRACKER link", landing_has_race, "/race" if landing_has_race else "missing"))
    results.append(("landing keeps NODE REGISTER link", landing_has_nodes, "/nodes" if landing_has_nodes else "missing"))

    race_status, race_html, race_final = fetch_text(urljoin(base + "/", "race"))
    race_ok = race_status == 200
    stub_marks = [
        "This stub does not invent follower counts",
        "If Daystar keeps a race board",
        "race board stub (Actionable pack t1162u)",
        "x-growth-race.html",
    ]
    stub_hits = [mark for mark in stub_marks if mark in race_html]
    day_rows = len(re.findall(r'class="day">D\d+<', race_html))
    actual_cells = re.findall(r'class="num actual">([^<]+)<', race_html)
    recorded = [cell for cell in actual_cells if cell not in ("—", "-", "")]
    missing_actuals = sum(1 for cell in actual_cells if cell == "—")
    race_detail = {
        "status": race_status,
        "final": race_final,
        "day_rows": day_rows,
        "recorded_actuals": recorded,
        "missing_actuals": missing_actuals,
        "stub_hits": stub_hits,
        "manus": "manus.space" in race_html or "files.manuscdn.com" in race_html,
    }
    results.append(("/race shows the historical race tracker", race_ok and race_std["title"] in race_html and not stub_hits, race_detail))
    results.append(("/race is the historical record, not live figures",
                    race_ok and race_std["historical_notice"] in race_html and "not a current live follower count" in race_html,
                    race_detail))
    results.append(("/race keeps 61 snapshot rows and only the recorded actuals",
                    race_ok and day_rows == race_std["snapshot_rows"] and recorded == [str(n) for n in race_std["recorded_actuals"]] and missing_actuals == race_std["snapshot_rows"] - len(race_std["recorded_actuals"]),
                    race_detail))
    results.append(("/race does not depend on the old Manus host or the internal stub",
                    race_ok and not race_detail["manus"] and "x-growth-race" not in (race_final or ""),
                    race_detail))

    nodes_status, nodes_html, nodes_final = fetch_text(urljoin(base + "/", "nodes"))
    confirmed = len(re.findall(r'<td class="node">\d{3}</td>', nodes_html))
    pending = len(re.findall(r'<td class="node dim">\d{3}</td>', nodes_html))
    challenges = len(re.findall(r'class="challenge"', nodes_html))
    admin_marks = [mark for mark in ("Add New Node", "ADMIN MODE", "Edit title", "Seed", "LOG DAY") if mark in nodes_html]
    nodes_detail = {
        "status": nodes_status,
        "final": nodes_final,
        "confirmed": confirmed,
        "pending": pending,
        "challenges": challenges,
        "admin_marks": admin_marks,
        "manus": "manus.space" in nodes_html,
        "email": bool(re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", nodes_html)),
    }
    results.append(("/nodes shows the restored Node Register",
                    nodes_status == 200 and nodes_std["title"] in nodes_html and "PENDING NODES" in nodes_html and "CHALLENGE CARDS ISSUED" in nodes_html,
                    nodes_detail))
    results.append(("/nodes keeps 17 confirmed, 12 pending and 5 challenge cards",
                    nodes_status == 200 and confirmed == nodes_std["confirmed"] and pending == nodes_std["pending"] and challenges == nodes_std["challenges"],
                    nodes_detail))
    results.append(("/nodes is read-only and uses no private fields or Manus host",
                    nodes_status == 200 and not admin_marks and not nodes_detail["manus"] and not nodes_detail["email"],
                    nodes_detail))
    return results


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
        if url not in IMAGE_CACHE:
            data = fetch(url)
            if len(data) < 32:
                raise RuntimeError("image too small")
            IMAGE_CACHE[url] = data
        return IMAGE_CACHE[url]

    load_image.base = base

    stamp = str(time.time_ns())
    for label, path in (("home", "/"), ("site", "/site.html")):
        url = f"{base}{path}?check={stamp}"
        try:
            html = fetch(url).decode("utf-8", "replace") if args.no_browser else render_dom(url, args.width, args.height, "en")
        except Exception as exc:
            add(results, f"{label}: fetch", False, str(exc))
            continue
        check_page(label, html, std, results, load_image)

    if not args.no_browser:
        for lang, expected_heading in std["relays_heading"].items():
            if lang == "en":
                continue
            url = f"{base}/?check={stamp}&lang={lang}"
            try:
                html = render_dom(url, args.width, args.height, lang)
            except Exception as exc:
                add(results, f"lang-{lang}: rendered fetch", False, str(exc))
                continue
            parser = LandingParser()
            parser.feed(html)
            heading = (parser.i18n.get("home.relays.title") or [""])[0]
            add(results, f"lang-{lang}: relay heading",
                norm(heading) == norm(expected_heading) and "第一集" not in heading and "EPISODE 1" not in heading.upper(),
                heading, expected_heading)
            text = visible_text(parser)
            add(results, f"lang-{lang}: book cover still shown", "TMCfiwGkUBtperTy.jpg" in html, "TMCfiwGkUBtperTy.jpg")
            add(results, f"lang-{lang}: Explorer before Student",
                "Explorer" in text and "Student" in text and text.find("Explorer") < text.find("Student"), text[text.find("Explorer")-20:text.find("Student")+20] if "Explorer" in text else text[:80])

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
        if r["check"].endswith("printed episode words on displayed images"):
            print("  inventory:", json.dumps(r["actual"], ensure_ascii=False))
        if r["check"].endswith("every displayed image and poster inventoried"):
            summary = {k: r["actual"][k] for k in ("displayed_stills", "read", "unread") if k in r["actual"]}
            print("  inventory:", json.dumps(summary, ensure_ascii=False))
            for item in r["actual"].get("images") or []:
                words = item.get("printed_episode_words") or "-"
                print(f"    {item.get('file')}: {words}")
    print(f"Nigel-requirement failures: {failed} of {len(nigel)}.")
    print("Translation failures remain until PR 82 is merged, unless those files already match the standard.")
    if args.output:
        with open(args.output, "x", encoding="utf-8") as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
