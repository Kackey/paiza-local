# paiza-local

[![test](https://github.com/Kackey/paiza-local/actions/workflows/test.yml/badge.svg)](https://github.com/Kackey/paiza-local/actions/workflows/test.yml)

paizaの問題をブラウザではなくローカルのVSCodeで解くための**非公式**ツールです。
ブラウザで開いた問題ページからブックマークレットで入出力例を取り込み、ショートカット1つでその問題のテストを実行できます（online-judge-tools 風）。

## できること

- `pz test` … 問題フォルダの `test/` にある全ケースで `main.py` を実行し、AC / WA / RE / TLE を表示（WA時は差分を表示）
- ブックマークレット … 開いている問題ページから入出力例をクリップボードにコピー（サーバーへの送信はしません）
- `import` … クリップボードの内容から問題フォルダ（`main.py` と `test/`）を作成。`main.py` は `templates/main.py`（初期状態は空）のコピー
- VSCodeのタスクから、いま開いている問題だけをテスト

## セットアップ

必要なもの: Python 3.9 以上（`python3 --version` で確認できます）。追加のライブラリやインストールは不要です。

```sh
git clone https://github.com/Kackey/paiza-local.git
```

VSCodeでこのフォルダを開けば、タスクから使えます。

### ブックマークレットの登録（初回のみ）

1. VSCodeのコマンドパレット（`⌘ + Shift + P`）→「Tasks: Run Task」→「paiza: bookmarklet」を実行する
2. ターミナルに表示された `javascript:` から始まる1行をコピーする
3. ブラウザでブックマークを新規作成し、名前を「paiza-local」など、URLに手順2の内容を貼り付けて保存する

## 使い方

1. ブラウザでpaizaの問題ページを開き、ブックマークの「paiza-local」をクリックする（入出力例がクリップボードにコピーされます）
2. VSCodeで「Tasks: Run Task」→「paiza: import」を実行すると、`problems/` に問題フォルダができます
3. 作られた `main.py` に解答を書きます
4. `main.py` を開いた状態で「Tasks: Run Test Task」を実行すると、その問題のテストが走ります。ショートカットを割り当てておくと1キーで実行できます（[APPENDIX](#お好みでのappendix) を参照）

問題フォルダの構成（テストケースは [online-judge-tools](https://github.com/online-judge-tools/oj) と同じ形式）:

```
problems/
└── C174_文字列の比較/
    ├── main.py
    ├── problem.json
    └── test/
        ├── sample-1.in
        ├── sample-1.out
        └── ...
```

同じ問題をもう一度取り込んだ場合、テストケースだけ更新され、`main.py` は上書きされません。

ターミナルから使いたい場合は、`pip install -e tool` すると `pz test` / `pz import` / `pz bookmarklet` コマンドとしても使えます（VSCodeのタスクには不要です）。

## お好みでのAPPENDIX

### ショートカットキーの割り当て

「paiza: import」と「Tasks: Run Test Task」にショートカットキーを割り当てておくと、取り込みもテストもキー1つで実行できます。以下は、`Shift + Cmd + I` で取り込み、`Shift + Cmd + T` でテストを実行する設定のサンプルです（Mac用）。

1. VSCodeのコマンドパレット（`⌘ + Shift + P`）で「Preferences: Open Keyboard Shortcuts (JSON)」を選び、`keybindings.json` を開く
2. 一番外側の `[ ]` の中に、次の2つを貼り付けて保存する（すでに他の設定がある場合は、前後の `}` と `{` の間に `,` を入れてください）

```json
{
  "key": "shift+cmd+i",
  "command": "workbench.action.tasks.runTask",
  "args": "paiza: import"
},
{
  "key": "shift+cmd+t",
  "command": "workbench.action.tasks.test"
}
```

ファイルが空の場合は、全体を次のようにします。

```json
[
  {
    "key": "shift+cmd+i",
    "command": "workbench.action.tasks.runTask",
    "args": "paiza: import"
  },
  {
    "key": "shift+cmd+t",
    "command": "workbench.action.tasks.test"
  }
]
```

注意:

- この設定はVSCode全体（ユーザー設定）に効きます。`Shift + Cmd + T` は本来「閉じたエディタを開き直す」のショートカットなので、こちらの割り当てが優先されて使えなくなります。気になる場合は別のキーにしてください
- 割り当てたキーが他の機能や拡張機能と重なっていないかは、コマンドパレットの「Preferences: Open Keyboard Shortcuts」でキーを入力して確認できます
- 「Tasks: Run Test Task」は、`main.py` を開いた状態で実行してください（開いているファイルのフォルダの問題がテストされます）

### 解答コードをGitHubで管理する

`problems/`（問題と解答）は公開しないよう `.gitignore` に登録しているため、このリポジトリのままでは解答をコミットできません。解答もGitHubで管理したい場合は、このリポジトリをコピーした**privateリポジトリ**を作り、このリポジトリを `upstream` として登録する方法がおすすめです。ツールの更新は `upstream` から取り込めます。

GitHubの「Fork」は、publicリポジトリから作るとFork先もpublicになるため、この用途には使えません。

#### 準備（初回のみ）

1. GitHubで空のprivateリポジトリを作る（例: `paiza-practice`。README・.gitignore・ライセンスは追加しない）
2. このリポジトリを別名でクローンし、接続先を付け替える

   ```sh
   git clone https://github.com/Kackey/paiza-local.git paiza-practice
   cd paiza-practice
   git remote rename origin upstream
   git remote set-url --push upstream no_push
   git remote add origin git@github.com:<あなたのユーザー名>/paiza-practice.git
   ```

   `git remote set-url --push upstream no_push` は、解答を誤ってこのpublicリポジトリへpushしないための設定です（`upstream` からの取り込みには影響しません）。

3. `.gitignore` から `problems/` の行を削除する
4. `CLAUDE.md` の「公開・コミットのルール」を、privateリポジトリ用に書き換える（例: 「problems/ は解答の記録としてコミットする」）。書き換えないと、Claude が `problems/` をコミットしないように振る舞います
5. コミットして `git push -u origin main`

#### ツールの更新を取り込む

```sh
git pull upstream main
git push origin main
```

SourceTreeの場合は、「プル」で「プルするリモートリポジトリ」を `upstream` にして取り込み、「プッシュ」で `origin` に送ります。

ツールの改善はこのリポジトリ側で行い、privateリポジトリでは `problems/` だけを触るようにすると、取り込み時の衝突（コンフリクト）がほぼ起きません。手順3・4で書き換えた `.gitignore` と `CLAUDE.md` が衝突した場合は、privateリポジトリ用の内容を残してください。

## Claudeとの協業について

このリポジトリは #KackeyAI の取り組みとして、Claude と協業して設計・実装しています。

- `CLAUDE.md` … Claude が作業時に最初に読む、使い方とルールのまとめ
- `docs/spec.md` / `docs/tool-spec.md` … 仕様書
- `tool/CLAUDE.md` … ツール開発時だけ読み込まれるルール

## 注意

- 本ツールは paiza 公式のものではありません。
- paiza の利用規約を確認のうえ、自己責任でご利用ください。
- 本ツールはpaizaのサーバーに自動でアクセスしません。入出力例は、自分でブラウザに開いたページから取り込みます。
- `problems/` フォルダ（問題の入出力例や解答）は公開しないよう `.gitignore` に登録しています。解答を管理したい場合は [解答コードをGitHubで管理する](#解答コードをgithubで管理する) を参照してください。

## ライセンス

[MIT License](LICENSE)
