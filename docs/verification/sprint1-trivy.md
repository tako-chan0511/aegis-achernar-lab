# Sprint 1: TrivyによるSBOM生成と脆弱性スキャン

実施日: 2026-12-26（JST）。実行IDはUTC。対象ツール: Trivy 0.77.0、Python 3.12.3。

## 目的・仮説

目的は、追加ツールやコンテナを導入せず、依存関係のテキストからSBOMを生成し、そのSBOMを用いて脆弱性を検出できるか確かめること。

仮説:

1. 固定バージョンの`requirements.txt`をTrivyが読み取れば、対象ライブラリをインストールせずにCycloneDX JSONを生成できる。
2. 部品台帳だけのSBOMでも、別途取得した脆弱性DBで照合すれば脆弱性を検出できる。
3. 同一DBと入力を使用し、更新を抑止して再実行すれば検出結果を再現できる。

## 前提・入力

- 実機環境は[環境記録](../../results/environment.json)と[README](../../README.md)を参照。
- 開始時、追跡対象ファイルなし、main、コミットなし。既存の作業ファイルは変更していない。
- [解析専用入力](../../samples/python/requirements.txt): `requests==2.19.1`、`urllib3==1.24.1`、`Jinja2==2.10.1`。
- 意図的な旧版の記載であり、インストール・実行しない。推移的依存関係をすべて記載した実環境のロックファイルではない。
- 脆弱性DBは開始時に存在しなかった。プロジェクトの`.cache/trivy`へ取得し、Git管理から除外した。
- 追加ツール、Docker等のスコープ外製品は導入していない。システム設定変更、コミット・プッシュも実施していない。

## 再実行手順

プロジェクトルートで次を実行する。Python標準ライブラリと導入済みTrivyだけを使う。

```bash
python3 scripts/run_sprint1.py --mode online
python3 scripts/run_sprint1.py --mode offline
python3 scripts/run_sprint1.py --mode generate
python3 -m unittest discover -s tests -v
```

- `online`: SBOM生成→公式配布先からDB取得・必要なら更新→更新抑止でSBOMスキャン→構造確認・集計・ハッシュ保存。
- `offline`（省略時の既定値）: SBOM生成→既存DBでスキャン。DBがなければ失敗し、自動取得しない。
- `generate`: SBOM生成と基本構造の確認だけ。脆弱性スキャンを行わない。集計の0件は安全性の評価結果ではない。
- 各実行は新しい`results/sprint1/<実行ID>/`へ保存し、前回の成果物を上書きしない。
- Trivyのコマンドが失敗するとスクリプトも非ゼロで終了し、途中までの証跡を残す。`commands.json`の終了コードと該当ログを確認する。
- このスクリプトの成功条件はSprint 1の入力3種と脆弱性検出に合わせてある。入力を変更する場合は検査条件・テスト・手順書を同時に見直す。

実際の全コマンド・時刻・終了コードは各実行の`commands.json`を正とする。以下は手動実施する場合の同等コマンドの例（`RUN_DIR`を新しい出力先に変更する）。

```bash
RUN_DIR=results/manual-sprint1
mkdir -p "$RUN_DIR"

# 1. SBOM生成。依存関係のインストールなし、脆弱性スキャンなし。
trivy --config '' --cache-dir .cache/trivy --timeout 5m fs \
  --disable-telemetry --skip-version-check --offline-scan \
  --skip-db-update --skip-java-db-update \
  --format cyclonedx --output "$RUN_DIR/sbom.cdx.json" samples/python

# 2. JSONとして解析できることを確認（正式なSchema検証ではない）。
python3 -m json.tool "$RUN_DIR/sbom.cdx.json" > "$RUN_DIR/sbom.pretty.json"

# 3. 初回・更新時のみ。公式DB配布先への外部通信が必要。
trivy --config '' --cache-dir .cache/trivy --timeout 5m fs \
  --disable-telemetry --skip-version-check --download-db-only --no-progress

# 4. SBOMを入力に、取得済みDBで脆弱性スキャン。
trivy --config '' --cache-dir .cache/trivy --timeout 5m sbom \
  --disable-telemetry --skip-version-check --offline-scan \
  --skip-db-update --skip-java-db-update --scanners vuln \
  --ignorefile '' --exit-code 0 --format json \
  --output "$RUN_DIR/scan.json" "$RUN_DIR/sbom.cdx.json"
```

