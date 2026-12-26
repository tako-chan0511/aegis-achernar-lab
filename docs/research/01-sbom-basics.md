# SBOM関連技術の基礎調査

確認日: 2026-12-26（JST）。対象: Sprint 1。以下の「公式資料で確認」は末尾の出典に基づく。
実機結果は[検証記録](../verification/sprint1-trivy.md)に分ける。Project AEGISへの関連はすべて提案であり、公式仕様ではない。

## 用語・目的・役割

| 技術 | 公式資料で確認した目的・役割 | Project AEGISへの関連（提案） |
| --- | --- | --- |
| SBOM（Software Bill of Materials） | ソフトウェアの構成部品、バージョン、依存関係を機械可読に記録する台帳。脆弱性管理やライセンス確認の入力となる [R1] | エージェント本体、Pythonライブラリ、外部ツールの構成を把握する基盤 |
| CycloneDX | OWASPのBOM標準。ソフトウェア、依存関係、脆弱性、VEX、AI/MLなどを表現する [R1, R6, R7] | 最初のBOM交換形式の候補。生成ツールが扱える版と消費側が扱える版をそろえる |
| SPDX（Software Package Data Exchange） | ソフトウェア情報を交換するオープン標準。ライセンス、ソフトウェア、セキュリティなどの領域を扱う。3系にはAIプロファイルがある [R2, R8] | 顧客・外部製品との交換形式候補。CycloneDXとの変換では情報の欠落を評価する |
| Trivy | Aqua Securityのスキャナー。ファイルシステム等からCycloneDX/SPDXを生成し、SBOMを入力に脆弱性スキャンできる [R3] | 台帳生成と脆弱性照合の実行ツール候補。判断主体やAIガバナンス全体を代替するものではない |
| CVE（Common Vulnerabilities and Exposures） | 公開脆弱性を識別するIDとレコード。CVEのJSON形式は対象製品・影響バージョン・参照情報などを表現する [R4] | 検出結果と対処記録を共通IDで結び付ける。識別子だけで自環境への影響は確定しない |
| CVSS（Common Vulnerability Scoring System） | 脆弱性の深刻度を評価する枠組み。v4.0はBase、Threat、Environmental、Supplementalの指標群を定義する。Supplementalはスコアに影響しない [R5] | 優先度判断の材料。版、ベクトル、採点元を保存し、公開範囲や利用方法も評価する |
| VEX（Vulnerability Exploitability eXchange） | 特定製品の利用状況における脆弱性の影響・悪用可能性を伝える機械可読情報。CycloneDXが表現を支援する [R6] | 影響あり／なし等の判断に根拠、判断者、対象版、期限を付けて管理する |
| AIBOM（AI Bill of Materials） | 本プロジェクトではAI構成情報の総称として扱う。公式資料にある具体例はCycloneDX AI/ML-BOMとSPDX 3.0.1 AIプロファイル [R7, R8] | モデル、データセット、由来、利用条件、AIフレームワークの管理をSBOMと関連付ける |

## 相互関係

```text
入力（依存関係ファイル等）
  → Trivy等の生成ツール
  → SBOM（CycloneDX / SPDX）
  → 脆弱性DBとの照合 → 検出結果（CVE等、深刻度・CVSS等）
  → 製品の利用条件を調査 → VEXによる影響判断 → 人間による対応判断

AIモデル・データセット情報 → AI/ML-BOM等 → SBOMと関連付け（将来検証）
```

**公式資料で確認**: CycloneDXではBOMと脆弱性情報を同じ文書に格納することもできる。Trivyは通常のCycloneDX出力に脆弱性を含めず、`--scanners vuln`を明示すれば含められる [R3]。したがって「SBOM形式には脆弱性を格納できない」という理解は誤り。

**整理**: 構成情報と脆弱性情報は役割・更新時点が異なる。同じ構成でも、DB更新や影響判断の変化により評価結果は変わる。今回のPoCではSBOMとスキャン結果を別JSONに保存し、この違いを観察する。

**公式資料で確認**: TrivyのPython対応では、`requirements.txt`の固定バージョンを解析できる。未記載の推移的依存関係を完全に復元する入力ではない [R9]。

**推測**: エージェントのツール実行履歴と部品の識別子を結び付ければ、調査対象を絞る助けになり得る。ただし今回の実験で有効性を確認したわけではない。

## 適用上の限界と今後の評価

- SBOMの網羅性は入力・生成方法に依存する。ライセンスや依存辺が不足していても、JSON生成が成功する場合がある。
- CVE件数やCVSSだけでリリース可否を自動決定しない。今回の静的照合では到達可能性や実際の悪用可能性を検証しない。
- VEXを使う場合は発行元と適用対象、根拠、更新状況を検証する。単に件数を減らすための除外に使わない（提案）。
- AIBOMの作成だけでモデルの安全性、公平性、学習データの正当性が保証されるとは扱わない。情報の入手可能性も将来の検証対象。
- 今回はSPDX出力、形式相互変換、VEX適用、AIBOM生成を実機検証していない。

## 公式資料

全資料の確認日: **2026-12-26**。要約であり仕様本文の転載ではない。

| ID | 公式資料・URL | 確認した範囲 |
| --- | --- | --- |
| R1 | [CycloneDX: SBOM](https://cyclonedx.org/capabilities/sbom/) | 構成部品・依存関係の管理目的 |
| R2 | [SPDX: Specifications](https://spdx.dev/use/specifications/) | 標準と仕様一覧。ISO/IEC 5962:2021の記載を3系全体の認証と読み替えない |
| R3 | [Trivy: SBOM](https://trivy.dev/docs/latest/supply-chain/sbom/) | 生成・スキャン、CycloneDXの脆弱性情報 |
| R4 | [CVEProject: CVE JSON Schema](https://github.com/CVEProject/cve-schema)、[スキーマ本文](https://raw.githubusercontent.com/CVEProject/cve-schema/main/schema/CVE_Record_Format.json) | CVE IDとレコードの項目。cve.orgは閲覧ツールでJS必須の表示となり本文確認できず、公式リポジトリを使用 |
| R5 | [FIRST: CVSS v4.0 Specification](https://www.first.org/cvss/v4.0/specification-document) | 指標群・スコアの意味。今回の検出結果がv4.0で採点されていることを意味しない |
| R6 | [CycloneDX: VEX](https://cyclonedx.org/capabilities/vex/) | 製品の文脈における影響評価 |
| R7 | [CycloneDX: AI/ML-BOM](https://cyclonedx.org/capabilities/mlbom/) | モデル・データセットの透明性と由来 |
| R8 | [SPDX 3.0.1: AI Profile](https://spdx.github.io/spdx-spec/v3.0.1/model/AI/AI/) | AIシステム・モデルの情報表現 |
| R9 | [Trivy: Python](https://trivy.dev/docs/latest/coverage/language/python/) | 固定バージョンと推移的依存関係の制約 |
| R10 | [Trivy: Connectivity and Network considerations](https://trivy.dev/docs/latest/advanced/air-gap/) | DB・外部リソースと通信要件 |

Trivyの資料は可変の`latest`を参照した。`v0.77`の文書と`v0.77.0`のGitHubページは閲覧ツールでは取得できなかったため、該当版の本文確認済みとはしない。導入済み0.77.0のオプションと動作はCLIヘルプ・実機証跡で確認する。将来の再調査ではリリースタグまたはコミット固定の資料も確保する。
