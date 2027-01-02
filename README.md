# Project AEGIS

研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。

[最終研究報告書](docs/verification/plan-a-final-report.md) ／ [計画Aの最新評価](docs/testing/plan-a.md)

<details>
<summary>以前の進捗記録</summary>

Sprint 5は[検証計画](docs/testing/plans.md#sprint-5-preparation)の登録のみを行いました。対象は既存2 ID・ISS-05で、現在判定・過去履歴を保持し実機未実行です。互換性は未確認・別承認、追加調査・依存導入・DB更新・公開は行いません。[Sprint 5の入口](docs/sprints/sprint-05.md)。

</details>

**Evidence-Driven AI Engineering — 自律・信頼・可視化**

Project AEGISは、公式文書の調査と実機検証を継続する、独立した汎用技術研究プロジェクト。
ローカルLLM、SBOM、AIBOM、AIエージェント、AIガバナンスの実現性、利点、欠点、制約を評価し、再利用できる知識・設計・PoCを蓄積する。
特定企業の製品開発を目的とせず、既存製品や自作方式は同じ評価条件で比較する研究対象として扱う。

| 項目 | 決定した名称・方針 |
| --- | --- |
| プロジェクト名 | Project AEGIS |
| 初期PoCコードネーム | Achernar（v0.1） |
| 研究理念 | Evidence-Driven AI Engineering |
| キャッチコピー | 自律・信頼・可視化 |
| 公開用リポジトリ名 | `aegis-achernar-lab` |

構想・提案は、実装済み機能や検証済み仕様と区別する。[研究方針・名称の管理](docs/architecture/project-identity.md)を参照。
公開前レビューとローカル表示確認を経て、公開用Wikiの初回公開を承認した。研究用ローカルディレクトリは引き続き`Project AEGIS-poc`を使用し、この研究用環境やGit履歴は外部公開しない。

名称決定前の技術調査・実機検証本文と証跡は履歴として保持する。過去資料にある旧名称や製品構想は当時の文脈であり、現在の研究目的を示すものではない。

## 背景・開発方針

AI×アジャイルで小さな検証を反復する。公式文書・公式GitHubを優先し、URL・確認日・版を残す。
公式資料で確認した事実、実機結果、推測、提案を区別し、検証の目的・仮説・手順・結果・考察・残課題を日本語Markdownで管理する。
ドキュメント・実装・テストを整合させ、将来のVitePress公開と完全閉域網での再現を考慮する。
公開情報・自作データ・ダミーデータだけを使用する。役割と品質・セキュリティの共通ルールは[AGENTS.md](AGENTS.md)を参照。

## 開発環境

2026-12-26の確認結果。詳細は[環境記録](results/environment.json)。

| 項目 | 内容 |
| --- | --- |
| 作業場所 | `${PROJECT_ROOT}` |
| OS | WSL2、Ubuntu 24.04.3 LTS（実機確認） |
| Python / Git / Trivy | 3.12.3 / 2.43.0 / 0.77.0（実機確認） |
| Git | 研究用はmain、開始時点でコミットなし。研究環境はコミット・pushしない |
| WSLメモリ | 約7.7GiB、Swap 2.0GiB（初期確認） |
| GPU | なし（依頼時の前提。GPU検証は対象外） |
| Docker | 依頼時はWSLから利用不可。Windows側CLIのパスは存在したが、利用可否の検証・利用はしていない |
| Ollama | PATH上にコマンドなし。未導入（依頼時の前提） |
| 開発環境 | VSCode＋Codex＋ChatGPT（依頼時の前提） |

追加ツール導入・システム設定変更は事前相談。Sprint 1ではDocker、Dify、Ollama、vLLM、ONNX Runtime、OPA、OpenShift AI、GPU環境を導入しない。

### 環境記録（Environment Baseline）について

環境記録は「どのOS・ツール版・資源条件で試した結果なのか」を後から説明し、再現や比較の基準にする記録です。結果と一緒に残すことで、ローカル環境と閉域網環境の違い、設定や版の違いによる影響を切り分けやすくなります。

既存の[環境JSON](results/environment.json)には、2026-12-26 17:10:48 JSTの記録日時と、9件のコマンド・終了コード・出力が残っています。Sprint 1の構築後の再確認であり、個別の作成者や専用の生成プログラムは原本に記録されていません。研究原本と、識別情報を加工した公開用コピーは別の記録として扱います。

[環境記録の詳しい読み方・来歴・比較方法・今後の収集方式案](docs/guide/environment-baseline.md)を参照してください。再利用可能な専用収集器は検索範囲では見つからず、今回は新規スクリプトの設計を提案するまでとしています。

## ディレクトリ構成

```text
Project AEGIS-poc/
├── README.md
├── AGENTS.md
├── .gitignore
├── docs/
│   ├── architecture/    # ロードマップ・方式検討
│   ├── research/        # 公式資料の調査
│   └── verification/    # 実機検証手順・結果・考察
├── samples/
│   ├── python/          # インストール禁止の解析用依存関係
│   ├── typescript/
│   └── container/
├── sbom/                # SBOM管理方針（Sprint 1生成物はresultsへ集約）
├── aibom/
├── policies/
├── scripts/             # 標準ライブラリでの再実行ツール
├── src/
├── tests/
├── results/             # 入力・JSON・ログ・要約・チェックサム
└── .cache/trivy/        # ローカルDB。Git管理対象外
```

## 技術調査ロードマップ

| STEP | 調査テーマ |
| --- | --- |
| 01 | SBOM・Trivyの基礎理解と実機検証 |
| 02 | CycloneDX・SPDX・依存関係管理 |
| 03 | CVE・CVSS・VEX・脆弱性管理 |
| 04 | Python＋FastAPIによるAPI化 |
| 05 | ローカルLLM・SLM・MoE・ONNX |
| 06 | AIエージェント・MCP・ワークフロー |
| 07 | AIBOM・AIサプライチェーン管理 |
| 08 | OPA・AIガバナンス・実行制御 |
| 09 | 完全閉域網を想定した運用検証 |
| 10 | 既存AIワークフロー製品・汎用エージェント基盤・自作方式の比較 |

固定計画ではなく、検証結果に応じて見直す。[評価候補・着手状況](docs/architecture/research-roadmap.md)。
開発世代には恒星名を使う。現在はv0.1 **Achernar**とし、後続世代の名称と管理方針は[ロードマップ](docs/architecture/research-roadmap.md#stellar-generations)に定める。

## 現在の進捗

Sprint 1: 基本構成と共同作業ルールを整備し、8用語を[公式資料に基づき整理](docs/research/01-sbom-basics.md)。
Trivy 0.77.0でCycloneDX 1.7の生成と、SBOMからの脆弱性23件（HIGH 8、MEDIUM 15）の検出に成功した。
詳細、完了条件、再実行結果は[実機検証記録](docs/verification/sprint1-trivy.md)、[完了報告](docs/verification/sprint1-report.md)を参照。

2026-12-27に、既存原本を変更せず[Sprint 1のテスト計画・項目・結果を事後整理](docs/verification/sprint1-test-plan.md)した。今回は文書の体系化・計画レビューまでとし、追加実行はしていない。
今後は[PoC検証標準](docs/guide/poc-verification.md)と[3文書のテンプレート](docs/guide/templates/index.md)を使用する。

Sprint 2は、承認された固定6依存を専用venvへ導入し、pip checkと厳密Schema再検証を完了しました。初回失敗を保持したまま対象3 ID・5観点の受入条件を確認しました。[実機報告](docs/verification/sprint2-report.md)。所有者がSprint Goal達成を承認し、Sprint 2はDoneです。実際のSprint 3はG4・ISS-03として正常系3・異常系5を実測済みで、所有者承認により正式Done（G4限定達成・ISS-03限定解決）です。Sprint 4は期待値改訂3の必須10/10合格・探索4/4完了を保存証跡から反映し、Done（所有者承認済み・限定達成）です。ISS-11は限定解決候補で、一般的完全性・OS別依存管理は未確認です。
Achernar全体の[完了条件](docs/architecture/research-roadmap.md#achernar-completion)、今後のPoC・方式比較の[共通評価軸と研究活動の役割分担](docs/architecture/project-identity.md#共通評価軸)を追記した。

## 実機検証の実施方法

前提: 既存のPython 3.12・Trivy 0.77.0を使う。以下のSprint 1手順はプロジェクトルートで実行し、追加依存は不要です。Sprint 2の厳密Schema用固定6依存は所有者承認後に専用venvへ導入・検証済みです。新たな依存導入は別途相談します。

```bash
# 初回・DB更新時（外部の公式DB配布先への通信が必要）
python3 scripts/run_sprint1.py --mode online

# 取得済みDBで再実行（DB更新・依存解決の外部通信を抑止）
python3 scripts/run_sprint1.py --mode offline

# DBなしでも実行できるSBOM生成だけの検証
python3 scripts/run_sprint1.py --mode generate

# 検出ゼロ等を誤って完了扱いしないための単体テスト
python3 -m unittest discover -s tests -v
```

各実行は`results/sprint1/<UTC実行ID>/`に別々に保存する。コマンド・終了コードは`commands.json`、検出は`scan.json`、集計は`summary.json`に記録する。
スキャン時のDB情報・SHA-256と生成物のチェックサムも保存する。初回DB取得に失敗した場合はログを確認し、通信可能な環境で`online`を再実行する。
`offline`はDBが未取得なら失敗する。実行スクリプトはこのPoCの3つの固定依存関係を検証対象とする。

`--offline-scan`単独ではDB更新を止められないため、スクリプトでは更新抑止フラグも併用する。
完全なネットワーク遮断の検証は別途必要。詳しくは[再実行・閉域網手順](docs/verification/sprint1-trivy.md)を参照。

## 技術調査・PoC Wiki（VitePress）

Node.js 20.20.0、npm 11.8.0で、VitePress 1.6.4を用いたローカル閲覧環境を追加した。
Viteは既知脆弱性に対応した6.4.6へ固定している（組合せと検証範囲は構築記録に記載）。
Python環境や検証用ライブラリは変更・インストールしない。

```bash
# 初回・再構築時。依存関係をlockファイルから復元する。
npm ci

# https://tako-chan0511.github.io/aegis-achernar-lab/ で閲覧。停止はCtrl+C。
npm run docs:dev

# 静的ビルドとリンク・アンカー・証跡ファイルの整合確認。
npm run docs:build

# ビルド結果を https://tako-chan0511.github.io/aegis-achernar-lab/ で閲覧。
npm run docs:preview
```

[Wikiトップ](index.md)から技術調査・実機検証・アーキテクチャ・ロードマップ・方式比較・Sprint別の記録へ移動できる。
日本語対応のローカル検索を備え、外部検索サービスを使わない。
本文は既存の`docs/`を直接使い、README・AGENTSやJSON・ログも元ファイルから参照する。

資料を追加するときは、カテゴリの`index.md`、該当Sprintページ、`docs/.vitepress/config.mjs`のサイドバーを更新し、`npm run docs:build`を実行する。
各Sprint完了時には調査・検証資料、実行証跡へのリンク、Sprintの成果・残課題・次回提案、一覧・ロードマップ・現在の進捗を更新する。ビルド・リンクチェック・既存テストを実行し、その結果を記録してから完了を報告する。
`package.json`と`package-lock.json`を同時に管理し、`node_modules/`、`.cache/npm/`、`docs/.vitepress/cache/`、`docs/.vitepress/dist/`はGit管理しない。

詳しい[起動・資料管理・Sprint追加手順](docs/guide/documentation.md)と[Wiki構築・検証記録](docs/verification/vitepress-setup.md)を参照。
公開用Wikiは、研究環境から許可したファイルだけを別ディレクトリへ生成し、GitHub Pagesへ配信する。研究環境の公開は行わない。

## AI間の資料受け渡し

`.exchange/`は参考資料・レビューの受け渡し専用です。`chatgpt/`はChatGPTとの設計・Excel、`gemini/`は第三者レビュー、`notebooklm/`は公式資料の調査・分析に使います。運用詳細はローカルの`.exchange/README.md`を参照してください。各AIサービスとの自動同期機能はありません。

- Windowsエクスプローラーでは、WSLのプロジェクトルートで `wslpath -w "$PWD/.exchange"` が表示するパスをアドレス欄へ貼り付けます。WSLからは `explorer.exe .exchange` でも開けます。
- VSCodeでは`.exchange/`を展開し、Codexには`.exchange/chatgpt/ファイル名.xlsx`等の相対パスを指定します。
- 受領ファイルは参考資料として保持します。正式な計画・項目・結果・判定・Tipsは既存の`management/poc/achernar.json`だけへ、依頼された範囲で反映し、Wiki・正式Excelを再生成・検査します。AIごとに独立した台帳を作りません。
- `.exchange/`はGit管理・Wiki・GitHub Pagesの対象外です。強制追加、Allowlistへの収録、公開ディレクトリへのコピー・リンクを行いません。初期設計Excelは旧`.cache/chatgpt-review/`から`.exchange/chatgpt/`へ内容を変えず移行しました。

## 公開WikiとSprint完了時の更新

- 公開Wiki：https://tako-chan0511.github.io/aegis-achernar-lab/
- 公開用リポジトリ：https://github.com/tako-chan0511/aegis-achernar-lab
- 公開用ソースの範囲とハッシュは`PUBLIC_FILES.json`、権利条件は公開用環境の`RIGHTS.md`で管理する。

1. 研究環境で調査・検証本文、Sprintページ、証跡リンク、進捗とロードマップを更新する。原本は保持する。
2. 公開用コピーを生成し、名称・識別情報の加工と第三者通知を確認する。秘密情報、DB、キャッシュ、内部レビュー、研究環境のGit履歴は含めない。
3. 公開用環境で次の検査を行い、実際のローカルURLで表示・検索・サイドバー・CSS/JavaScriptを確認する。

```bash
npm test
npm run docs:build
npm run docs:check
npm run public:check
npm run docs:preview
```

4. 所有者が更新内容を確認した後、公開用リポジトリでのみ、`PUBLIC_FILES.json`が列挙するソースと同一覧をステージする。`site/`、依存・キャッシュや研究原本はコミットしない。差分を確認してコミットし、`main`へpushする。
5. GitHub ActionsのPagesワークフローがテスト・ビルド・資産検査を通過してから`site/`だけを配信する。失敗時は成功扱いせず修正する。
6. Actionsの成功後、実際の公開URLでPC・モバイル表示、リンク、CSS/JavaScript、サイドバーと検索を確認し、公開コミット・URL・検査結果を記録してSprintを完了する。

公開用環境のbaseは`/aegis-achernar-lab/`。公開用ローカルプレビューは`https://tako-chan0511.github.io/aegis-achernar-lab/`、開発サーバーは`https://tako-chan0511.github.io/aegis-achernar-lab/`を使う。

自作コードはMIT、独自技術資料・検証データはCC BY 4.0、権利者表示はtako-chan0511。第三者資材は既存条件を維持し、適用範囲と条文は公開用環境のRIGHTS.mdとLICENSE.mdに記載する。

現在の技術評価は[Sprint非依存の総合PoCテスト管理](docs/testing/index.md)を使用します。旧Sprint 1の事後整理・証跡は履歴として保全し、現在の判定と実施Sprintを分けます。

正式Excelは総合・個別テスト計画／テスト項目・評価結果／技術課題・制約・Tipsの3シートです。既存の`management/poc/achernar.json`を更新した後は`npm run poc:refresh`でWiki・正式Excelの生成、ビルド、全出力の突合まで実行します。別の管理台帳を作成せず、初期の参考Excel・原本証跡は保持します。

2026-12-28の第三者レビュー対応では、評価対象・検証方法別の内訳、参照と限定判定の根拠、G1の必須条件と補助証拠、Excel主要列と判定色、将来の検証候補を同じ管理データから表示するよう改善しました。50項目の期待結果・判定と過去証跡は維持しています。[管理方式](docs/guide/test-management.md#gemini-management-update)と[対応記録](docs/guide/test-management-review.md#gemini-review-implementation)を参照してください。

Sprint 2は、承認された固定6依存を専用venvへ導入し、pip checkと厳密Schema再検証を完了しました。初回失敗を保持したまま対象3 ID・5観点の受入条件を確認しました。[実機報告](docs/verification/sprint2-report.md)。所有者がSprint Goal達成を承認し、Sprint 2はDoneです。実際のSprint 3はG4・ISS-03として正常系3・異常系5を実測済みで、所有者承認により正式Done（G4限定達成・ISS-03限定解決）です。Sprint 4は期待値改訂3の必須10/10合格・探索4/4完了を保存証跡から反映し、Done（所有者承認済み・限定達成）です。ISS-11は限定解決候補で、一般的完全性・OS別依存管理は未確認です。

Sprint 2は所有者承認によりDoneです。限定条件、Product Backlog、Retrospectiveと当時の次Sprint参考案（現行Sprint 3には未採用）は[検証報告](docs/verification/sprint2-report.md)を参照してください。

Sprint 3はG4・ISS-03の正常系3・異常系5を実測し、[検証報告書](./docs/verification/sprint3-report.md)へ反映しました。同一WSL2専用キャッシュでの限定達成を所有者が承認し、正式Doneです。未検証事項はProduct Backlogへ引継ぎます。

Sprint 4の[全14実行の結果・直接証跡・利用条件](docs/verification/sprint4-report.md)を正本から反映しました。循環依存は両形式5部品5辺一致。条件付き依存は両形式5部品4辺ですがsys_platform式が保持されず、OS別完全性は未確認です。

改訂1/2の期待値・過去判定・全履歴を保持し、対象2 IDへ改訂3の限定合格を追記しました。正式Done・ISS-11解決確定・公開の判断は行っていません。

Sprint 4の[第三者レビュー指摘反映](docs/verification/sprint4-review-update.md)を登録しました。改訂3の結果は登録済み。G2正式達成・Sprint正式Done・ISS-11限定解決の確定は所有者承認待ちです。ISS-13〜16はProduct Backlog・未着手とします。

Sprint 4正式Done・ISS-11限定解決と公開を所有者が承認しました。既存の限定条件・ISS-13〜16を維持し、次Sprintには着手しません。G2正式達成は別判断です。

## 公開用Wikiについて

研究用Wikiの資料・コード・結果を原則収録した公開用コピーです。名称と実機識別情報を加工しています。第三者アドバイザリーの長文説明は省略し、CVE・判定・版・CVSS・参照URLは維持しています。
[公開方針](docs/publication.md)と[権利の状態](RIGHTS.md)を参照してください。公開用環境のライセンスと公開更新手順は上記の案内を参照してください。
