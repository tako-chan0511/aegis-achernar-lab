# Sprint 5：ISS-05：脆弱性検出の精度・対応優先度・修正版比較

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `0e921f4241009ef4232b63f85a905174b15895786d1772d03836e930cdefb306`。2027-01-01 研究責任者によるSTEP 9-1全8項目正式承認済み。計画Aは43/44件合格（限定合格を含む）、不合格0件、未検証1件（AIBOM）。Product Goal限定達成、条件付き利用可。Sprint 8全8項目限定合格。公開承認済み・公開確認前。。生成処理はPoCを実行しません。

状態: **Done（所有者承認済み・限定達成）**。開発世代: v0.1 Achernar。

## Sprint Goal

SBOMから検出した脆弱性の精度、対応優先度、修正版への更新効果と互換性の確認範囲を、証跡で説明できるようにする。

- [対象ID・受入条件案・手順・証跡保存計画](../testing/plans.md#sprint-5-preparation)
- [計画Aの現在判定・証跡](../testing/plan-a.md)
- [Achernarの完了条件](../architecture/research-roadmap.md#achernar-completion)
- [課題・制約・開始条件](../testing/issues.md)
- [DRIVEと共通管理方式](../guide/test-management.md)

固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 2026-12-31 所有者が実機・追加互換性試験の結果レビューと限定合格・ISS-05限定解決・正式Doneを承認。公開は別途確認。

## 検証結果・第三者レビュー

[全ケースの実測・証跡・初心者向け解説](../verification/sprint5-report.md)

| 項目 | 状況 |
| --- | --- |
| status | 達成 |
| reason | 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| owner_decision | 2026-12-31 所有者が実機・追加互換性試験の結果レビューと限定合格・ISS-05限定解決・正式Doneを承認。公開は別途確認。 |
