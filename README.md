# paiza-local

paizaの問題をブラウザではなくローカルのVSCodeで解くための**非公式**ツールです。
問題URLから入出力例を自動取得し、ショートカット1つでその問題のテストを実行できます（online-judge-tools 風）。

> 🚧 開発中です。現在は `pz test`（テスト実行）のみ動作します。`pz download`（入出力例の自動取得）は実装中です。

## できること

- `pz test` … 問題フォルダの `test/` にある全ケースで `main.py` を実行し、AC / WA / RE / TLE を表示（WA時は差分を表示）
- `pz download <URL>` … 問題ページから入出力例を取得して問題フォルダを作成（実装中）
- VSCodeのタスクから、いま開いている問題だけをテスト

## セットアップ

```sh
git clone https://github.com/Kackey/paiza-local.git
cd paiza-local
python3 -m venv .venv
source .venv/bin/activate
pip install -e tool
cp .env.example .env
```

VSCodeでこのフォルダを開き、Pythonインタプリタに `.venv` を選んでください。

## 使い方

問題フォルダの構成（[online-judge-tools](https://github.com/online-judge-tools/oj) と同じ形式）:

```
problems/
└── B123_xxxx/
    ├── main.py
    └── test/
        ├── sample-1.in
        ├── sample-1.out
        └── ...
```

`main.py` を開いた状態で、コマンドパレットから「タスク: テスト タスクの実行」を選ぶと、その問題のテストが走ります。
ショートカットを割り当てておくと1キーで実行できます。

## Claudeとの協業について

このリポジトリは #KackeyAI の取り組みとして、Claude と協業して設計・実装しています。

- `CLAUDE.md` … Claude が作業時に最初に読む、使い方とルールのまとめ
- `docs/spec.md` / `docs/tool-spec.md` … 仕様書
- `tool/CLAUDE.md` … ツール開発時だけ読み込まれるルール

## 注意

- 本ツールは paiza 公式のものではありません。
- paiza の利用規約を確認のうえ、自己責任でご利用ください。
- `problems/` フォルダ（問題の入出力例や解答）と `.env`（認証情報）は公開しないよう `.gitignore` に登録しています。
