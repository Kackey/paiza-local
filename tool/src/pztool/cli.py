from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import download, runner


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pz", description="paizaの問題をローカルで解くための非公式ツール")
    sub = parser.add_subparsers(dest="command", required=True)

    p_test = sub.add_parser("test", help="カレントディレクトリの問題をテストする")
    p_test.add_argument("--timeout", type=float, default=runner.DEFAULT_TIMEOUT, help="1ケースあたりの制限時間（秒）")

    p_dl = sub.add_parser("download", help="問題ページから入出力例を取得する")
    p_dl.add_argument("url", help="問題ページのURL")
    p_dl.add_argument("--dir", type=Path, default=Path("."), help="問題フォルダを作る場所（なければ作成）")
    p_dl.add_argument("--html", type=Path, help="取得する代わりに、保存済みのHTMLファイルから読み込む")

    args = parser.parse_args(argv)

    if args.command == "test":
        return runner.run_tests(Path.cwd(), timeout=args.timeout)
    if args.command == "download":
        base = (Path.cwd() / args.dir).resolve()
        base.mkdir(parents=True, exist_ok=True)
        return download.download(args.url, base, args.html)
    return 1


if __name__ == "__main__":
    sys.exit(main())
