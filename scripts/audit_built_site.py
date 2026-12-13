#!/usr/bin/env python3
"""Deterministic post-build audit for every assembled HTML page in dist/.

Checks:
  1. humanizer-ru scan per page (strips U+2060 build joiners, passes --genre legal on legal paths)
  2. ru-text (Ilyakhov) stop-words, bureaucratic determiners, clichés, em-dashes, custom banned words
  3. SEO & HTML integrity: title/description/H1 counts, title==h1, H1 length, heading skips,
     broken #anchors, missing local SVG <use> symbol targets, internal rel="nofollow".

Usage:
  python3 audit_built_site.py --dist dist --domain https://example.ru
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import pathlib
import re
import subprocess
import sys
from html.parser import HTMLParser
from typing import Any
from urllib.parse import urlparse


SKIP_TAGS = {"script", "style", "noscript", "svg", "template"}
BLOCK_TAGS = {
    "p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "dt", "dd",
    "blockquote", "figcaption", "article", "section", "div", "br", "summary",
}

# Literal IT/legal noun contexts where "данные/данных" or statutory "не является публичной офертой" are NOT bureaucracy
IT_DATA_EXEMPT_RE = re.compile(
    r"(?:не\s+является\s+публичной\s+офертой|"
    r"баз[ауеы]\s+данных|обработк[ауеи]\s+(?:персональных\s+)?данных|"
    r"персональн\w+\s+данн\w+|передач[ауеи]\s+данных|утечк\w*\s+данных|"
    r"хранени\w+\s+данных|защит\w+\s+данных|экспорт\w*\s+данных|импорт\w*\s+данных|"
    r"обмен\w*\s+данных|выгрузк\w+\s+данных|синхронизац\w+\s+данных|"
    r"ввод\w*\s+данных|анализ\w*\s+данных|сбор\w*\s+данных|доступ\w*\s+к\s+данным|"
    r"по\s+данным|к\s+данным|с\s+данными|учёт\w*\s+данных|"
    r"данн\w+\s+(?:условн|реальн|открыт|клиент|пользовател|студент|"
    r"из\s+|в\s+|по\s+|о\s+|об\s+|для\s+|с\s+|на\s+|сайт|таблиц|отчёт|метрик|яндекс|1с|crm|реестр))",
    re.I,
)

RU_TEXT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("бюрократ. «данный/данная/данное»", re.compile(r"\bданн(?:ый|ая|ое|ого|ой|ому|ым|ом|ую)\b", re.I)),
    ("канцелярит «является/являются»", re.compile(r"\bявля(?:ется|ются|ясь)\b", re.I)),
    ("канцелярит «осуществлять»", re.compile(r"\bосуществл\w+\b", re.I)),
    ("канцелярит «в рамках»", re.compile(r"\bв\s+рамках\b", re.I)),
    ("штамп «на сегодняшний день»", re.compile(r"\bна\s+сегодняшний\s+день\b", re.I)),
    ("штамп «индивидуальный подход»", re.compile(r"\bиндивидуальн\w+\s+подход\w*\b", re.I)),
    ("штамп «высокое качество»", re.compile(r"\bвысок\w+\s+качеств\w*\b", re.I)),
    ("штамп «широкий спектр»", re.compile(r"\bширок\w+\s+спектр\w*\b", re.I)),
    ("штамп «динамично развивающ...»", re.compile(r"\bдинамично\s+развивающ\w*\b", re.I)),
    ("штамп «команда профессионалов»", re.compile(r"\bкоманд[аеуы]\s+профессионалов\b", re.I)),
    ("штамп «в кратчайшие сроки»", re.compile(r"\bв\s+кратчайшие\s+сроки\b", re.I)),
    ("штамп «оптимальное решение»", re.compile(r"\bоптимальн\w+\s+решени\w*\b", re.I)),
]


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_chunks: list[str] = []
        self.description: str = ""
        self.is_noindex: bool = False
        self.headings: list[tuple[int, str]] = []
        self.ids: set[str] = set()
        self.links: list[tuple[str, str]] = []
        self.svg_uses: list[str] = []
        self.main_chunks: list[str] = []
        self.body_chunks: list[str] = []

        self._in_title = False
        self._in_main = 0
        self._in_body = 0
        self._skip_depth = 0
        self._cur_heading_level = 0
        self._cur_heading_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        amap = {k.lower(): (v or "") for k, v in attrs}
        if "id" in amap and amap["id"]:
            self.ids.add(amap["id"])

        if tag == "use":
            href = amap.get("href") or amap.get("xlink:href") or ""
            if href.startswith("#"):
                self.svg_uses.append(href[1:])

        if tag == "a":
            href = amap.get("href", "")
            rel = amap.get("rel", "")
            if href:
                self.links.append((href, rel))

        if tag == "meta" and amap.get("name", "").lower() == "description":
            self.description = amap.get("content", "").strip()
        if tag == "meta" and amap.get("name", "").lower() == "robots":
            if "noindex" in amap.get("content", "").lower():
                self.is_noindex = True

        if tag == "title":
            self._in_title = True

        if tag in SKIP_TAGS:
            self._skip_depth += 1
            return

        if tag == "main":
            self._in_main += 1
        if tag == "body":
            self._in_body += 1

        if self._skip_depth == 0:
            if len(tag) == 2 and tag[0] == "h" and tag[1] in "123456":
                self._cur_heading_level = int(tag[1])
                self._cur_heading_buf = []
            if tag in BLOCK_TAGS:
                if self._in_main > 0:
                    self.main_chunks.append("\n")
                if self._in_body > 0:
                    self.body_chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag in SKIP_TAGS:
            self._skip_depth = max(0, self._skip_depth - 1)
            return
        if tag == "main":
            self._in_main = max(0, self._in_main - 1)
        if tag == "body":
            self._in_body = max(0, self._in_body - 1)
        if self._cur_heading_level and tag == f"h{self._cur_heading_level}":
            txt = re.sub(r"\s+", " ", "".join(self._cur_heading_buf)).strip()
            self.headings.append((self._cur_heading_level, txt))
            self._cur_heading_level = 0
            self._cur_heading_buf = []
        if self._skip_depth == 0 and tag in BLOCK_TAGS:
            if self._in_main > 0:
                self.main_chunks.append("\n")
            if self._in_body > 0:
                self.body_chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_chunks.append(data)
        if self._skip_depth > 0:
            return
        if self._cur_heading_level:
            self._cur_heading_buf.append(data)
        if self._in_main > 0:
            self.main_chunks.append(data)
        if self._in_body > 0:
            self.body_chunks.append(data)


def clean_visible_text(raw_chunks: list[str]) -> str:
    txt = "".join(raw_chunks)
    # Strip build-time invisible word joiners / BOM / zero-width spaces
    txt = txt.replace("\u2060", "").replace("\ufeff", "").replace("\u200b", "")
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in txt.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def rel_url_from_file(dist_dir: pathlib.Path, html_file: pathlib.Path) -> str:
    rel = html_file.relative_to(dist_dir).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def is_internal_href(href: str, domain_host: str) -> bool:
    if href.startswith(("#", "mailto:", "tel:", "javascript:")):
        return False
    if href.startswith("/"):
        return not href.startswith("//")
    parsed = urlparse(href)
    if not parsed.scheme:
        return True
    return bool(domain_host and parsed.netloc.lower() == domain_host.lower())


def run_humanizer(
    py_bin: pathlib.Path,
    scan_script: pathlib.Path,
    text: str,
    legal: bool,
) -> tuple[int | None, list[str]]:
    if not text.strip() or len(text.split()) < 15:
        return 100, []
    cmd = [str(py_bin), str(scan_script)]
    if legal:
        cmd.extend(["--genre", "legal"])
    cmd.append("-")
    proc = subprocess.run(cmd, input=text, text=True, capture_output=True, timeout=30)
    out = proc.stdout + "\n" + proc.stderr
    m_score = re.search(r"ЧИСТОТА:\s*(\d+)/100", out)
    score = int(m_score.group(1)) if m_score else None
    hard_bans: list[str] = []
    in_hb = False
    for ln in out.splitlines():
        if ln.strip().startswith("HARD BANS:"):
            in_hb = True
            continue
        if in_hb:
            if not ln.strip():
                in_hb = False
                continue
            if "⛔" in ln:
                hard_bans.append(ln.strip())
    return score, hard_bans


def audit_page(
    dist_dir: pathlib.Path,
    html_file: pathlib.Path,
    domain_host: str,
    legal_prefixes: tuple[str, ...],
    ban_words: list[str],
    max_h1_chars: int,
    hum_py: pathlib.Path | None,
    hum_script: pathlib.Path | None,
) -> dict[str, Any]:
    url = rel_url_from_file(dist_dir, html_file)
    is_legal = any(url.startswith(p) for p in legal_prefixes)
    raw_html = html_file.read_text(encoding="utf-8", errors="replace")

    parser = PageParser()
    parser.feed(raw_html)

    title = re.sub(r"\s+", " ", "".join(parser.title_chunks)).strip()
    desc = parser.description
    text = clean_visible_text(parser.main_chunks if parser.main_chunks else parser.body_chunks)

    h1s = [txt for lvl, txt in parser.headings if lvl == 1]
    h1_text = h1s[0] if h1s else ""

    blockers: list[str] = []
    warnings: list[str] = []
    is_noindex = parser.is_noindex

    if not title and not is_noindex:
        blockers.append("missing <title>")
    elif title and not is_noindex and (len(title) < 25 or len(title) > 78):
        warnings.append(f"title length {len(title)}")

    if not desc and not is_noindex:
        warnings.append("missing meta description")
    elif desc and not is_noindex and (len(desc) < 60 or len(desc) > 175):
        warnings.append(f"description length {len(desc)}")

    if len(h1s) == 0 and not is_noindex:
        blockers.append("missing <h1>")
    elif len(h1s) > 1 and not is_noindex:
        warnings.append(f"multiple <h1> ({len(h1s)})")
    elif len(h1s) == 1 and not is_noindex:
        if len(h1_text) > max_h1_chars:
            warnings.append(f"long H1 ({len(h1_text)} chars > {max_h1_chars})")
        if title and h1_text.lower() == title.lower():
            warnings.append("title === H1 (duplicate snippet)")

    # Heading skips
    prev_lvl = 0
    for lvl, _txt in parser.headings:
        if prev_lvl and lvl > prev_lvl + 1:
            warnings.append(f"heading skip h{prev_lvl}->h{lvl}")
            break
        prev_lvl = lvl

    # Broken local #anchors & internal rel=nofollow
    broken_anchors: list[str] = []
    internal_nofollow: list[str] = []
    for href, rel in parser.links:
        if href.startswith("#") and len(href) > 1:
            target = href[1:]
            if target not in parser.ids:
                broken_anchors.append(href)
        if "nofollow" in rel.lower() and is_internal_href(href, domain_host):
            internal_nofollow.append(href)

    if broken_anchors:
        blockers.append(f"broken anchors: {', '.join(sorted(set(broken_anchors))[:5])}")
    if internal_nofollow:
        blockers.append(f"internal rel=nofollow: {', '.join(sorted(set(internal_nofollow))[:5])}")

    # Missing local SVG symbol targets
    missing_svgs = sorted({u for u in parser.svg_uses if u not in parser.ids})
    if missing_svgs:
        blockers.append(f"missing SVG symbols: {', '.join('#' + s for s in missing_svgs[:5])}")

    # Em-dash check in rendered visible text
    em_count = text.count("—")
    if em_count > 0:
        blockers.append(f"em-dash found x{em_count}")

    # ru-text stop-words (skip legal pages for statutory wording like "является офертой")
    ru_hits: list[str] = []
    if not is_legal:
        scrubbed = IT_DATA_EXEMPT_RE.sub("", text)
        for label, pat in RU_TEXT_PATTERNS:
            found = pat.findall(scrubbed)
            if found:
                ru_hits.append(f"{label} x{len(found)}")
        for bw in ban_words:
            if not bw:
                continue
            bw_re = re.compile(rf"(?<!\w){re.escape(bw)}(?!\w)", re.I)
            cnt = len(bw_re.findall(text))
            if cnt:
                ru_hits.append(f"запрещ. «{bw}» x{cnt}")

    # humanizer-ru per-page scan
    hum_score: int | None = None
    hum_hard_bans: list[str] = []
    if hum_py and hum_script:
        hum_score, hum_hard_bans = run_humanizer(hum_py, hum_script, text, is_legal)
        if hum_hard_bans:
            blockers.append(f"humanizer hard bans: {'; '.join(hum_hard_bans[:3])}")

    return {
        "url": url,
        "file": str(html_file.relative_to(dist_dir)),
        "is_legal": is_legal,
        "title": title,
        "h1": h1_text,
        "words": len(text.split()),
        "humanizer_score": hum_score,
        "humanizer_hard_bans": hum_hard_bans,
        "ru_text_hits": ru_hits,
        "blockers": blockers,
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit every built HTML page in dist/ for copy, humanizer-ru, and SEO integrity.")
    ap.add_argument("--dist", required=True, help="Path to built HTML directory (e.g. dist)")
    ap.add_argument("--domain", default="", help="Site URL (e.g. https://example.com) for internal link detection")
    ap.add_argument("--skip-prefix", default="", help="Comma-separated URL prefixes to skip (e.g. /blog/,/404)")
    ap.add_argument(
        "--legal-prefix",
        default="/legal/,/privacy/,/consent/,/offer/,/requisites/,/policy/,/soglasie/,/politika/,/oferta/,/rekvizity/",
        help="Comma-separated URL prefixes treated as legal register",
    )
    ap.add_argument("--min-score", type=int, default=90, help="Target minimum humanizer-ru purity score (default 90)")
    ap.add_argument("--max-h1-chars", type=int, default=75, help="Max H1 character length warning threshold (default 75)")
    ap.add_argument("--ban-words", default="под ключ,админка,лучший,№1", help="Comma-separated vitrine banned phrases")
    ap.add_argument("--no-humanizer", action="store_true", help="Skip external humanizer-ru scanner")
    ap.add_argument("--workers", type=int, default=6, help="Parallel worker threads for humanizer-ru")
    ap.add_argument("--json-out", default="", help="Optional path to write full JSON report")
    args = ap.parse_args()

    dist_dir = pathlib.Path(args.dist).resolve()
    if not dist_dir.is_dir():
        print(f"ERROR: dist directory not found: {dist_dir}", file=sys.stderr)
        return 1

    domain_host = urlparse(args.domain).netloc if args.domain else ""
    skip_prefixes = tuple(p.strip() for p in args.skip_prefix.split(",") if p.strip())
    legal_prefixes = tuple(p.strip() for p in args.legal_prefix.split(",") if p.strip())
    ban_words = [w.strip() for w in args.ban_words.split(",") if w.strip()]

    # Auto-detect humanizer-ru installation
    hum_py: pathlib.Path | None = None
    hum_script: pathlib.Path | None = None
    if not args.no_humanizer:
        cand_py = pathlib.Path(os.path.expanduser("~/.humanizer-ru/bin/python"))
        cand_script = pathlib.Path(os.path.expanduser("~/.claude/skills/humanizer-ru/scripts/scan.py"))
        if cand_py.is_file() and cand_script.is_file():
            hum_py, hum_script = cand_py, cand_script
        else:
            print("WARN: humanizer-ru not found at ~/.humanizer-ru/bin/python; running HTML/SEO/ru-text checks only.", file=sys.stderr)

    html_files = sorted(dist_dir.rglob("*.html"))
    target_files: list[pathlib.Path] = []
    for f in html_files:
        u = rel_url_from_file(dist_dir, f)
        if u.endswith("/404.html") or u == "/404.html":
            continue
        if any(u.startswith(sp) for sp in skip_prefixes):
            continue
        target_files.append(f)

    if not target_files:
        print(f"ERROR: no HTML pages matched in {dist_dir}", file=sys.stderr)
        return 1

    results: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = [
            pool.submit(
                audit_page,
                dist_dir,
                f,
                domain_host,
                legal_prefixes,
                ban_words,
                args.max_h1_chars,
                hum_py,
                hum_script,
            )
            for f in target_files
        ]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    results.sort(key=lambda r: r["url"])

    # Check duplicate <title> across site
    title_map: dict[str, list[str]] = {}
    for r in results:
        if r["title"]:
            title_map.setdefault(r["title"], []).append(r["url"])
    dup_titles = {t: urls for t, urls in title_map.items() if len(urls) > 1}
    for _t, urls in dup_titles.items():
        for r in results:
            if r["url"] in urls:
                r["warnings"].append(f"duplicate title with {len(urls) - 1} other page(s)")

    scores = [r["humanizer_score"] for r in results if r["humanizer_score"] is not None]
    avg_score = (sum(scores) / len(scores)) if scores else 0.0
    below_min = [r for r in results if r["humanizer_score"] is not None and r["humanizer_score"] < args.min_score]
    with_blockers = [r for r in results if r["blockers"]]
    with_ru_hits = [r for r in results if r["ru_text_hits"]]
    total_hb = sum(len(r["humanizer_hard_bans"]) for r in results)

    print(f"=== Built Site Audit: {dist_dir} ===")
    print(f"Pages audited:       {len(results)}")
    if scores:
        print(f"humanizer-ru avg:    {avg_score:.1f}/100 (min {min(scores)}, max {max(scores)})")
        print(f"humanizer-ru >= {args.min_score}:  {len(scores) - len(below_min)}/{len(scores)}")
        print(f"humanizer hard bans: {total_hb}")
    print(f"Pages w/ blockers:   {len(with_blockers)}")
    print(f"Pages w/ ru-text:    {len(with_ru_hits)}")
    print(f"Duplicate titles:    {len(dup_titles)}")

    if with_blockers:
        print("\n--- BLOCKERS (fix before deploy) ---")
        for r in with_blockers:
            print(f"  [FAIL] {r['url']}: {' | '.join(r['blockers'])}")

    if with_ru_hits:
        print("\n--- RU-TEXT / BANNED PHRASES ---")
        for r in with_ru_hits[:25]:
            print(f"  [RU]   {r['url']}: {', '.join(r['ru_text_hits'])}")
        if len(with_ru_hits) > 25:
            print(f"  ... and {len(with_ru_hits) - 25} more pages")

    if below_min:
        print(f"\n--- HUMANIZER-RU < {args.min_score}/100 ---")
        for r in sorted(below_min, key=lambda x: x["humanizer_score"] or 0)[:20]:
            print(f"  [LOW]  {r['url']}: {r['humanizer_score']}/100")

    warn_pages = [r for r in results if r["warnings"]]
    if warn_pages:
        print(f"\n--- WARNINGS ({len(warn_pages)} pages, showing up to 20) ---")
        for r in warn_pages[:20]:
            print(f"  [WARN] {r['url']}: {' | '.join(r['warnings'])}")

    if args.json_out:
        out_p = pathlib.Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nJSON report written to {out_p}")

    return 1 if with_blockers else 0


if __name__ == "__main__":
    raise SystemExit(main())