`--config ''`で暗黙の設定ファイル読込を避け、`--ignorefile ''`で意図しない除外を避ける。
Trivyの通常のCycloneDX生成では脆弱性スキャンが無効になるため、SBOM生成時は`--scanners vuln`を指定しない。
スキャンは`--scanners vuln`に限定し、secret・misconfigスキャンを行わない。
`--exit-code 0`では検出があってもコマンドは成功終了する。スクリプトはJSON内の検出を別途確認し、0件をSprint 1完了としない。
手動例は説明用であり、証跡を自動保存するには上記Pythonスクリプトを使う。

## 実行結果（実機で確認）

| 実行ID | 内容 | 結果・証跡 |
| --- | --- | --- |
| 20261226T080703.289610Z | 初回試行 | SBOM生成は成功。DB取得は終了コード1、DNSソケットが`operation not permitted`。ネットワーク制限下の失敗を[ログ](../../results/sprint1/20261226T080703.289610Z/download-db.stderr.log)へ保存。この初回のみ生成時に`--scanners license`を指定したが、最終スクリプトでは不要なため削除 |
| 20261226T080728.845966Z | 許可されたネットワーク実行でDB取得・スキャン | 全Trivyコマンドが終了コード0。[集計](../../results/sprint1/20261226T080728.845966Z/summary.json)、[SBOM](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)、[検出結果](../../results/sprint1/20261226T080728.845966Z/scan.json) |
| 20261226T080916.554433Z | DB更新を抑止して再実行 | 全Trivyコマンドが終了コード0。[集計](../../results/sprint1/20261226T080916.554433Z/summary.json) |
| 20261226T081049.248896Z | 生成のみのモード | 終了コード0。スキャン未実施。[集計](../../results/sprint1/20261226T081049.248896Z/summary.json) |

### SBOMのJSON構造

実出力で確認した内容:

| フィールド | 観察結果・意味 |
| --- | --- |
| `bomFormat` / `specVersion` | `CycloneDX` / `1.7`。公式サイトの出力例の版から推定せず実出力を確認 |
| `$schema` | `http://cyclonedx.org/schema/bom-1.7.schema.json`という宣言。正式Schema検証の実施を意味しない |
| `serialNumber` / `metadata.timestamp` | 生成ごとに変わる識別子・日時 |
| `metadata.tools.components` | 生成ツール`trivy`、`0.77.0` |
| `metadata.component` | プロジェクト`samples/python`を表すアプリケーション |
| `components` | 4項目: `requirements.txt`を表すapplication 1件、library 3件。プロジェクトのrootは別の`metadata.component` |
| `purl` | 例: `pkg:pypi/requests@2.19.1`。対象3ライブラリの識別子を確認 |
| `dependencies` | root→requirements.txt→3ライブラリの参照を確認。ライブラリ間の推移的依存辺は空 |
| `vulnerabilities` | 空配列。脆弱性が存在しないことを意味しない |

スクリプトはPythonのJSONパーサー、入力3種の名前・版・purl、`bom-ref`重複と参照先の存在を確認する。
これは基本構造・入力・参照の検査であり、CycloneDXの正式JSON Schemaに対する完全な検証ではない。
今回はライセンス情報を得られていない。インストール済み実体を持たない依存関係テキストだけから、完全な台帳が得られたとは評価しない。

### 脆弱性検出

| 対象 | 入力バージョン | HIGH | MEDIUM | 合計 |
| --- | --- | --- | --- | --- |
| Jinja2 | 2.10.1 | 0 | 5 | 5 |
| requests | 2.19.1 | 1 | 4 | 5 |
| urllib3 | 1.24.1 | 7 | 6 | 13 |
| 合計 | — | 8 | 15 | 23 |

CRITICAL、LOW、UNKNOWNは今回0件。件数は`Results[].Vulnerabilities[]`のレコード数で、一意な脆弱性IDも今回は23件だった。
依存ライブラリが実際にこのOSへ導入されていること、実行経路から悪用可能であることを示す結果ではない。

スキャンJSON内の観察例（DBから得た照合結果であり、個別のアドバイザリー本文の独立再評価は未実施）:

| ID | 対象・深刻度 | `FixedVersion`の値 | 読み取り |
| --- | --- | --- | --- |
| CVE-2018-18074 | requests / HIGH | 2.20.0 | 当該IDに対する修正版情報。requests全体の安全な推奨版という意味ではない |
| CVE-2019-11324 | urllib3 / HIGH | 1.24.2 | 同上。他のIDの対処状況も確認が必要 |
| CVE-2020-28493 | Jinja2 / MEDIUM | 2.11.3 | 同じIDでも採点元によりスコアが異なる例 |

23件すべての`SeveritySource`は`ghsa`、`DataSource`は`GitHub Security Advisory pip`だった。
例としてCVE-2020-28493にはGHSAのv3.1スコア5.3、v4.0スコア6.9、Red Hatのv3.1スコア7.5が同居している。
単一のCVSS値だけを抜き出さず、版・採点元・ベクトルを保存する必要がある。
修正版候補を実際に導入した互換性・解消確認はスコープ外。

