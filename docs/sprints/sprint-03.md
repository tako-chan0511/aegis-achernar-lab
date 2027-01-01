# Sprint 3：G4・ISS-03：脆弱性DBの搬入・更新・復元

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `d91540af9da938353415203f2d9dd2416f94c2fde08355a8bb50b29ecf3da8f5`。2027-01-01 研究責任者によるSTEP 9-1全8項目正式承認済み。計画Aは43/44件合格（限定合格を含む）、不合格0件、未検証1件（AIBOM）。Product Goal限定達成、条件付き利用可。Sprint 8全8項目限定合格。公開承認済み・公開確認前。。生成処理はPoCを実行しません。

状態: **Done（所有者承認済み・限定達成）**。開発世代: v0.1 Achernar。

## Sprint Goal

Trivy 0.77.0とSprint 1の保存SBOMを固定し、専用キャッシュにおけるDB搬入の完全性と照合、異なる世代への更新差分、旧DBと更新前結果への復元、欠落・破損資材の拒否を証跡で説明できる状態を目指す。G4の達成判断は検証と所有者レビュー後に行う。

- [対象ID・受入条件案・手順・証跡保存計画](../testing/plans.md#sprint-3-preparation)
- [計画Aの現在判定・証跡](../testing/plan-a.md)
- [G4と完了条件](../architecture/research-roadmap.md#achernar-completion)
- [課題・制約・開始条件](../testing/issues.md)
- [DRIVEと共通管理方式](../guide/test-management.md)

保存済み正常系3・異常系5の限定合格と第三者レビュー6項目の反映に基づき、所有者がSprint 3正式Done・G4限定達成・ISS-03限定解決を承認。期待値改訂1・原本証跡・過去履歴は不変。未検証事項はISS-04・05・06・09・11・12へProduct Backlogとして引継ぐ。追加調査・実機再検証・次Sprint着手は行わない。

## 検証結果・第三者レビュー

[全ケースの実測・証跡・初心者向け解説](../verification/sprint3-report.md)

| 項目 | 状況 |
| --- | --- |
| status | 達成 |
| reason | 正常系3（A→B→A）・異常系5の全8ケースの期待条件を保存済み証跡で確認。Trivy 0.77.0・固定SBOM・固定DB A/B・同一WSL2専用キャッシュに限る限定達成。計画A全域や本番運用への一般化は未承認。 |
| owner_decision | 所有者がSprint 3の限定達成と正式Doneを承認。G4は限定達成、ISS-03は限定解決。未検証事項はProduct Backlogへ引継ぎ、次Sprintには着手しない。 |
