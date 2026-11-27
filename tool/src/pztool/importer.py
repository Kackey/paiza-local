"""pz import: 問題フォルダを作り、入出力例とテンプレートを書き出す。"""

from __future__ import annotations

import json
import re
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from .parse import Problem, parse_clipboard, parse_problem

_UNSAFE = re.compile(r'[\\/:*?"<>|\s]+')


def safe_dir_name(name: str) -> str:
    return _UNSAFE.sub("_", name).strip("_")


def find_template(start: Path) -> Path | None:
    for d in [start, *start.parents]:
        t = d / "templates" / "main.py"
        if t.is_file():
            return t
    return None


def write_problem(problem: Problem, base: Path, url: str) -> Path:
    problem_dir = base / safe_dir_name(problem.dir_name)
    existed = problem_dir.exists()
    test_dir = problem_dir / "test"
    test_dir.mkdir(parents=True, exist_ok=True)

    for old in list(test_dir.glob("sample-*.in")) + list(test_dir.glob("sample-*.out")):
        old.unlink()
    for i, (inp, out) in enumerate(problem.samples, start=1):
        (test_dir / f"sample-{i}.in").write_text(inp, encoding="utf-8")
        (test_dir / f"sample-{i}.out").write_text(out, encoding="utf-8")

    main_py = problem_dir / "main.py"
    if not main_py.exists():
        template = find_template(base)
        if template:
            shutil.copyfile(template, main_py)
        else:
            main_py.write_text("", encoding="utf-8")

    meta = {
        "url": url,
        "id": problem.problem_id,
        "name": problem.name,
        "samples": len(problem.samples),
        "imported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    (problem_dir / "problem.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    action = "テストケースを更新しました（main.py はそのまま）" if existed else "作成しました"
    print(f"{problem_dir.name}: 入出力例 {len(problem.samples)} 件、{action}")
    return problem_dir


def read_clipboard() -> str:
    env = {**os.environ, "LANG": "en_US.UTF-8"}
    commands = [["pbpaste"], ["wl-paste", "--no-newline"], ["xclip", "-selection", "clipboard", "-o"],
                ["powershell.exe", "-NoProfile", "-Command", "Get-Clipboard -Raw"]]
    for cmd in commands:
        try:
            out = subprocess.run(cmd, capture_output=True, env=env, check=True)
        except (OSError, subprocess.CalledProcessError):
            continue
        return out.stdout.decode("utf-8", errors="replace")
    raise OSError("クリップボードを読み取れませんでした")


def import_problem(base: Path, html_file: Path | None = None, text: str | None = None) -> int:
    try:
        if html_file:
            problem = parse_problem(html_file.read_text(encoding="utf-8", errors="replace"))
            url = ""
        else:
            problem, url = parse_clipboard(text if text is not None else read_clipboard())
    except (ValueError, OSError) as e:
        print(f"取り込みに失敗しました: {e}", file=sys.stderr)
        if not html_file:
            print("ブラウザで問題ページを開き、ブックマークレットを実行してから、もう一度試してください。", file=sys.stderr)
        return 1
    write_problem(problem, base, url)
    return 0
