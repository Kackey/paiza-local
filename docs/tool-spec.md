# ツール pz 仕様

## 呼び出し方
- インストール不要。`PYTHONPATH=tool/src python3 -m pztool <コマンド>` で動く（VSCodeタスクはこの形）
- `pip install -e tool` すると `pz <コマンド>` としても使える
- 対応バージョン: Python 3.9 以上。標準ライブラリのみ使用

## コマンド
| コマンド | 実行場所 | 動作 |
| --- | --- | --- |
| `pz download [--dir 出力先] <URL>` | リポジトリ直下（VSCodeタスクは `--dir problems`） | 問題フォルダを作成し、入出力例を `test/` に書き出し、`templates/main.py` をコピー、`problem.json` を保存 |
| `pz test` | 問題フォルダ | `test/` 内の全ケースで `main.py` を実行し、結果を表示 |

## pz test（実装済み）
- 対象: カレントディレクトリの `test/*.in`。対応する `.out` がないケースは実行のみ行い結果を表示する
- 実行: `python main.py`（pz を動かしている Python と同じインタプリタ）に `.in` を標準入力で渡す
- 比較: 各行の末尾空白を除去し、末尾の空行を除いたうえで完全一致
- タイムアウト: 既定 2 秒（`--timeout` で変更可）
- 判定: AC / WA / RE / TLE。WA時は期待値と実際の出力の差分を表示。RE時は標準エラー出力を表示
- 終了コード: 全ケースACなら 0、それ以外は 1

## pz download（実装済み）
- 取得: `.env`（カレントディレクトリから親へ遡って最初に見つかったもの）または環境変数の `PAIZA_COOKIE` を Cookie ヘッダに付けて、ページを1回だけ取得する。リトライはしない
- `--dir` で問題フォルダを作る場所を指定する（既定はカレントディレクトリ。なければ作成）
- `--html <ファイル>` を付けると、取得せずに保存済みのHTMLから読み込む
- 問題IDと問題名: 見出し `h2.d-problem-content__problem-title` の「C174:文字列の比較」形式から取り出す（見つからなければ `<title>` から）
- フォルダ名: `<問題ID>_<問題名>`（`/ : * ? " < > |` と空白は `_` に置換）
- 入出力例: `div.sample-content__title` が「入力例N」「出力例N」のブロックの `pre > code` の中身。末尾の空行を取り除き、最後に改行を1つ付ける
- 書き出し: `test/sample-N.in` / `sample-N.out`、`templates/main.py` のコピー、`problem.json`（URL・問題ID・問題名・件数・取得日時）
- 既存フォルダの場合: テストケースと `problem.json` だけ更新し、`main.py` は上書きしない
- 抽出に失敗したら終了コード 1。ログインが必要なページの可能性を表示する
