---
aside: false
title: Project AEGIS — 検証計画と評価
---

# Project AEGIS / Achernar

Evidence-Driven AI Engineering — 自律・信頼・可視化。公式資料と実機証跡で、何ができるか・どの条件で使えるかを確認する独立した技術研究です。


Product Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。 [最終研究報告書](./docs/verification/plan-a-final-report.md)を参照してください。

## この研究は何のために行うのか？

ソフトウェアには、外部から取り込んだ
多くの部品が使われています。

その部品に問題が見つかったとき、
どのシステムに影響するのか、
何から対応すべきなのかを判断する必要があります。

Project AEGISでは、その判断を支援する技術が
実際の業務で使えるかを、公式資料と実機検証に
基づいて評価しています。

## 今回の研究で分かったこと

計画Aでは、ソフトウェアの部品一覧を活用した
構成管理・脆弱性管理・ライセンス管理を評価しました。

- 使用しているソフトウェア部品を把握する。
- 部品に関係する脆弱性を調査する。
- 脆弱性への対応優先度や修正判断を支援する。
- 利用条件と、まだ確認できていない範囲を明確にする。

確認済みの固定条件では、条件付き利用が可能です。
本番環境での全面的な利用を保証するものではありません。

## 初めてお読みになる方へ

専門知識は必要ありません。
まず、研究の目的と技術の全体像をご覧ください。

**[計画A：初心者向けの技術解説から読む](./docs/testing/plan-a.md#plan-learning)**

技術に詳しい方や、評価結果だけを確認したい方は、
必要な資料へ直接進むことができます。

- [最新の技術評価・利用条件](./docs/testing/plan-a.md#plan-current-evaluation)
- [計画Aの最終報告書](./docs/verification/plan-a-final-report.md)
- [詳細テスト結果・実行証跡](./docs/testing/plan-a.md#plan-results)

## 研究全体の評価・進捗

<EvaluationOverview />

<details>
<summary>過去のSprint活動・検証経緯の詳細資料</summary>

- [Sprint 2：実機結果・利用条件・所有者判断](./docs/verification/sprint2-report.md)
- [Sprint 3：DB運用の限定結果・所有者判断](./docs/verification/sprint3-report.md)
- [Sprint 4：必須10実行合格・探索4実行完了・所有者判断](./docs/verification/sprint4-report.md)
- [Sprint 4：第三者レビュー指摘への対応経緯](./docs/verification/sprint4-review-update.md)

</details>
