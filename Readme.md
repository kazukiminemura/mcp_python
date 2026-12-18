# PC Monitor

MCP Inspector から手元の PC のメモリ使用量と CPU 使用率を確認できる
Python 製の MCP サーバーです。接続テスト用に足し算もできます。

## 初回セットアップ

Windows の PowerShell で、`server.py` があるフォルダーを開きます。
動作確認には Python 3.12.10 と Node.js 22.21.0（npx 同梱）を使いました。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install mcp==2.3.0 psutil==7.2.2
```

## 起動と動作確認

1. PowerShell で次のコマンドを実行します。

   ```powershell
   npx -y @modelcontextprotocol/inspector@2.13.0 .\.venv\Scripts\python.exe .\server.py
   ```

   Inspector が標準入出力（STDIO）でサーバーを起動します。
   `server.py` を別のターミナルで起動する必要はありません。

2. ブラウザーで Inspector を開きます。自動で開かない場合は、
   ターミナルに表示されたトークン付き URL を使います。URL は共有しないでください。
3. Servers で接続状態を確認し、Tools から `add` を選びます。
4. `a` に `2`、`b` に `3` を入力して実行し、結果が `5` になることを確認します。
5. 終了するときは PowerShell で `Ctrl+C` を押します。

## 使えるツール

| ツール | 入力 | 結果 |
| --- | --- | --- |
| `get_memory` | なし | 総容量 `total_gb` と使用量 `used_gb`（GiB）、使用率 `percent`（%） |
| `get_cpu` | なし | 1 秒間に測定した CPU 使用率（%） |
| `add` | 整数 `a` と `b` | 2 つの整数の合計 |

## 接続できないとき

### `Failed to start transport: spawn . ENOENT`

`inspector . python .\server.py` のように単独の `.` を入れると、
Inspector は `.` を実行ファイル名として扱い、Python を起動できません。
`.\server.py` の先頭の `.\` は現在のフォルダーを表すので残します。

`Read-only session` と表示されている場合、画面上では起動コマンドを編集できません。
PowerShell で `Ctrl+C` を押し、「起動と動作確認」のコマンドで起動し直してください。

### ブラウザーを使わずに接続を確認する

次のコマンドで 3 つのツールが表示されれば、Inspector からサーバーに接続できています。

```powershell
npx -y @modelcontextprotocol/inspector@2.13.0 --cli `
  .\.venv\Scripts\python.exe .\server.py --method tools/list
```
