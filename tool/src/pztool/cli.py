import argparse
import sys
from pathlib import Path

from . import runner


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pz", description="paizaの問題をローカルで解くための非公式ツール")
    sub = parser.add_subparsers(dest="command", required=True)

    p_test = sub.add_parser("test", help="カレントディレクトリの問題をテストする")
    p_test.add_argument("--timeout", type=float, default=runner.DEFAULT_TIMEOUT, help="1ケースあたりの制限時間（秒）")

    p_dl = sub.add_parser("download", help="問題ページから入出力例を取得する")
    p_dl.add_argument("url", help="問題ページのURL")

    args = parser.parse_args(argv)

    if args.command == "test":
        return runner.run_tests(Path.cwd(), timeout=args.timeout)
    if args.command == "download":
        print("pz download はまだ実装されていません。", file=sys.stderr)
        return 2
    return 1


if __name__ == "__main__":
    sys.exit(main())
