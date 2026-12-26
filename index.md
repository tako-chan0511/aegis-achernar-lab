---
layout: home
title: Achernar — 技術研究・PoC Wiki
hero:
  name: Project AEGIS
  text: Achernar
  tagline: Evidence-Driven AI Engineering<br>自律・信頼・可視化
  actions:
    - theme: brand
      text: 研究方針を読む
      link: /docs/architecture/project-identity
    - theme: alt
      text: Sprint 1の記録を読む
      link: /docs/sprints/sprint-01
    - theme: alt
      text: ロードマップ
      link: /docs/architecture/research-roadmap
features:
  - title: 技術調査
    details: 公式文書の事実と、推測・提案を区別して整理する。
    link: /docs/research/
  - title: 実機検証
    details: 目的・仮説・手順・結果・制約と、元の実行証跡をたどる。
    link: /docs/verification/
  - title: アーキテクチャ・方式比較
    details: 検証に基づき構想を見直し、将来の方式比較につなげる。
    link: /docs/architecture/
---

## このWikiについて

**Project AEGIS**は、AIエージェント、ローカルLLM、ソフトウェア・AIサプライチェーン、ガバナンスを対象とする独立した汎用技術研究プロジェクトです。
特定企業の製品開発を目的とせず、公式資料と実機検証の証拠に基づいて、再利用できる知識とPoCを積み上げます。

初期PoCのコードネームは**Achernar（v0.1）**。研究理念は**Evidence-Driven AI Engineering**、キャッチコピーは**自律・信頼・可視化**です。
公開用リポジトリ名は`aegis-achernar-lab`に決定しています。公開名称の重複確認と公開前レビューは別途実施します。

- [プロジェクト概要・開発環境](./README.md)
- [プロジェクト方針・正式名称](./docs/architecture/project-identity.md)
- [共同作業ルール](./AGENTS.md)
- [Sprint一覧](./docs/sprints/index.md)
- [方式比較の計画](./docs/comparison/index.md)
- [Wikiの起動・資料の追加方法](./docs/guide/documentation.md)

現時点ではSprint 1のSBOM・Trivy検証が完了しています。未着手のテーマは、調査済み・実装済みとは扱いません。
過去資料の旧名称・当時の構想は履歴として保持し、現在の研究方針とは区別します。
