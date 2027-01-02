# Sprint一覧

Sprint 1〜9の証跡を保持し、承認済み最終評価を反映します。

**研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。**

[計画Aの最新評価](../testing/plan-a.md) ／ [最終報告書](../verification/plan-a-final-report.md)

| Sprint | テーマ | 状態 |
| --- | --- | --- |
| [Sprint 1](./sprint-01.md) | 初期構築・SBOM・Trivy | 完了（当時の利用条件を維持） |
| [Sprint 2](./sprint-02.md) | CycloneDX・SPDX・依存関係 | 完了（当時の利用条件を維持） |
| [Sprint 3](./sprint-03.md) | 脆弱性DB搬入・更新・復元 | 完了（当時の利用条件を維持） |
| [Sprint 4](./sprint-04.md) | 部品・依存辺・ライセンスの完全性 | 完了（当時の利用条件を維持） |
| [Sprint 5](./sprint-05.md) | 検出精度・対応優先度・修正版比較 | 完了（当時の利用条件を維持） |
| [Sprint 6](./sprint-06.md) | 自作ツール・CLI・異常系 | 完了（当時の利用条件を維持） |
| [Sprint 7](./sprint-07.md) | 性能・資源測定 | 完了（当時の利用条件を維持） |
| [Sprint 8](./sprint-08.md) | CVE・CVSS・EPSS・KEV・VEXの統合評価 | 正式承認済み・公開確認前 |
| [Sprint 9](./sprint-09.md) | AIBOM・AIサプライチェーン管理 | 最終評価承認済み・Sprint Goal限定達成 |

## 過去の研究経緯

<details>
<summary>以前のSprint一覧と当時の記録</summary>

### 以前の一覧

資料本文はテーマ別ディレクトリで一元管理し、各Sprintページは目的・状態・関連資料へのリンクを持ちます。
現在の開発世代はv0.1 Achernarです。世代名は[Sprintとは別に管理](../architecture/research-roadmap.md#stellar-generations)します。
各Sprintの完了時には、資料・証跡リンク・一覧・ロードマップ・進捗を更新し、ビルド・リンクチェック・既存テストの結果を記録します。

| Sprint | テーマ | 状態 |
| --- | --- | --- |
| [Sprint 1](./sprint-01.md) | プロジェクト初期構築、SBOM・Trivy | 当時の実機検証は完了。テスト体系を事後整理・計画レビュー |
| [Sprint 2](./sprint-02.md) | CycloneDX・SPDX・依存関係管理の比較検証 | Done（所有者承認済み） |
| [Sprint 3](./sprint-03.md) | G4・ISS-03：脆弱性DBの搬入・更新・復元 | Done（所有者承認済み・限定達成） |
| [Sprint 4](./sprint-04.md) | ISS-11：部品・依存辺・ライセンスの完全性 | Done（所有者承認済み・限定達成）（必須10/10合格・探索4/4完了、限定条件） |
| [Sprint 5](./sprint-05.md) | ISS-05：検出精度・対応優先度・修正版比較（既存2 ID） | 計画登録済み・実機未実行（別途指示待ち） |

Sprint 5は[合意済み検証計画](../testing/plans.md#sprint-5-preparation)を改訂2として登録しました。既存判定・全履歴は保持し、Codexは`--check`も`--run`も実行しません。互換性は未確認・別承認で、正式判定・Sprint Goal達成・ISS-05解決は実機結果の所有者レビュー後です。下記の次Sprint未着手等の記述は各時点の履歴です。

Sprint 2は、承認された固定6依存を専用venvへ導入し、pip checkと厳密Schema再検証を完了しました。初回失敗を保持したまま対象3 ID・5観点の受入条件を確認しました。[実機報告](../verification/sprint2-report.md)。所有者がSprint Goal達成を承認し、Sprint 2はDoneです。実際のSprint 3はG4・ISS-03として正常系3・異常系5を実測済みで、所有者承認により正式Done（G4限定達成・ISS-03限定解決）です。Sprint 4は期待値改訂3の必須10/10合格・探索4/4完了を保存証跡から反映し、Done（所有者承認済み・限定達成）です。ISS-11は限定解決候補で、一般的完全性・OS別依存管理は未確認です。

現在の技術評価は[Sprint非依存の総合PoCテスト管理](../testing/sprints.md)を使用します。旧Sprint 1の事後整理・証跡は履歴として保全し、現在の判定と実施Sprintを分けます。

Sprint 2は所有者承認によりDoneです。限定条件、Product Backlog、Retrospectiveと当時の次Sprint参考案（現行Sprint 3には未採用）は[検証報告](../verification/sprint2-report.md)を参照してください。

Sprint 3の実施対象は所有者選定のG4・ISS-03です。[対象3 ID・受入条件案・証跡保存計画](../testing/plans.md#sprint-3-preparation)を正本から生成しています。Sprint 2終了時の別テーマの提案は当時の履歴として保持します。追加調査・実機検証・環境変更・公開は今回行いません。

Sprint 3の[検証報告書](../verification/sprint3-report.md)へ正常系3・異常系5の全結果と直接証跡・初心者向け実コマンド解説を反映しました。以前の「計画案・未着手」は当時の履歴です。追加調査・再検証・改善・公開・正式完了判定は今回行いません。

Sprint 4の[全14実行の結果・直接証跡・利用条件](../verification/sprint4-report.md)を正本から反映しました。循環依存は両形式5部品5辺一致。条件付き依存は両形式5部品4辺ですがsys_platform式が保持されず、OS別完全性は未確認です。

改訂1/2の期待値・過去判定・全履歴を保持し、対象2 IDへ改訂3の限定合格を追記しました。正式Done・ISS-11解決確定・公開の判断は行っていません。

Sprint 4の[第三者レビュー指摘反映](../verification/sprint4-review-update.md)を登録しました。改訂3の結果は登録済み。G2正式達成・Sprint正式Done・ISS-11限定解決の確定は所有者承認待ちです。ISS-13〜16はProduct Backlog・未着手とします。

Sprint 4正式Done・ISS-11限定解決と公開を所有者が承認しました。既存の限定条件・ISS-13〜16を維持し、次Sprintには着手しません。G2正式達成は別判断です。


</details>
