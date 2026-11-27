# ツール pz 仕様

## 呼び出し方
- インストール不要。`PYTHONPATH=tool/src python3 -m pztool <コマンド>` で動く（VSCodeタスクはこの形）
- `pip install -e tool` すると `pz <コマンド>` としても使える
- 対応バージョン: Python 3.9 以上。標準ライブラリのみ使用
- paizaのサーバーには一切アクセスしない

## コマンド
| コマンド | 実行場所 | 動作 |
| --- | --- | --- |
| `pz import [--dir 出力先] [--html ファイル]` | リポジトリ直下（VSCodeタスクは `--dir problems`） | クリップボード（またはHTML）から問題フォルダを作成 |
| `pz test [--timeout 秒]` | 問題フォルダ | `test/` 内の全ケースで `main.py` を実行し、結果を表示 |
| `pz bookmarklet` | どこでも | ブックマークに登録する `javascript:` のURLを表示 |

## pz test（実装済み）
- 対象: カレントディレクトリの `test/*.in`。対応する `.out` がないケースは実行のみ行い結果を表示する
- 実行: `python main.py`（pz を動かしている Python と同じインタプリタ）に `.in` を標準入力で渡す
- 比較: 各行の末尾空白を除去し、末尾の空行を除いたうえで完全一致
- タイムアウト: 既定 2 秒（`--timeout` で変更可）
- 判定: AC / WA / RE / TLE。WA時は期待値と実際の出力の差分を表示。RE時は標準エラー出力を表示
- 終了コード: 全ケースACなら 0、それ以外は 1

## ブックマークレット（tool/bookmarklet.js）
- 開いているページの `.d-problem-content__problem-title`（なければ `<title>`）から問題名を、`.sample-content` の各ブロックから見出し（`.sample-content__title`）と本文（`pre code`）を取り出す
- `{"source": "paiza-local", "url", "title", "samples": [{"title", "body"}]}` のJSONをクリップボードにコピーする。サーバーへの送信はしない
- `pz bookmarklet` がコメントと改行を除いて `javascript:` のURLに変換する

## pz import
- 読み込み元: クリップボード（`pbpaste` → `wl-paste` → `xclip` → PowerShell の順に試す）。`--html` を付けるとブラウザで保存したHTMLから読む
- 問題IDと問題名: 「C174:文字列の比較」形式から取り出す
- フォルダ名: `<問題ID>_<問題名>`（`/ : * ? " < > |` と空白は `_` に置換）
- 入出力例: 見出しが「入力例N」「出力例N」のものを対応づける。末尾の空行を取り除き、最後に改行を1つ付ける
- 書き出し: `test/sample-N.in` / `sample-N.out`、`templates/main.py` のコピー、`problem.json`（URL・問題ID・問題名・件数・取り込み日時）
- 既存フォルダの場合: テストケースと `problem.json` だけ更新し、`main.py` は上書きしない
- クリップボードがブックマークレットのデータでなければ終了コード 1
