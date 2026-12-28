# Sprint 1：SBOM・Trivy

実施日: 2026-12-26。状態: **完了**。
現在はProject AEGISの初期PoC Achernarへ引き継いでいます。名称決定前の調査・検証本文は当時の記録として保持します。

## 目的

プロジェクトの基本構成を整え、公式資料の調査と実機検証を組み合わせる最初の反復を実施しました。

## テスト体系化（2026-12-27の事後整理）

実施後の既存証跡から、テストを大項目・中項目・小項目へ分類し、IDと期待結果・判定を付けました。実行前の計画を復元したものではありません。原本の検証本文・完了報告・JSON・ログは変更していません。

- [テスト計画書](../verification/sprint1-test-plan.md)
- [テスト項目一覧・証跡との対応](../verification/sprint1-test-cases.md)
- [結果報告・未検証項目・計画レビュー](../verification/sprint1-test-report.md)
- [今後のPoC検証標準](../guide/poc-verification.md)／[3文書のテンプレート](../guide/templates/index.md)

状態は**文書の体系化・計画レビューまで**です。追加のPoC・単体テスト実行、DB更新、Sprint 2開始は行っていません。従来のSprint 1完了と、Achernar全体の完了条件や未検証項目を区別します。

## 関連資料

- [調査：SBOM関連技術の基礎](../research/01-sbom-basics.md)
- [実機検証：TrivyによるSBOM生成と脆弱性スキャン](../verification/sprint1-trivy.md)
- [Sprint 1完了報告](../verification/sprint1-report.md)
- [環境記録の読み方・来歴（後日解説）](../guide/environment-baseline.md)
- [次の調査テーマ・ロードマップ](../architecture/research-roadmap.md)

本文や検出件数は各資料を参照してください。このページへ複製せず、元の結果・考察との対応を保ちます。

現在の技術評価は[Sprint非依存の総合PoCテスト管理](../testing/index.md)を使用します。旧Sprint 1の事後整理・証跡は履歴として保全し、現在の判定と実施Sprintを分けます。

2026-12-28に、第三者レビューを受けた分類・参照・G1・Excel表示の改善をローカル管理へ反映しました。[対応記録](../guide/test-management-review.md#gemini-review-implementation)を参照してください。Sprint 1の実機結果を追加実行・変更したものではありません。
