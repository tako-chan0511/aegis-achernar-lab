# Sprint一覧

資料本文はテーマ別ディレクトリで一元管理し、各Sprintページは目的・状態・関連資料へのリンクを持ちます。
現在の開発世代はv0.1 Achernarです。世代名は[Sprintとは別に管理](../architecture/research-roadmap.md#stellar-generations)します。
各Sprintの完了時には、資料・証跡リンク・一覧・ロードマップ・進捗を更新し、ビルド・リンクチェック・既存テストの結果を記録します。

| Sprint | テーマ | 状態 |
| --- | --- | --- |
| [Sprint 1](./sprint-01.md) | プロジェクト初期構築、SBOM・Trivy | 当時の実機検証は完了。テスト体系を事後整理・計画レビュー |
| [Sprint 2](./sprint-02.md) | CycloneDX・SPDX・依存関係管理の比較検証 | Done（所有者承認済み） |

Sprint 2は、承認された固定6依存を専用venvへ導入し、pip checkと厳密Schema再検証を完了しました。初回失敗を保持したまま対象3 ID・5観点の受入条件を確認しました。[実機報告](../verification/sprint2-report.md)。所有者がSprint Goal達成を承認し、Sprint 2はDoneです。次Sprintは計画案のレビュー待ちで実作業は未着手です。

現在の技術評価は[Sprint非依存の総合PoCテスト管理](../testing/sprints.md)を使用します。旧Sprint 1の事後整理・証跡は履歴として保全し、現在の判定と実施Sprintを分けます。

Sprint 2は所有者承認によりDoneです。限定条件、Product Backlog、Retrospectiveと次Sprintのレビュー待ち計画案は[検証報告](../verification/sprint2-report.md)を参照してください。