### 再現性の確認

[比較結果](../../results/replay-comparison.json)では、オンライン取得後の実行と更新抑止での実行について以下が一致した。

- `PkgName`、`InstalledVersion`、`VulnerabilityID`、`Severity`、`FixedVersion`の23レコードをソートして比較。
- 使用DB本体のSHA-256。

SBOMのUUID・生成時刻やレポートID等は変わるため、JSON全体のバイト一致を再現条件とはしない。
[単体テスト](../../tests/test_sprint1.py)7件も成功した（[ログ](../../results/unit-tests.txt)）。検出0件、入力部品不足、無関係な版の検出、未定義参照などを成功扱いしないことを確認した。

## DB取得・更新と閉域網

実機で確認したDB:

| 項目 | 値 |
| --- | --- |
| 取得先（実ログ） | `mirror.gcr.io/aquasec/trivy-db:2` |
| DB Schema Version | 2 |
| UpdatedAt | 2026-12-26T01:21:17.553551056Z |
| DownloadedAt | 2026-12-26T08:08:10.091715294Z |
| NextUpdate | 2026-12-27T01:21:17.553550786Z |
| trivy.db SHA-256 | `2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5` |
| ローカルキャッシュ全体の容量 | 約1.9GiB（`du -sh .cache/trivy`。圧縮転送量ではない） |

DBはOCI配布だが、Trivy自身で取得でき、Dockerは使用しなかった。
`--download-db-only`で取得・更新し、`.cache/trivy/db/{trivy.db,metadata.json}`を保持する。
閉域網では互換性のあるDB一式、同じTrivyバイナリ、Python、スクリプト、入力を事前に持ち込む必要がある。

搬入手順の案（**手順案のみ。別環境への搬入・復元は未検証**）:

```bash
# 通信可能な持ち出し準備環境。DB取得後に作成。
tar -C .cache/trivy -czf .cache/trivy-db-sprint1.tar.gz db
sha256sum .cache/trivy-db-sprint1.tar.gz > .cache/trivy-db-sprint1.tar.gz.sha256

# 同じプロジェクト構成の搬入先。.cache内にアーカイブとチェックサムを配置後。
sha256sum -c .cache/trivy-db-sprint1.tar.gz.sha256
mkdir -p .cache/trivy
tar -C .cache/trivy -xzf .cache/trivy-db-sprint1.tar.gz
python3 scripts/run_sprint1.py --mode offline
```

チェックサムだけでは配布元の真正性を保証しない。搬入承認、信頼できる配布元・署名等の確認、検疫、保管・配布ルール、DB更新周期、失効・ロールバック、媒体容量を別途設計する。
TrivyとDBスキーマの互換性を確認し、他言語・misconfig等へ範囲を広げる場合は追加DBや外部リソースも洗い出す。
`--offline-scan`は依存関係の外部照会抑止であり、DB更新抑止の代替にはならない。
今回は`--skip-db-update`、`--skip-java-db-update`、`--skip-version-check`、`--disable-telemetry`も併用した。
更新を抑止すると新しい脆弱性情報は反映されない。既存DBでの再実行成功と、完全な通信遮断下の動作証明は区別する。

## 考察・残課題

**実機で確認した事実**: 3仮説はいずれも今回の入力・DBの範囲で成立した。SBOM生成のみでは脆弱性0項目だったが、そのSBOMをDBで照合すると23件を検出した。構成台帳と評価情報は別の役割を持つ。

**利点**: 脆弱な実体をインストールせずに照合できる。SBOMを保存すれば、構成情報を固定してDBごとの評価差分を追える。

**制約**: テキストにない推移的依存関係、ライセンス、実行時の動的取得、到達可能性は今回の入力からは確認できない。生成成功は完全性や安全性の保証ではない。DB・ツール更新で将来の件数は変わり得る。

**未検証**: 正式Schema検証、SPDX比較、VEX適用、AIBOM生成、別環境でのDB復元、物理的な通信遮断、負荷の詳細測定。

**提案**: Sprint 2でCycloneDX/SPDXの同一入力比較、依存辺の差分、Schema検証の方法を検討する。追加ツールが必要なら導入前に相談する。
Project AEGISでは構成台帳・スキャン・影響判断・承認記録を関連付ける方式を評価候補にする。これは今回のPoCからの提案であり公式仕様ではない。

公式資料・確認日は[基礎調査の出典一覧](../research/01-sbom-basics.md#公式資料)を参照。
