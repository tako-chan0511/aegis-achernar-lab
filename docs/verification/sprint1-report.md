# Sprint 1 完了報告

実施日: 2026-12-26。目的と実行方法は[README](../../README.md)、詳細な証拠・考察は[検証記録](sprint1-trivy.md)を参照。

## 1. 実施した作業

既存ファイルと環境を確認し、プロジェクトの基本構成、共同作業ルール、ロードマップを作成した。
公式資料で8用語を調査し、解析専用のPython依存関係からCycloneDXを生成、公式DBを用いたSBOMスキャン、更新抑止での再実行を実施した。
再実行スクリプトと検査用の単体テストを作成し、ログ・入力・結果・DBメタデータ・チェックサムを保存した。
追加ツール導入、システム設定変更、脆弱な依存関係のインストール・実行、コミット・プッシュは行っていない。

## 2. 作成・変更したファイル一覧

開始時は作業ファイルがなかったため、すべて新規作成。完全なパス一覧は[ファイル一覧](../../results/file-inventory.txt)を参照。

| 分類 | ファイル・内容 |
| --- | --- |
| 基本構成 | `README.md`、`AGENTS.md`、`.gitignore` |
| 計画 | `docs/architecture/research-roadmap.md` |
| 技術調査 | `docs/research/01-sbom-basics.md` |
| 検証 | `docs/verification/sprint1-trivy.md`、本報告 |
| ダミー入力 | `samples/python/requirements.txt` |
| 再実行・テスト | `scripts/run_sprint1.py`、`tests/test_sprint1.py` |
| 将来の配置先説明 | `samples/typescript/README.md`、`samples/container/README.md`、`sbom/README.md`、`aibom/README.md`、`policies/README.md`、`src/README.md` |
| 実機証跡 | `results/README.md`、環境JSON、CLIヘルプ、単体テストログ、再実行比較、品質確認記録、ファイル一覧、`results/sprint1/<実行ID>/`のJSON・Markdown・ログ・チェックサム |
| ローカルキャッシュ | `.cache/trivy/db/`内のDBとメタデータ等（Git対象外、約1.9GiB） |

## 3. 参照した公式文書

