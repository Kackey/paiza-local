# ツール開発のルール

- 変更したら `python -m pytest tool/tests` を実行して通ることを確認する
- パーサの開発は fixtures のHTMLで行い、実サイトに何度もアクセスしない
- 実ページの保存HTMLは tests/fixtures/local/ に置く（gitignore済み・公開しない）
- 公開する fixtures は構造だけを再現したダミーHTMLにし、paizaの問題文や入出力例を含めない
- 外部ライブラリは必要最小限にする
