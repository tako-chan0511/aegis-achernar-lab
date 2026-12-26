# 検証証跡

環境は`environment.json`、単体テストは`unit-tests.txt`、検出内容の再実行比較は`replay-comparison.json`を参照する。
ファイル全一覧は`file-inventory.txt`、検証チェック結果は`quality-checks.txt`に保存する。

| 実行 | 用途 |
| --- | --- |
| `sprint1/20261226T080703.289610Z/` | 初回ネットワーク制限での失敗。生成SBOMとDB取得失敗のログを保持 |
| `sprint1/20261226T080728.845966Z/` | 公式DB取得と脆弱性検出の成功 |
| `sprint1/20261226T080916.554433Z/` | 取得済みDBを更新せずに再実行した成功 |
| `sprint1/20261226T081049.248896Z/` | SBOM生成だけのモードの成功 |

成功した実行では以下を記録する（生成のみモードにはスキャンとDB情報なし）。

- `RESULT.md`: 自動集計の入口。手動の考察は`docs/verification/`。
- `commands.json`: 実行コマンド・作業ディレクトリ・開始時刻・終了コード。
- `requirements.input.txt`: 入力のスナップショット。
- `sbom.cdx.json`: CycloneDX SBOM。
- `scan.json`: TrivyのSBOM脆弱性スキャン結果。
- `summary.json`: 部品・件数・ツール・DB本体のSHA-256等。
- `db-metadata.json`: 使用DBのメタデータ。
- `*.stdout.log`、`*.stderr.log`: 各処理の標準出力・標準エラー。
- `sha256sums.txt`: 同じ実行ディレクトリ内のファイルのチェックサム（自身を除く）。

チェックサム確認例:

```bash
cd results/sprint1/20261226T080728.845966Z
sha256sum -c sha256sums.txt
```

失敗した実行には完了済みの要約を作らない。`commands.json`とログから失敗箇所を確認する。
DB本体（`.cache/trivy`）は大きいためGit管理しない。完全な固定DBでの再現にはDB本体の別途保管・搬入が必要。
生のJSONにはTrivyがDBから収集した公開アドバイザリー情報が含まれる。独立した影響評価済みの記録とは区別する。
