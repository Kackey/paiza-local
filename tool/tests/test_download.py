from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pztool import download, parse  # noqa: E402

FIXTURE = Path(__file__).parent / "fixtures" / "dummy_problem.html"


def test_parse_id_name_and_samples():
    p = parse.parse_problem(FIXTURE.read_text(encoding="utf-8"))
    assert p.problem_id == "Z999"
    assert p.name == "ダミー問題"
    assert p.samples == [("2\n1 2\n", "3\n"), ("2\n<A> &B\n", "OK\n")]


def test_parse_without_samples_raises():
    try:
        parse.parse_problem("<html><h2 class='d-problem-content__problem-title'>Z1:x</h2></html>")
    except ValueError:
        return
    raise AssertionError("ValueError が出るべき")


def test_safe_dir_name():
    assert download.safe_dir_name("Z1_a/b c") == "Z1_a_b_c"


def test_download_creates_and_updates(tmp_path):
    (tmp_path / "templates").mkdir()
    (tmp_path / "templates" / "main.py").write_text("# template\n", encoding="utf-8")
    problems = tmp_path / "problems"
    problems.mkdir()

    assert download.download("https://example.com/x", problems, FIXTURE) == 0
    d = problems / "Z999_ダミー問題"
    assert (d / "main.py").read_text(encoding="utf-8") == "# template\n"
    assert (d / "test" / "sample-2.in").read_text(encoding="utf-8") == "2\n<A> &B\n"
    assert json.loads((d / "problem.json").read_text(encoding="utf-8"))["id"] == "Z999"

    (d / "main.py").write_text("print(1)\n", encoding="utf-8")
    assert download.download("https://example.com/x", problems, FIXTURE) == 0
    assert (d / "main.py").read_text(encoding="utf-8") == "print(1)\n"
