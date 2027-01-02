# 実機検証

現在の評価は以下の最終報告書とSprint別検証報告を参照してください。

**研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。**

| 資料 | 内容 |
| --- | --- |
| [計画A最終報告書](./plan-a-final-report.md) | 最新の総合評価・利用条件・残課題 |
| [Sprint 9 管理ページ](../sprints/sprint-09.md) | 正式30項目・総合評価・最終報告への参照 |
| [Sprint 8 検証報告](./sprint8-report.md) | CVE・CVSS・EPSS・KEV・VEXの統合評価 |
| [Sprint 7 検証報告](./sprint7-report.md) | 性能・資源測定 |
| [Sprint 6 検証報告](./sprint6-report.md) | 自作ツール・CLI・異常系 |
| [Sprint 5 検証報告](./sprint5-report.md) | 検出精度・対応優先度・修正版比較 |
| [Sprint 4 検証報告](./sprint4-report.md) | 部品・依存辺・ライセンスの完全性 |
| [Sprint 3 検証報告](./sprint3-report.md) | 脆弱性DB搬入・更新・復元 |
| [Sprint 2 検証報告](./sprint2-report.md) | CycloneDX・SPDX・依存関係 |
| [Sprint 1 検証報告](./sprint1-report.md) | 初期構築・SBOM・Trivy |

## 過去の検証資料・研究経緯

<details>
<summary>以前の資料一覧と当時の状態</summary>

### 以前の一覧

検証目的・仮説・手順・実行結果・考察・残課題を記録します。
過去の検証本文と証跡は当時の名称・条件を保ち、現在の方針は[Project AEGISの方針](../architecture/project-identity.md)で管理します。

| 資料 | 内容 |
| --- | --- |
| [Sprint 5：検証計画・期待値改訂の登録](./sprint5-plan-registration.md) | 既存2 ID・ISS-05の計画反映のみ。実機未実行、判定・履歴・証跡を保持 |
| [Sprint 4：第三者レビュー指摘反映](./sprint4-review-update.md) | 改訂3の登録済み状態、Schema実行時証跡の制約、Tips/Backlog、G2と公開用匿名化を整合。所有者承認待ち |
| [Sprint 4：実機検証結果・DRIVE分析](./sprint4-report.md) | 必須10/10合格・探索4/4完了。全14保存Schemaエラー0。条件式未保持・OS別完全性未確認。指摘反映済み・所有者承認待ち |
| [Sprint 4：実行計画・期待値改訂の登録・整合性検査](./sprint4-plan-registration.md) | 計画・承認・改訂3採用・結果反映の登録履歴。旧期待値・過去判定・履歴を保持 |
| [Sprint 3：実機検証結果・DRIVE分析](./sprint3-report.md) | DB運用の正常系3・異常系5、全期待結果と実測・直接証跡・コマンド解説。所有者承認済み・正式Done（限定達成） |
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


</details>
