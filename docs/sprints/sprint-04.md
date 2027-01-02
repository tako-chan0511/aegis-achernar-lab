# Sprint 4：ISS-11：入力多様性に対する部品・依存辺・ライセンスの完全性

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

状態: **Done（所有者承認済み・限定達成）**。開発世代: v0.1 Achernar。

## Sprint Goal

固定した必須5ケースで部品・辺・版・purl・licenseの保持／欠落と入力方式の制約をCDX/SPDXへ各々照合し、探索2ケースの循環・条件付き依存の観察結果を必須合否と分離して説明できる状態にする。

- [対象ID・受入条件案・手順・証跡保存計画](../testing/plans.md#sprint-4-preparation)
- [計画Aの現在判定・証跡](../testing/plan-a.md)
- [Achernarの完了条件](../architecture/research-roadmap.md#achernar-completion)
- [課題・制約・開始条件](../testing/issues.md)
- [DRIVEと共通管理方式](../guide/test-management.md)

必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 対象2 IDは改訂3の必須条件に限定合格。過去期待値・判定・履歴・原本は保持。第三者レビュー指摘反映済み、状態は所有者承認待ち、ISS-11は限定解決候補。[全14件の結果・直接証跡・制約](../verification/sprint4-report.md)。今回Trivy再実行・追加調査・環境変更・公開なし。 対象2 IDの現行実機結果登録フラグはtrue。Tipsと4件のProduct Backlog、Schema実行時証跡の制約、G2との関係を反映。 Sprint 4正式Done・ISS-11限定解決・既存限定条件/残課題を保持した公開を所有者が明示承認。

## 検証結果・第三者レビュー

[全ケースの実測・証跡・初心者向け解説](../verification/sprint4-report.md)

| 項目 | 状況 |
| --- | --- |
| status | 達成 |
| reason | 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 固定条件の技術的結果を反映した段階で、第三者レビュー指摘反映済み・所有者承認待ち。 所有者が固定範囲の達成と正式Doneを承認。 |
| owner_decision | Sprint 4正式Done・ISS-11限定解決・既存限定条件/残課題を保持した公開を所有者が明示承認。 |
