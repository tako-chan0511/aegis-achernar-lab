# 実機検証

検証目的・仮説・手順・実行結果・考察・残課題を記録します。
過去の検証本文と証跡は当時の名称・条件を保ち、現在の方針は[Project AEGISの方針](../architecture/project-identity.md)で管理します。

| 資料 | 内容 |
| --- | --- |
| [Sprint 3：実機検証結果・DRIVE分析](./sprint3-report.md) | DB運用の正常系3・異常系5、全期待結果と実測・直接証跡・コマンド解説。指摘反映済み・所有者承認待ち・正式完了未判定 |
| [Sprint 2：実機検証結果・DRIVE分析](./sprint2-report.md) | 同一入力のCycloneDX/SPDX、依存グラフ、license取得、Schema対照と未達・利用条件 |
| [Sprint 1：TrivyによるSBOM生成・スキャン](./sprint1-trivy.md) | コマンド、JSON構造、検出結果、再実行、閉域網の課題 |
| [Sprint 1：完了報告](./sprint1-report.md) | 完了条件と成果・残課題 |
| [Sprint 1：テスト計画書（事後整理）](./sprint1-test-plan.md) | 階層・ID・評価軸・参照資料・判定方針 |
| [Sprint 1：テスト項目一覧（事後整理）](./sprint1-test-cases.md) | 項目別の期待結果・実機結果・判定・利用制約・原本証跡 |
| [Sprint 1：テスト結果報告・計画レビュー](./sprint1-test-report.md) | 判定集計・未検証と追加候補・文書レビュー |
| [Wiki構築・検証記録](./vitepress-setup.md) | Node.js互換性、VitePress設定、検証結果 |
| [Project AEGISへの名称変更](./project-aegis-renaming.md) | 正式名称・研究方針の反映、既存資料・証跡の維持、変更後の検証 |
| [実行証跡の読み方](../../results/README.md) | 元のJSON・ログ・チェックサムの配置 |

過去の検証結果は当時の環境とDBによる記録です。最新環境で同じ件数になるとは限りません。

今後の計画・項目・報告は[PoC検証標準](../guide/poc-verification.md)と[テンプレート](../guide/templates/index.md)を使用します。
