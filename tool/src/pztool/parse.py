"""問題ページの内容（ブックマークレットのJSON、または保存したHTML）から問題IDと名前、入出力例を取り出す。"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from html.parser import HTMLParser


@dataclass
class Problem:
    problem_id: str
    name: str
    samples: list[tuple[str, str]] = field(default_factory=list)

    @property
    def dir_name(self) -> str:
        return f"{self.problem_id}_{self.name}" if self.name else self.problem_id


class _Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.headings: list[str] = []
        self.blocks: list[tuple[str, str]] = []  # (見出し, 本文)
        self._stack: list[str] = []
        self._in_title_tag = False
        self._heading_depth = 0
        self._heading_buf = ""
        self._sample_title_depth = 0
        self._sample_title_buf = ""
        self._current_title = None
        self._in_code = False
        self._code_buf = ""

    def handle_starttag(self, tag, attrs):
        classes = (dict(attrs).get("class") or "").split()
        self._stack.append(tag)
        if tag == "title":
            self._in_title_tag = True
        if tag == "h2" and "d-problem-content__problem-title" in classes:
            self._heading_depth = len(self._stack)
            self._heading_buf = ""
        if "sample-content__title" in classes:
            self._sample_title_depth = len(self._stack)
            self._sample_title_buf = ""
        if tag == "code" and self._current_title is not None and "pre" in self._stack:
            self._in_code = True
            self._code_buf = ""

    def handle_endtag(self, tag):
        depth = len(self._stack)
        if tag == "title":
            self._in_title_tag = False
        if self._heading_depth and depth == self._heading_depth:
            self.headings.append(self._heading_buf.strip())
            self._heading_depth = 0
        if self._sample_title_depth and depth == self._sample_title_depth:
            self._current_title = self._sample_title_buf.strip()
            self._sample_title_depth = 0
        if tag == "code" and self._in_code:
            self.blocks.append((self._current_title, self._code_buf))
            self._in_code = False
            self._current_title = None
        if self._stack:
            self._stack.pop()

    def handle_data(self, data):
        if self._in_title_tag:
            self.title += data
        if self._heading_depth:
            self._heading_buf += data
        if self._sample_title_depth:
            self._sample_title_buf += data
        if self._in_code:
            self._code_buf += data


_ID_NAME = re.compile(r"^\s*([A-Z]\d+)\s*[:：]\s*(.+?)\s*$")
_SAMPLE = re.compile(r"^(入力|出力)例\s*(\d+)$")


def _split_id_name(text: str) -> tuple[str, str] | None:
    m = _ID_NAME.match(text)
    return (m.group(1), m.group(2)) if m else None


def _normalize_sample(text: str) -> str:
    """末尾の空行を取り除き、最後に改行を1つだけ付ける。"""
    lines = text.replace("\r\n", "\n").split("\n")
    while lines and lines[-1].strip() == "":
        lines.pop()
    return "\n".join(lines) + "\n" if lines else ""


def _build(title_candidates: list[str], blocks: list[tuple[str | None, str]]) -> Problem:
    id_name = None
    for text in title_candidates:
        id_name = _split_id_name(text)
        if id_name:
            break
    if not id_name:
        raise ValueError("問題IDと問題名が見つかりませんでした")

    inputs: dict[int, str] = {}
    outputs: dict[int, str] = {}
    for title, body in blocks:
        m = _SAMPLE.match((title or "").strip())
        if not m:
            continue
        target = inputs if m.group(1) == "入力" else outputs
        target[int(m.group(2))] = _normalize_sample(body)

    numbers = sorted(set(inputs) | set(outputs))
    if not numbers:
        raise ValueError("入出力例が見つかりませんでした")
    samples = [(inputs.get(n, ""), outputs.get(n, "")) for n in numbers]
    return Problem(id_name[0], id_name[1], samples)


def _title_from_page_title(text: str) -> str:
    return text.split("|")[0].split("の問題")[0]


def parse_problem(html: str) -> Problem:
    """ブラウザで保存した問題ページのHTMLから読み取る。"""
    p = _Parser()
    p.feed(html)
    return _build(p.headings + [_title_from_page_title(p.title)], p.blocks)


def parse_clipboard(text: str) -> tuple[Problem, str]:
    """ブックマークレットがコピーしたJSONから読み取る。(問題, URL) を返す。"""
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError("クリップボードの内容がブックマークレットのデータではありません") from None
    if not isinstance(data, dict) or data.get("source") != "paiza-local":
        raise ValueError("クリップボードの内容がブックマークレットのデータではありません")
    title = str(data.get("title", ""))
    blocks = [(str(s.get("title", "")), str(s.get("body", ""))) for s in data.get("samples", [])]
    return _build([title, _title_from_page_title(title)], blocks), str(data.get("url", ""))