確認日はいずれも2026-12-26。リンクと確認範囲は[公式資料一覧](../research/01-sbom-basics.md#公式資料)に集約した。

- CycloneDX: SBOM、VEX、AI/ML-BOM。
- SPDX: Specifications、3.0.1 AI Profile。
- Aqua Security Trivy: SBOM、Python、Connectivity and Network considerations。
- CVEProject: CVE JSON Schema公式リポジトリとスキーマ本文。
- FIRST: CVSS v4.0 Specification。

TrivyのWeb資料は`latest`であり、導入版0.77.0の固定資料を確認できたとは扱わない。使用オプションは[CLIヘルプ](../../results/trivy-fs-help.txt)、[SBOM CLIヘルプ](../../results/trivy-sbom-help.txt)と実出力で確認した。

## 4. 実行したコマンド

主な環境確認: `uname -a`、`cat /etc/os-release`、`python3 --version`、`git --version`、`trivy --version`、`free -h`、`df -h .`、`command -v docker`、`command -v ollama`、`git status --short --branch`、`trivy fs --help`、`trivy sbom --help`。
初期ファイルは`pwd`、`rg --files --hidden`、`ls -la`等で確認した。

検証の入口:

```bash
python3 scripts/run_sprint1.py --mode online
python3 scripts/run_sprint1.py --mode offline
python3 scripts/run_sprint1.py --mode generate
python3 -m unittest discover -s tests -v
du -sh .cache/trivy results
git diff --check
```

初回`online`はネットワーク制限で失敗し、許可されたネットワーク実行で再試行して成功した。
実際に展開されたTrivyのコマンド・終了コードは各実行の`commands.json`に保存した。[成功した実行のコマンド](../../results/sprint1/20261226T080728.845966Z/commands.json)。
JSON・依存参照・比較・チェックサム・ローカル参照リンクはPython標準ライブラリでも確認した。

## 5. 実機検証結果

| 項目 | 結果 |
| --- | --- |
| SBOM生成 | 成功、CycloneDX JSON 1.7 |
| コンポーネント | `components`に4件（依存ファイル1＋ライブラリ3）、別途root component |
| SBOM内の脆弱性項目 | 空配列（脆弱性スキャンを有効化せず生成） |
| SBOMからの脆弱性検出 | 23件、HIGH 8、MEDIUM 15。一意な脆弱性IDも23件 |
| 内訳 | Jinja2 5件、requests 5件、urllib3 13件 |
| 再実行 | 同じDBハッシュ、23件のID・対象・版・深刻度・修正版情報が一致 |
| 生成のみのモード | 成功。スキャンは未実施 |
| 単体テスト | 7件成功 |
| 品質確認 | [チェック結果](../../results/quality-checks.txt)を参照 |

### 完了条件との対応

| 完了条件 | 判定・根拠 |
| --- | --- |
| 基本構成 | 完了。READMEと全指定ディレクトリを作成 |
| 共通ルール | 完了。AGENTS.mdに方針・役割・品質・セキュリティを記載 |
| 技術調査資料 | 完了。8用語の目的・役割・関係・提案・出典を整理 |
| SBOM生成の実機成功 | 完了。生成JSONと終了コードを保存 |
| SBOMによる脆弱性検出 | 完了。scan.jsonで23件確認 |
| 再実行可能な手順 | 完了。スクリプトを用いて再実行し結果の一致を確認 |
| 実機結果・考察のMarkdown管理 | 完了。検証記録・完了報告・自動要約を作成 |

## 6. 技術的に判明した事実

**実機で確認**: テキストの固定依存関係だけで、脆弱な実体を導入せずSBOM生成と照合が可能だった。OCIからのDB取得にもDockerは不要だった。
SBOMに脆弱性が記載されていなくても、DBと照合すると検出できた。採点元・CVSS版によってスコアが異なるレコードも確認した。
部品台帳の生成、脆弱性の照合、製品への影響判断は区別して管理する必要がある。

**公式資料で確認**: CycloneDXは脆弱性情報も格納できる。requirements.txtに未記載の推移的依存関係は、今回の方法で完全に補完されるわけではない。

## 7. 問題点・制約事項・残課題

初回のDB取得には外部通信が必要で、今回もサンドボックスのDNS通信制限で失敗した。通信が許可された環境での再試行により解消した。
DBキャッシュは約1.9GiBであり、搬入容量と更新経路の設計が必要。DB本体はGit管理していないため、Gitの複製だけでは同一DBの再現はできない。
旧版の依存関係テキストは完全な実行環境やライセンスの台帳ではない。検出件数はDBの日時とツールに依存する。
JSONの基本構造確認は行ったが正式Schema検証は未実施。実際の悪用可能性、到達可能性、VEX、AIBOM、SPDX比較、別環境搬入、物理的な通信遮断は未検証。
Web調査で取得できなかった版固定資料の保管も課題として残す。

## 8. Sprint 2への提案

1. 同じダミー入力をCycloneDX/SPDXで出力し、部品・ライセンス・依存辺・ツール固有情報の保持を比較する。
2. 推移的依存関係を含む自作ロックデータと比較し、入力の不足が検出に与える影響を確認する。脆弱な実体は導入しない。
3. 正式Schema検証の方法を検討し、追加ツールが必要なら事前に相談する。
4. 今回のDBを別の作業用キャッシュに復元し、同一検出の再現を確認する。完全遮断試験と更新・搬入ポリシーは段階的に設計する。

方式比較に向けて、Project AEGISでは「構成台帳、脆弱性評価、影響判断、実行・承認の証跡」を関連付ける案を継続評価する。これは提案であり、公式仕様や実装済み機能ではない。
