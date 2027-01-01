# Sprint 6：ISS-02：自作ツールの異常系・CLI例外処理

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `6638e2ffd940d557a38c630806d2fb5ed20c9ccb5b23b27c179949b0150124ca`。2027-01-01 研究責任者によるSTEP 9-1全8項目正式承認済み。計画Aは43/44件合格（限定合格を含む）、不合格0件、未検証1件（AIBOM）。Product Goal限定達成、条件付き利用可。Sprint 8全8項目限定合格。公開承認済み・公開確認前。。生成処理はPoCを実行しません。

状態: **Done（所有者承認済み・限定達成）**。開発世代: v0.1 Achernar。

## Sprint Goal

自作SBOM判定処理の異常入力拒否、およびCLI実行時の例外処理について、実際の挙動と証跡保存の限界を明確にする。

- [対象ID・受入条件案・手順・証跡保存計画](../testing/plans.md#sprint-6-preparation)
- [計画Aの現在判定・証跡](../testing/plan-a.md)
- [Achernarの完了条件](../architecture/research-roadmap.md#achernar-completion)
- [課題・制約・開始条件](../testing/issues.md)
- [DRIVEと共通管理方式](../guide/test-management.md)

単体・CLI結合テスト実装、構文確認、正式実行、証跡レビュー完了。
