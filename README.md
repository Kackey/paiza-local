# paiza-local

paizaの問題をブラウザではなくローカルのVSCodeで解くための**非公式**ツールです。
問題URLから入出力例を自動取得し、ショートカット1つでその問題のテストを実行できます（online-judge-tools 風）。

> 🚧 開発中です。

## できること

- `pz test` … 問題フォルダの `test/` にある全ケースで `main.py` を実行し、AC / WA / RE / TLE を表示（WA時は差分を表示）
- `pz download <URL>` … 問題ページから入出力例を取得して問題フォルダを作成
- VSCodeのタスクから、いま開いている問題だけをテスト

## セットアップ

必要なもの: Python 3.9 以上（`python3 --version` で確認できます）。追加のライブラリやインストールは不要です。

```sh
git clone https://github.com/Kackey/paiza-local.git
cd paiza-local
cp .env.example .env
```

VSCodeでこのフォルダを開けば、タスクから使えます。

ターミナルから `pz` コマンドとして使いたい場合は、任意で `pip install -e tool` してください（VSCodeのタスクには不要です）。

### Cookieの設定

paizaの問題ページはログインが必要なため、ブラウザのCookieを使います。

1. ブラウザでpaizaにログインし、問題ページを開く
2. 開発者ツールの「ネットワーク」タブでページを再読み込みし、最初のリクエストの「リクエストヘッダー」にある `Cookie` の値をコピーする
3. `.env` の `PAIZA_COOKIE=` の後ろに貼り付ける

`.env` はログイン情報そのものなので、他人に見せたりコミットしたりしないでください（`.gitignore` 登録済み）。

## 使い方

1. VSCodeのコマンドパレットで「タスク: タスクの実行」→「paiza: download」を選び、問題ページのURLを入力すると、`problems/` に問題フォルダができます
2. 作られた `main.py` に解答を書きます
3. `main.py` を開いた状態で「タスク: テスト タスクの実行」を選ぶと、その問題のテストが走ります。ショートカットを割り当てておくと1キーで実行できます

問題フォルダの構成（テストケースは [online-judge-tools](https://github.com/online-judge-tools/oj) と同じ形式）:

```
problems/
└── B123_xxxx/
    ├── main.py
    ├── problem.json
    └── test/
        ├── sample-1.in
        ├── sample-1.out
        └── ...
```

## Claudeとの協業について

このリポジトリは #KackeyAI の取り組みとして、Claude と協業して設計・実装しています。

- `CLAUDE.md` … Claude が作業時に最初に読む、使い方とルールのまとめ
- `docs/spec.md` / `docs/tool-spec.md` … 仕様書
- `tool/CLAUDE.md` … ツール開発時だけ読み込まれるルール

## 注意

- 本ツールは paiza 公式のものではありません。
- paiza の利用規約を確認のうえ、自己責任でご利用ください。
- `problems/` フォルダ（問題の入出力例や解答）と `.env`（認証情報）は公開しないよう `.gitignore` に登録しています。
