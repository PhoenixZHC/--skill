#!/usr/bin/env python3
"""Download Mao Zedong source pages from the Chinese Marxists archive."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable
from urllib.parse import urldefrag, urljoin, urlparse
from urllib.request import Request, urlopen


INDEX_URL = "https://www.marxists.org/chinese/maozedong/"
USER_AGENT = "seek-truth-from-facts-source-downloader/1.0"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")


@dataclass
class Link:
    title: str
    url: str


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[Link] = []
        self._href: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "a":
            return
        attrs_dict = dict(attrs)
        href = attrs_dict.get("href")
        if href:
            self._href = href
            self._text = []

    def handle_data(self, data: str) -> None:
        if self._href:
            self._text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self._href:
            title = normalize_space("".join(self._text))
            self.links.append(Link(title=title, url=self._href))
            self._href = None
            self._text = []


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in {"script", "style", "noscript"}:
            self._skip_depth += 1
        if tag.lower() in {"p", "br", "div", "h1", "h2", "h3", "h4", "li", "tr"}:
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in {"script", "style", "noscript"} and self._skip_depth:
            self._skip_depth -= 1
        if tag.lower() in {"p", "div", "h1", "h2", "h3", "h4", "li", "tr"}:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth:
            return
        text = normalize_space(data)
        if text:
            self.parts.append(text)

    def text(self) -> str:
        raw = " ".join(self.parts)
        raw = re.sub(r"[ \t\r\f\v]+", " ", raw)
        raw = re.sub(r"\n\s+", "\n", raw)
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        return raw.strip() + "\n"


def normalize_space(value: str) -> str:
    return re.sub(r"\s+", " ", value.replace("\u3000", " ")).strip()


def fetch_bytes(url: str, timeout: int) -> tuple[bytes, str | None]:
    req = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(req, timeout=timeout) as response:
        content_type = response.headers.get("content-type")
        return response.read(), content_type


def decode_html(data: bytes, content_type: str | None) -> str:
    candidates: list[str] = []
    if content_type:
        match = re.search(r"charset=([\w.-]+)", content_type, flags=re.I)
        if match:
            candidates.append(match.group(1))
    head = data[:4096].decode("ascii", errors="ignore")
    match = re.search(r"charset=['\"]?([\w.-]+)", head, flags=re.I)
    if match:
        candidates.append(match.group(1))
    candidates.extend(["utf-8", "gb18030", "big5"])
    for encoding in dict.fromkeys(candidates):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def discover_links(index_html: str, base_url: str, include_pdf: bool) -> list[Link]:
    parser = LinkParser()
    parser.feed(index_html)
    links: list[Link] = []
    seen: set[str] = set()
    for link in parser.links:
        if not link.title:
            continue
        absolute, _fragment = urldefrag(urljoin(base_url, link.url))
        parsed = urlparse(absolute)
        if parsed.netloc.lower() != "www.marxists.org":
            continue
        if not parsed.path.startswith("/chinese/maozedong/"):
            continue
        lower = parsed.path.lower()
        is_text_page = lower.endswith((".htm", ".html", ".txt")) or lower.endswith("/maozedong/")
        is_pdf = lower.endswith(".pdf")
        if not is_text_page and not (include_pdf and is_pdf):
            continue
        if absolute == base_url.rstrip("/"):
            continue
        if absolute in seen:
            continue
        seen.add(absolute)
        links.append(Link(title=link.title, url=absolute))
    return links


def safe_name(index: int, title: str, url: str) -> str:
    suffix = Path(urlparse(url).path).suffix.lower() or ".html"
    stem = normalize_space(title)[:80]
    stem = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", stem)
    stem = stem.strip(" ._") or Path(urlparse(url).path).stem or "source"
    return f"{index:04d}-{stem}{suffix}"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def portable_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def print_safe(message: str) -> None:
    try:
        print(message)
    except UnicodeEncodeError:
        encoding = sys.stdout.encoding or "utf-8"
        print(message.encode(encoding, errors="replace").decode(encoding, errors="replace"))


def iter_limited(items: list[Link], limit: int | None) -> Iterable[tuple[int, Link]]:
    selected = items if limit is None else items[:limit]
    for index, item in enumerate(selected, start=1):
        yield index, item


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--index-url", default=INDEX_URL)
    parser.add_argument("--out", default="sources/originals")
    parser.add_argument("--include-pdf", action="store_true")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--delay", type=float, default=0.2)
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    out_dir = Path(args.out)
    raw_dir = out_dir / "raw-html"
    text_dir = out_dir / "text"
    raw_dir.mkdir(parents=True, exist_ok=True)
    text_dir.mkdir(parents=True, exist_ok=True)

    index_bytes, content_type = fetch_bytes(args.index_url, args.timeout)
    index_html = decode_html(index_bytes, content_type)
    links = discover_links(index_html, args.index_url, args.include_pdf)

    manifest: list[dict[str, object]] = []
    for index, link in iter_limited(links, args.limit):
        file_name = safe_name(index, link.title, link.url)
        raw_path = raw_dir / file_name
        text_path = text_dir / (Path(file_name).stem + ".txt")
        status = "ok"
        error = ""
        size = 0
        digest = ""
        try:
            item_content_type = None
            if raw_path.exists():
                data = raw_path.read_bytes()
                status = "cached"
            else:
                data, item_content_type = fetch_bytes(link.url, args.timeout)
                raw_path.write_bytes(data)
            size = len(data)
            digest = sha256(data)
            if not raw_path.suffix.lower().endswith(".pdf"):
                if not text_path.exists():
                    html = decode_html(data, item_content_type)
                    extractor = TextExtractor()
                    extractor.feed(html)
                    text_path.write_text(extractor.text(), encoding="utf-8")
            else:
                text_path = Path("")
        except Exception as exc:  # noqa: BLE001
            status = "error"
            error = f"{type(exc).__name__}: {exc}"
        manifest.append(
            {
                "index": index,
                "title": link.title,
                "url": link.url,
                "raw_file": portable_path(raw_path),
                "text_file": portable_path(text_path) if text_path else "",
                "status": status,
                "error": error,
                "bytes": size,
                "sha256": digest,
            }
        )
        print_safe(f"[{status}] {index}/{len(links)} {link.title}")
        if args.delay:
            time.sleep(args.delay)

    write_json(out_dir / "manifest.json", manifest)
    ok_count = sum(1 for item in manifest if item["status"] in {"ok", "cached"})
    print_safe(f"Downloaded or reused {ok_count}/{len(manifest)} items into {out_dir}")
    return 0 if ok_count == len(manifest) else 1


if __name__ == "__main__":
    sys.exit(main())
