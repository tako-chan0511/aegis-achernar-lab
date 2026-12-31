# Sprint 6：ISS-02：自作ツールの異常系・CLI例外処理

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `0bba8c19c24bb49c4f1b6da8151dce78e115359f2bfc2bb5bda73d50b1be5e68`。Sprint 2/3の正式Doneを維持。Sprint 4正式Done・ISS-11限定解決・公開は所有者承認済み。固定条件の限定達成であり、ISS-13〜16はProduct Backlog・未着手。G2正式達成・計画A全域の判断とは別。。生成処理はPoCを実行しません。

状態: **Done（所有者承認済み・限定達成）**。開発世代: v0.1 Achernar。

## Sprint Goal

自作SBOM判定処理の異常入力拒否、およびCLI実行時の例外処理について、実際の挙動と証跡保存の限界を明確にする。

- [対象ID・受入条件案・手順・証跡保存計画](../testing/plans.md#sprint-6-preparation)
- [計画Aの現在判定・証跡](../testing/plan-a.md)
- [Achernarの完了条件](../architecture/research-roadmap.md#achernar-completion)
- [課題・制約・開始条件](../testing/issues.md)
- [DRIVEと共通管理方式](../guide/test-management.md)

単体・CLI結合テスト実装、構文確認、正式実行、証跡レビュー完了。
