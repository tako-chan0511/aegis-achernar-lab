# Sprint 6：ISS-02：自作ツールの異常系・CLI例外処理

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `e0318ac1af2bdba92e08deed39d5d20488de83e85ae316c285ff78cee3d5a918`。2026-12-31 研究責任者・原 桂介によるSTEP 36全8項目の正式承認済み。Product Goal限定達成、条件付き利用可。Sprint 7で主要検証終了。追加実機検証・Sprint 8なし。成果物反映・公開確認後に正式完了。。生成処理はPoCを実行しません。

状態: **Done（所有者承認済み・限定達成）**。開発世代: v0.1 Achernar。

## Sprint Goal

自作SBOM判定処理の異常入力拒否、およびCLI実行時の例外処理について、実際の挙動と証跡保存の限界を明確にする。

- [対象ID・受入条件案・手順・証跡保存計画](../testing/plans.md#sprint-6-preparation)
- [計画Aの現在判定・証跡](../testing/plan-a.md)
- [Achernarの完了条件](../architecture/research-roadmap.md#achernar-completion)
- [課題・制約・開始条件](../testing/issues.md)
- [DRIVEと共通管理方式](../guide/test-management.md)

単体・CLI結合テスト実装、構文確認、正式実行、証跡レビュー完了。
