# Sprint 3：G4・ISS-03：脆弱性DBの搬入・更新・復元

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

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
