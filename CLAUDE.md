# paiza-local

paizaの問題をローカルのVSCodeで解くための非公式ツール。
仕様の詳細は @docs/spec.md と @docs/tool-spec.md を参照。

## 基本ルール
- 問題は problems/<問題ID>_<名前>/ に作る
- 解答は main.py、テストケースは test/sample-N.in と test/sample-N.out（oj互換）
- テスト実行: VSCodeタスク「paiza: test」（中身は python3 -m pztool test、PYTHONPATH=tool/src）
- ツールは標準ライブラリのみ・Python 3.9 以上で動くこと（インストール不要を維持する）
- 出力比較は各行の末尾空白と末尾の空行を無視する

## 公開・コミットのルール
- このリポジトリは公開リポジトリ
- problems/、tool/tests/fixtures/local/ は公開しない（gitignore済み）。コミットに含めない
- ツールからpaizaのサーバーへ自動アクセスしない（問題の取り込みはブラウザのブックマークレット経由）
- README・ドキュメントは日本語で書く（英語版は作らない）
- コミットメッセージは日本語で書く
- 意味のある単位でコミットする
