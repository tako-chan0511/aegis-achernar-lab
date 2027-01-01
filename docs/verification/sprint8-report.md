# Sprint 8：脆弱性対応判断の総合評価

## 1. 研究目的・Product Goal

CVE・CVSS・EPSS・KEV・VEXを活用した脆弱性対応判断の業務適用可能性と利用条件を、実機検証および保存証跡に基づいて明確にする。

本研究は2026年12月31日に正式完了した計画Aの追加研究として実施した。

## 2. Sprint Goal・総合評価

CVE・CVSS・EPSS・KEV・VEXの実データを活用し、脆弱性の検出から対応判断までの一連の業務適用可能性を評価する。

| 評価項目 | 結果 |
| --- | --- |
| Product Goal | 限定達成 |
| Sprint Goal | 限定達成 |
| 検証結果 | 全8項目限定合格 |
| 業務適用可能性 | 条件付き利用可 |
| 計画A | 43/44件合格 |
| 不合格 | 0件 |
| 未検証 | 1件（AIBOM） |
| 公開状態 | 成果物更新中 |

合格割合は検証項目数に基づくものであり、製品品質や検出精度を表すものではない。

## 3. 検証環境・固定条件

Trivy 0.77.0・固定入力・保存DB・EPSS評価日2026-12-31・KEVカタログ版2026.12.31・OpenVEX 0.2.0模擬入力・承認済みAEGIS判定ルールに限定。fixed宣言のみでは修正済みと判断しない。VEX期限管理はAEGIS独自仕様。最終判断は業務責任者が行う。

- 実行ID：S8-20270101T052318796768Z
- 実行開始：2027-01-01T05:23:18.800194+00:00
- 実行終了：2027-01-01T05:24:22.049793+00:00
- 同一条件で2回実行
- 保存証跡のSHA-256照合済み

## 4. 全8項目の検証結果・証跡

### S8-01：EPSS取得・CVE照合

- 検証ID：TP-A-03-03-001
- 期待値Revision：1
- 観測証跡：OBS-0061
- 判定：限定合格

**実測結果・利用制約**

固定25 CVEのEPSS値・percentile・日付が保存データと25/25一致。 限定合格。EPSS評価日2026-12-31。予測精度そのものは未検証。

**保存証跡**

- [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)
- [expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)
- [execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)
- [sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)

### S8-02：KEV掲載・非掲載照合

- 検証ID：TP-A-03-03-002
- 期待値Revision：1
- 観測証跡：OBS-0062
- 判定：限定合格

**実測結果・利用制約**

固定25 CVEのKEV掲載判定が25/25一致。掲載1件・非掲載24件。 限定合格。KEVカタログ版2026.12.31。非掲載は悪用実績がないことを保証しない。

**保存証跡**

- [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)
- [expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)
- [execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)
- [sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)

### S8-03：KEV掲載CVEの実機検出

- 検証ID：TP-A-03-03-003
- 期待値Revision：1
- 観測証跡：OBS-0063
- 判定：限定合格

**実測結果・利用制約**

静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出。CVSS 10.0、EPSS 0.99999、KEV掲載を確認。 限定合格。固定静的SBOMによる検証。脆弱なライブラリの導入・実行なし。

**保存証跡**

- [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)
- [expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)
- [execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)
- [sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)
- [log4j.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/log4j.json)
- [log4j.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/log4j.json)

### S8-04：VEX適用と根拠

- 検証ID：TP-A-10-01-001
- 期待値Revision：2
- 観測証跡：OBS-0064
- 判定：限定合格

**実測結果・利用制約**

VEX適用前9件、適用後8件。CVE-2023-45803のみ抑制。対象製品・版・抑制理由・情報源を保存。 限定合格。模擬VEXによる限定評価。本番製品の影響根拠の真正性は未検証。

**保存証跡**

- [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)
- [expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)
- [execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)
- [sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)
- [V01.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V01.json)
- [V02.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V02.json)
- [vex-comparison.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/vex-comparison.json)
- [V02.vex.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/vex/V02.vex.json)

### S8-05：VEXステータス別動作

- 検証ID：TP-A-10-01-003
- 期待値Revision：1
- 観測証跡：OBS-0065
- 判定：限定合格

**実測結果・利用制約**

not_affectedは対象抑制、affectedとunder_investigationは対象維持。fixedはTrivyで抑制されたが、AEGISでは修正根拠不足として適用拒否。 限定合格。VEX宣言だけで修正済みと判断しない。fixedのTrivy実行は診断目的。

**保存証跡**

- [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)
- [expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)
- [execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)
- [sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)
- [V02.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V02.json)
- [V03.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V03.json)
- [V04.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V04.json)
- [V05.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V05.json)
- [vex-comparison.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/vex-comparison.json)
- [sprint8_policy.py](../../results/sprint8/S8-20270101T052318796768Z/sprint8_policy.py)

### S8-06：VEX異常系・期限管理

- 検証ID：TP-A-10-01-004
- 期待値Revision：1
- 観測証跡：OBS-0066
- 判定：限定合格

**実測結果・利用制約**

CVE・製品・版不一致では対象を維持。期限切れと不正JSONは適用前に拒否。 限定合格。期限管理はAEGIS独自仕様。OpenVEX全仕様への適合性は未検証。

**保存証跡**

- [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)
- [expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)
- [execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)
- [sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)
- [V06.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V06.json)
- [V07.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V07.json)
- [V08.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V08.json)
- [V09.vex.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/vex/V09.vex.json)
- [V10.vex.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/vex/V10.vex.json)
- [vex-policy.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/vex-policy.json)
- [sprint8_policy.py](../../results/sprint8/S8-20270101T052318796768Z/sprint8_policy.py)

