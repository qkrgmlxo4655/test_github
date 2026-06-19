#!/usr/bin/env python3
"""Validate the small static site without external dependencies."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title_depth = 0
        self.title_text: list[str] = []
        self.local_references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "title":
            self.title_depth += 1

        reference = attributes.get("href") or attributes.get("src")
        if reference:
            parsed = urlparse(reference)
            if not parsed.scheme and not parsed.netloc and not reference.startswith("#"):
                self.local_references.append(parsed.path)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.title_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.title_depth:
            self.title_text.append(data.strip())


def main() -> None:
    index = ROOT / "index.html"
    if not index.is_file():
        raise SystemExit("index.html 파일이 없습니다.")

    parser = SiteParser()
    parser.feed(index.read_text(encoding="utf-8"))

    if not "".join(parser.title_text).strip():
        raise SystemExit("index.html의 title이 비어 있습니다.")

    missing = [path for path in parser.local_references if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit(f"존재하지 않는 로컬 파일 참조: {', '.join(missing)}")

    print("정적 사이트 검증 통과")


if __name__ == "__main__":
    main()
