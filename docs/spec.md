# paiza-local 全体仕様

## 目的
- paizaの競プロ系問題を、ブラウザの入力フィールドではなくローカルのVSCodeで解く
- online-judge-tools（oj）のように「テストケースの自動取得」と「テスト実行」を行うツール `pz` を用意する
- テスト実行はVSCodeから行い、問題単位でのみ実行する（全問題の一括テストはしない）

## スコープ
対象:
- 問題ページURLからの入出力例の取得とテストケースファイル化
- 問題フォルダの雛形生成
- 1問題分のテスト実行と結果表示
- VSCodeタスクからの実行（インストール不要、`PYTHONPATH` でツールを読み込む）

対象外:
- 全問題の一括テスト
- paizaへの自動提出
- 追加テストケースの自動生成

## ディレクトリ構成
```
paiza-local/
├── CLAUDE.md            Claudeへの入口
├── README.md            公開用の説明（日本語）
├── .env.example         必要な環境変数のキー名
├── docs/                仕様書・READMEの画像
├── tool/                ツール pz（Pythonパッケージ）
│   ├── CLAUDE.md        ツール開発専用ルール
│   ├── src/pztool/      cli / fetch / parse / runner
│   └── tests/           ツール自体のテスト（fixtures はダミーHTML）
├── problems/            問題ごとの作業フォルダ（gitignore・非公開）
│   └── <問題ID>_<名前>/
│       ├── main.py
│       ├── problem.json
│       └── test/sample-N.in, sample-N.out
├── templates/main.py    解答の雛形
└── .vscode/tasks.json   VSCodeタスク
```

## VSCode連携
- `paiza: test` … いま開いているファイルのフォルダ（`${fileDirname}`）で `python3 -m pztool test` を実行する。既定のテストタスク
- `paiza: download` … 入力ボックスでURLを受け取り、リポジトリ直下で `python3 -m pztool download --dir problems <URL>` を実行する

## 公開方針
- 公開するのはツール、テンプレート、ドキュメント、VSCode設定のみ
- `problems/`（問題の入出力例・解答）は公開しない
- 実ページの保存HTMLは `tool/tests/fixtures/local/` に置き公開しない。公開用のテストには構造だけを再現したダミーHTMLを使う
- `.env`（認証情報）は公開しない
- READMEに「非公式ツールであること」「利用規約を確認のうえ自己責任で使うこと」を明記する