### S8-07：統合対応優先度判定

- 検証ID：TP-A-03-04-001
- 期待値Revision：1
- 観測証跡：OBS-0067
- 判定：限定合格

**実測結果・利用制約**

25 CVE・33レコードの情報を統合。CVSS v3.1取得31件・unknown 2件。固定統合判定14/14条件一致。 限定合格。実データの影響評価はunassessed。VEX実測結果から最終対応判断への自動連携は未検証。統合判定14条件は模擬条件による評価。

**保存証跡**

- [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)
- [expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)
- [execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)
- [sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)
- [sprint8_policy.py](../../results/sprint8/S8-20270101T052318796768Z/sprint8_policy.py)

### S8-08：統合判定の再現性

- 検証ID：TP-A-03-04-002
- 期待値Revision：1
- 観測証跡：OBS-0068
- 判定：限定合格

**実測結果・利用制約**

固定条件による2回の正規化結果が完全一致。保護対象変更なし。 限定合格。同一環境・固定入力・保存DB・保存外部データによる限定再現性。

**保存証跡**

- [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)
- [normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)
- [expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)
- [execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)
- [sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)
- [freeze.json](../../results/sprint8/S8-20270101T052318796768Z/freeze.json)
- [run_sprint8.py](../../results/sprint8/S8-20270101T052318796768Z/run_sprint8.py)
- [sprint8_policy.py](../../results/sprint8/S8-20270101T052318796768Z/sprint8_policy.py)
- [commands.json](../../results/sprint8/S8-20270101T052318796768Z/commands.json)

## 5. 技術別の評価

| 技術 | 確認結果 | 利用制約 |
| --- | --- | --- |
| CVE | 固定25 CVE・33レコードを統合 | 任意入力の検出精度は未評価 |
| CVSS | v3.1取得31件・unknown 2件 | 公式算式による再計算は未実施 |
| EPSS | 保存データ25/25一致 | 予測精度の検証ではない |
| KEV | 掲載1件・非掲載24件 | 非掲載は安全性を保証しない |
| VEX | 正常・異常系10条件を限定確認 | 模擬入力・真正性未検証 |
| 統合判定 | 模擬14条件一致 | 実測VEXとの自動連携は未検証 |

### VEXの重要な実測結果

修正根拠が不足したfixed宣言でも、Trivyは対象脆弱性を抑制した。
AEGISでは修正根拠不足として業務適用を拒否した。

**脆弱性が表示されなくなったことと、安全性が確認されたことは同義ではない。**

## 6. 業務適用モデル

以下は承認済みの業務適用構想であり、全工程を接続した本番E2Eの実測結果ではない。

1. SBOMによる構成管理
2. Trivy・CVEによる脆弱性検出
3. CVSS・EPSS・KEVによる情報付加
4. VEX・影響根拠による製品影響評価
5. AEGISルールによる対応優先度判断支援
6. 業務責任者による確認・承認
7. 対応・監視・再評価

全工程で入力・判定根拠・証跡・履歴を保存する。

## 7. 業務利用時の必須管理条件

1. 脆弱性DBの版・更新日時・ハッシュ管理
2. CVSS採点元・仕様バージョンの明示
3. EPSS評価日・スコア・percentile管理
4. KEVカタログ版・更新日時管理
5. VEX発行元・対象・影響根拠・期限確認
6. 統合判定ルールの版管理・変更承認
7. 業務責任者による最終判断
8. 入力・実測値・判断根拠・履歴の保存

## 8. 利用制約・未検証事項

Sprint 8は固定25 CVE・33レコード・保存DB・保存外部データ・模擬VEXに限定。EPSS予測精度、CVSS公式算式による再計算、OpenVEX全仕様適合性、本番製品の影響根拠の真正性は未検証。KEV非掲載は悪用実績なしを保証しない。実データの影響評価はunassessed。VEX実測結果から最終対応判断への自動連携は未検証。統合判定14条件は模擬条件による評価。Log4jの検出8 CVEのうち外部情報統合対象は1 CVE。物理遮断・本番E2Eは未検証。

追加の未検証事項：

- EPSS中位区分の統合判定条件
- CVSS欠損時の統合判定条件
- 実データ33レコードの製品影響評価
- VEX発行元の真正性確認
- 本番環境での業務判断・対応効果
- AIBOM

## 9. 課題管理・再現性

ISS-05の限定解決と優先度「中」を維持する。
Sprint 8の成果は追加証跡として登録した。

固定条件の2回の正規化結果は完全一致し、保護対象の変更がないことを確認した。

異なる環境・任意入力・最新DBでの再現性を保証するものではない。

## 10. 研究責任者の承認記録

2027-01-01 研究責任者・原 桂介によるSTEP 6全4項目・STEP 7全5項目の正式承認。Sprint 8全8項目限定合格、Product Goal限定達成、条件付き利用可。追加実機検証なし。成果物更新・公開確認へ進む。

2026年12月31日の計画A正式完了記録は維持する。
Sprint 8の正式Doneは成果物更新・公開確認後に判断する。

## 研究理念

Evidence-Driven AI Engineering

期待値・実測結果・利用制約・承認履歴を分離し、根拠に基づく意思決定を支援する。


## 公開証跡について

公開版では環境固有情報の匿名化と、
第三者由来の脆弱性タイトル・説明文の省略を行っています。

検証結果、CVSSスコア・ベクトル、
評価判定および研究原本は変更していません。

- [公開用SHA-256マニフェスト](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)
- [原本と公開コピーの来歴](../../results/sprint8/S8-20270101T052318796768Z/public-evidence-provenance.json)
- [第三者通知](../third-party-notices.md)
