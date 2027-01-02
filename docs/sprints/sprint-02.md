# Sprint 2：CycloneDX・SPDX・依存関係管理の比較検証

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

状態: **Done（所有者承認済み）**。開発世代: v0.1 Achernar。

## Sprint Goal

Trivy 0.77.0と版固定した公式Schemaを用い、同じ自作・既存入力に対するCycloneDX 1.7／SPDX 2.3の構造適合、部品・依存辺・ライセンス表現の保持・欠落と入力条件の差を、証跡に基づいて説明できる状態にする。

## 計画レビューの入口

- [対象3 ID・5観点の検証準備計画、公式資料・期待結果案・手順・WSL2条件](../testing/plans.md#sprint-2-preparation)
- [現在の計画A・判定・過去証跡](../testing/plan-a.md)
- [課題・制約・開始条件](../testing/issues.md)
- [DRIVEと共通管理方式](../guide/test-management.md)
- [PoC検証標準](../guide/poc-verification.md)
- [Achernarの完了条件・ロードマップ](../architecture/research-roadmap.md#achernar-completion)

## 実行状況とSprint Goal評価

S2-20261228-02-schemaで厳密format・正式Schemaの再検証が成功。pip check終了0。初回失敗を保持し、対象3件が限定合格、5観点の受入条件を確認。Sprint Goalは技術的達成、所有者の最終判断待ち。 所有者がSprint Goal達成を承認しSprint 2をDoneとした。次Sprintは計画案のレビュー待ち。

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 版固定の正式Schemaと全正負対照、SPDX生成・形式比較、固定グラフ3部品2辺、既知3licenseと欠落1件を確認。対象3 IDは改訂2で限定合格。回帰45件、3シートExcel・Wiki・HTMLの整合、PC/モバイル表示と実ダウンロードを確認し、承認済み受入条件を満たした。 |
| owner_decision | 所有者が受入基準の充足に基づきSprint Goal達成を承認。Sprint 2はDone。Achernar全体の完了判断とは別。 |

[実機結果・DRIVE分析・利用条件](../verification/sprint2-report.md)
