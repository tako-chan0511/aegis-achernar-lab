# Sprint 8：脆弱性情報統合・VEX・対応優先度

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

状態: **正式承認済み・公開確認前**。開発世代: v0.1 Achernar。

## Sprint Goal

CVE・CVSS・EPSS・KEV・VEXを統合し、固定条件で脆弱性対応優先度を証跡に基づいて判断できる。

- [対象ID・受入条件案・手順・証跡保存計画](../testing/plans.md#sprint-8-preparation)
- [計画Aの現在判定・証跡](../testing/plan-a.md)
- [Achernarの完了条件](../architecture/research-roadmap.md#achernar-completion)
- [課題・制約・開始条件](../testing/issues.md)
- [DRIVEと共通管理方式](../guide/test-management.md)

正式実機検証完了。全8項目限定合格。固定条件2回の正規化結果一致。研究責任者による業務適用評価承認済み。Product Goal限定達成、条件付き利用可。成果物更新・公開確認中。

## 検証結果・第三者レビュー

[全ケースの実測・証跡・初心者向け解説](../verification/sprint8-report.md)

| 項目 | 状況 |
| --- | --- |
| status | 達成 |
| reason | 固定条件の限定範囲でSprint Goal達成。全8項目限定合格。本番E2Eおよび実製品影響評価は未検証。 |
| owner_decision | 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目・STEP 7全5項目の正式承認。Sprint 8全8項目限定合格、Product Goal限定達成、条件付き利用可。追加実機検証なし。成果物更新・公開確認へ進む。 |
