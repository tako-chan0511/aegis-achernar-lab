# Wikiの起動・管理・更新

Project AEGISの研究資料を管理するWikiです。現在の初期PoCはAchernar（v0.1）。
研究理念・公開用名称・過去資料の扱いは[プロジェクト方針](../architecture/project-identity.md)、世代名は[ロードマップ](../architecture/research-roadmap.md#stellar-generations)を参照してください。

## 起動とビルド

確認済み環境はNode.js 20.20.0、npm 11.8.0、VitePress 1.6.4です。
このプロジェクトのNode.js要件は`package.json`に定義し、依存関係は`package-lock.json`で固定します。
OS・ツール版等の保存記録の読み方は[環境記録（Environment Baseline）](./environment-baseline.md)を参照してください。Sprint 1の環境原本と、Wiki構築時のNode.js・npmの別記録を区別します。
既知脆弱性への対応として、Viteは`overrides`で6.4.6へ固定しています。この組合せの実機確認と理由は[構築記録](../verification/vitepress-setup.md)を参照してください。

プロジェクトルートで実行します。

```bash
# 初回・依存関係の再現時。外部通信または準備済みnpmキャッシュが必要。
npm ci

# ローカル開発サーバー。停止はCtrl+C。
npm run docs:dev

# 静的ビルドとローカルリンク・アンカー・証跡の検査。
npm run docs:build

# ビルド済みサイトをローカルで確認。
npm run docs:preview
```

開発時の既定URLは`https://tako-chan0511.github.io/aegis-achernar-lab/`、プレビューは`https://tako-chan0511.github.io/aegis-achernar-lab/`です。
ポート使用中は終了し、別ポートへ自動変更しません。必要なら`npm run docs:dev -- --port 5174`で変更してください。
サーバーはループバックアドレスに限定します。公開・デプロイの設定は含めません。

## 一元管理とディレクトリ

- 元の調査・検証本文は`docs/`のMarkdownを直接編集する。
- トップページはルートの`index.md`、設定は`docs/.vitepress/config.mjs`。
- `srcDir: '..'`により、URLとリポジトリの階層をそろえる。既存の`../../results/`や`../../README.md`も維持する。
- README・AGENTSや各領域のREADMEも元ファイルからページを生成する。Wiki用に本文をコピーしない。
- JSON・ログ・コード等の証跡は`results/`等の元ファイルを参照する。配信アダプターが開発時に直接配信し、ビルド時に出力へ含める。出力は再生成可能であり、編集・Git管理しない。
- 配信アダプターの対象は`results/`、`samples/`、`scripts/`、`tests/`内の`.json`、`.txt`、`.log`、`.py`、`.mjs`。隠しファイル、シンボリックリンク、`node_modules`、`__pycache__`は対象外。
- 生の検証結果の`results/sprint1/`配下のMarkdownはページ生成対象外。実機検証ページからJSON・ログを参照する。
- キャッシュ・生成物は`node_modules/`、`.cache/npm/`、`docs/.vitepress/cache/`、`docs/.vitepress/dist/`。すべてGit管理対象外。

生成URLの例: `docs/research/01-sbom-basics.md` → `/docs/research/01-sbom-basics.html`。
資料本文では相対リンクと`.md`を使い、GitHub等のMarkdown閲覧との整合を保ちます。

## 資料とSprintの追加

PoC検証を計画するときは[PoC検証標準](./poc-verification.md)に従い、[計画書・項目一覧・結果報告書のテンプレート](./templates/index.md)を使用します。[Sprint 1の事後整理](../verification/sprint1-test-plan.md)を記入例とし、事前計画と事後整理を区別してください。

1. `docs/research/`、`docs/verification/`、`docs/architecture/`、`docs/comparison/`の適切な場所にMarkdownを追加する。
2. 検証資料には目的、仮説、環境、手順・コマンド、終了コード、実行結果、考察、残課題を記録する。
3. 出典URL・確認日・対象バージョンを明記し、公式資料で確認／実機で確認／推測／提案／未検証を区別する。
4. 該当カテゴリの`index.md`と、対応する`docs/sprints/sprint-NN.md`からリンクする。本文を重複させない。
5. 新Sprintは`docs/sprints/index.md`にも追加し、`docs/.vitepress/config.mjs`のサイドバーを更新する。
6. `npm run docs:build`で本文・リンク・アンカー・証跡を確認し、`npm run docs:dev`で検索、表、コード、狭い画面の目次を確認する。

Markdown中で`<実行ID>`等をそのまま書くとVueのタグと解釈されます。コード記法またはコードブロックで囲んでください。
既存の証跡は編集せず、新しい実行IDへ保存します。

## 各Sprint完了時の更新ルール

VitePress資料の更新を、各Sprintの完了条件に含めます。

1. 調査・検証本文に実施内容、結果、考察、制約、残課題を記録し、元の証跡へリンクする。
2. 該当Sprintページの状態・成果・残課題・次回提案と、カテゴリ一覧・Sprint一覧・必要なサイドバーを更新する。本文は複製しない。
3. ロードマップの状態とREADMEの現在の進捗を、実際の完了範囲にそろえる。世代とSprint番号を混同しない。
4. `npm run docs:build`、`npm run docs:check`、既存テスト（現在は`python3 -m unittest discover -s tests -v`）を実行し、結果を保存する。表示・検索に影響があればローカル画面でも確認する。
5. 成功・失敗・未検証を区別して完了報告する。証跡を追加・更新した場合は最後に再ビルドし、配信内容との一致を確認する。

名称変更前の技術調査・実機検証本文・既存証跡は、当時の文脈を保持するため書き換えません。現在の方針の変更や再検証は新しい記録へ追加します。
公開用リポジトリ名の決定だけで、ローカルディレクトリの改名、Gitコミット、push、外部公開を実施しません。

## 検索・リンクの確認

検索はVitePressのローカル検索で、外部サービスのAPIキーや通信を必要としません。
日本語は`Intl.Segmenter('ja')`で分割して索引とクエリをそろえます。現行の主要ブラウザーで閲覧してください。

`npm run docs:build`はリンクエラーを無視しません。ビルド後の`docs:check`では、生成されたHTML内のローカル参照先、アンカー、アセットが存在することと、証跡ファイルの内容一致を検査します。
外部公式サイトの可用性・リンク先内容はこのローカル検査の対象外です。調査更新時に確認日とともに見直してください。

## 依存関係の更新

VitePressの更新時はNode.js互換性を公式の対象版資料で確認し、`package.json`と`package-lock.json`を同時に更新します。
`npm ci`、ビルド、開発サーバー、検索・リンクを再確認し、Pythonの既存テストが成功することを確認します。
Viteの`overrides`を外すと旧版へ戻るため、監査と互換性確認なしに削除しません。
Pythonの依存関係や検証用requirements.txtは、Wikiの構築のために変更・インストールしません。
完全閉域網向けのnpm依存関係の搬入・クリーン環境復元は別途検証します。

## ブラウザーによる任意の再検査

WSLから既存Windows版Chromeを利用できる場合、ビルド後に次を実行できます。

```bash
python3 scripts/check-docs-browser.py
```

一時的なループバックサーバー（既定4180番）と専用プロファイルを使い、PC／スマートフォン幅、検索、メニュー、検索結果への遷移を確認します。
結果は`results/docs-site/browser-check.json`、画像とブラウザーの診断ログは`.cache/docs-ui/`に保存します。サーバーは終了時に停止します。
既存Windows Chromeがない環境では自動インストールしません。通常のブラウザーで同項目を手動確認してください。
ブラウザー検査等で証跡を更新した場合、最後に`npm run docs:build`を再実行し、サイトの配信内容を最新の元ファイルへそろえます。

[構築時のバージョン選定・実機検証記録](../verification/vitepress-setup.md)

現在の技術評価は[Sprint非依存の総合PoCテスト管理](./test-management.md)を使用します。旧Sprint 1の事後整理・証跡は履歴として保全し、現在の判定と実施Sprintを分けます。


## 計画Aの初心者向け解説・証跡導線（ローカルレビュー）

総合結論と評価を維持し、計画の`learning`設定から図解・用語・簡略例・保存コマンドを表示します。保存コマンドはmanagement JSONへコピーせず、results配下のJSONパス・位置・SHA-256を結び付け、生成時に実際の文字列／引数配列を読んで再掲します。引数配列の表示はシェル引用で整形し、記録されていないオプション・環境変数は補完しません。CLI終了コードとrun全体の終了コードを区別しています。簡略コマンド例は説明用の未実行例です。

入力リンクのため、既存拡張子に加えて自作fixtureの`samples/sprint2/lock/pyproject.toml`、`poetry.lock`と4つの`aegis_*.dist-info/METADATA`だけをファイル名で固定してローカル証跡配信へ追加しました。実venv・DB・キャッシュ・秘密情報を配信範囲へ追加していません。拡張子のないMETADATAも実在ファイルを優先してリンク検査します。今後の公開候補生成では同じ個別ソースを公開用Allowlistへ審査登録し、匿名化後の実行記録に対してコマンド参照ハッシュを再計算します。今回公開候補の生成・Git操作・Pages更新は実施しません。
