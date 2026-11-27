from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pztool import cli, importer, parse  # noqa: E402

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
    assert importer.safe_dir_name("Z1_a/b c") == "Z1_a_b_c"


CLIP = json.dumps({
    "source": "paiza-local",
    "url": "https://example.com/z999",
    "title": "Z999:ダミー問題",
    "samples": [
        {"title": "入力例1", "body": "2\n1 2\n"},
        {"title": "出力例1", "body": "3\n"},
        {"title": "入力例2", "body": "x\n\n\n"},
        {"title": "出力例2", "body": "OK"},
    ],
}, ensure_ascii=False)


def test_parse_clipboard():
    p, url = parse.parse_clipboard(CLIP)
    assert (p.problem_id, p.name, url) == ("Z999", "ダミー問題", "https://example.com/z999")
    assert p.samples == [("2\n1 2\n", "3\n"), ("x\n", "OK\n")]


def test_parse_clipboard_rejects_other_text():
    for text in ["hello", "{}", '{"source": "other"}']:
        try:
            parse.parse_clipboard(text)
        except ValueError:
            continue
        raise AssertionError(text)


def make_repo(tmp_path):
    (tmp_path / "templates").mkdir()
    (tmp_path / "templates" / "main.py").write_text("# template\n", encoding="utf-8")
    problems = tmp_path / "problems"
    problems.mkdir()
    return problems


def test_import_from_clipboard_text(tmp_path):
    problems = make_repo(tmp_path)
    assert importer.import_problem(problems, text=CLIP) == 0
    d = problems / "Z999_ダミー問題"
    assert json.loads((d / "problem.json").read_text(encoding="utf-8"))["url"] == "https://example.com/z999"
    assert (d / "test" / "sample-2.out").read_text(encoding="utf-8") == "OK\n"


def test_import_from_html_keeps_main_py(tmp_path):
    problems = make_repo(tmp_path)
    assert importer.import_problem(problems, FIXTURE) == 0
    d = problems / "Z999_ダミー問題"
    assert (d / "main.py").read_text(encoding="utf-8") == "# template\n"
    assert (d / "test" / "sample-2.in").read_text(encoding="utf-8") == "2\n<A> &B\n"

    (d / "main.py").write_text("print(1)\n", encoding="utf-8")
    assert importer.import_problem(problems, FIXTURE) == 0
    assert (d / "main.py").read_text(encoding="utf-8") == "print(1)\n"


def test_import_bad_clipboard_fails(tmp_path):
    assert importer.import_problem(make_repo(tmp_path), text="hello") == 1


def test_bookmarklet_url():
    url = cli.bookmarklet_url()
    assert url.startswith("javascript:")
    assert "/*" not in url and "%0A" not in url
