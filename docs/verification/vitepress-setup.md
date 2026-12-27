# VitePress Wiki構築・検証記録

実施日: 2026-12-26。対象: ローカルでの資料閲覧。公開・デプロイは対象外。

## 目的・仮説

既存Markdownと証跡を一元管理したまま、Wiki形式のナビゲーションと検索を追加する。
Node.js 20.20.0で互換性のあるVitePress 1.6.4を使えば、Python環境を変更せず実現できると仮定する。

## 公式資料で確認

確認日はいずれも2026-12-26。対象版を1.6.4に固定して確認した。

| 公式資料 | 確認事項 |
| --- | --- |
| [VitePress 1.6.4 Getting Started](https://vuejs.github.io/vitepress/v1/guide/getting-started) | Node.js 18以上、既存プロジェクトへの導入、dev/build/preview |
| [VitePress v1.6.4 package.json](https://github.com/vuejs/vitepress/blob/v1.6.4/package.json) | 対象版と依存関係 |
| [Routing](https://vuejs.github.io/vitepress/v1/guide/routing) | srcDir、MarkdownとURLの対応 |
| [Asset Handling](https://vuejs.github.io/vitepress/v1/guide/asset-handling) | Markdownの通常リンクで参照したJSON・ログは自動配信されない |
| [Local Search](https://vuejs.github.io/vitepress/v1/reference/default-theme-search) | ローカル検索とMiniSearch設定 |
| [Vite 6.4.6 package.json](https://github.com/vitejs/vite/blob/v6.4.6/packages/vite/package.json) | Node.jsの対応範囲（18、20、22以上） |
| [Vite公式アドバイザリー](https://github.com/advisories/GHSA-p4f5-76q4-ffq7) | 開発サーバーの既知脆弱性と6.4.6での修正 |

現行サイトの2系alphaの要件と1系を混同せず、既存Node.jsのまま利用できる1.6.4を選択した。
Node.js 20.20.0とnpm 11.8.0の互換性は、最終的にはインストールと実際のビルドで確認する。

### 依存関係の修正

最初の標準依存解決ではVite 5が選択され、`npm audit`で3件（critical 1、moderate 2）を検出した。
VitePress 1.6.4を維持し、`package.json`の`overrides.vite`で修正版の**Vite 6.4.6**へ固定した。
Vueプラグイン5系のpeer dependencyはVite 5／6を許容する。
ただしVitePress 1.6.4の宣言するVite 5の依存範囲を上書きする組合せであり、VitePress公式がこの組合せを保証しているとは扱わない。
このプロジェクトでビルド、開発サーバー、検索、表示を検証し、以後の更新でも再確認する。
変更前後の結果は[初回監査](../../results/docs-site/npm-audit-initial.json)と[最終監査](../../results/docs-site/npm-audit-final.json)へ保存する。

## 構築内容

トップ、技術調査、実機検証、アーキテクチャ、ロードマップ、方式比較、Sprint一覧を相互にリンクする。
既存本文は移動・複製せず、ルートのREADME・AGENTSもそのままページ化する。
証跡のJSON・ログ・コードは許可したディレクトリと拡張子だけを配信する。
検索は日本語分割に対応するローカル索引とし、外部サービスを使用しない。

## 実施手順・コマンド

```bash
node --version
npm --version
npm view vitepress@1.6.4 version engines --json
npm install
npm ci --offline --no-audit
npm audit --json
npm run docs:build
npm run docs:dev
npm run docs:preview
python3 scripts/check-docs-browser.py
python3 -m unittest discover -s tests -v
```

初回のnpmレジストリ確認はサンドボックスのDNS制限で失敗したため、許可されたネットワーク実行で再試行する。
インストール先はプロジェクト内`node_modules`、npmキャッシュは`.cache/npm`。グローバルインストールやシステム設定変更は行わない。

## 実機検証結果

以下は今回の環境で実機確認した結果。

| 検証 | 結果 |
| --- | --- |
| バージョン | Node.js 20.20.0、npm 11.8.0、VitePress 1.6.4、Vite 6.4.6、esbuild 0.25.12 |
| lockファイルからの復元 | `npm ci --offline --no-audit`、終了コード0。取得済みキャッシュから129パッケージを復元 |
| 最終npm監査 | 終了コード0、検出0件（検査時点） |
| 静的ビルド | `npm run docs:build`、終了コード0。23 HTMLファイル（404ページを含む）を生成 |
| ローカルリンク検査 | `docs:check`成功。生成HTMLの参照先・アンカーと、配信する元ファイルのバイト一致を確認 |
| dev／preview | `127.0.0.1:5173`／`127.0.0.1:4173`で起動。カテゴリ・既存資料・JSON・ログ・コード等へのHTTP確認34件がすべて200。証跡の内容も一致 |
| Chrome・PC幅 | 1440pxでトップ・検証ページの表示、サイドバー、表・コードの存在、横方向にはみ出さないことを確認 |
| Chrome・スマートフォン幅 | iframeに390pxを適用して表示と横方向のはみ出し、目次メニューの開閉を確認 |
| 検索 | 3画面すべてで`SBOM`・`脆弱性`の検索結果を取得し、検索結果への遷移に成功 |
| Python | 既存単体テスト7件成功。既存Pythonファイル・依存関係は変更せず、新しい任意のブラウザー検査スクリプトだけを追加 |
| Sprint 1証跡 | 保存済みチェックサムと入力スナップショットの一致を確認。過去の結果は変更していない |
| Git管理 | node_modules、npmキャッシュ、VitePress cache／dist／.tempが除外されることを確認。コミット・プッシュなし |

検証証跡:

- [環境・依存関係・Pythonテスト](../../results/docs-site/environment-and-python.json)
- [HTTP配信確認](../../results/docs-site/http-smoke.json)
- [ブラウザー検査結果](../../results/docs-site/browser-check.json)
- [変更ファイル一覧](../../results/docs-site/file-changes.json)
- [最終npm監査](../../results/docs-site/npm-audit-final.json)

スクリーンショットはローカルの`.cache/docs-ui/`へ保存し、トップ・検証ページのPC表示とスマートフォン幅の表示を目視確認した。
検査用スクリプトはWindows版Chromeの既存実行ファイルとPython標準ライブラリだけを使う。追加ブラウザーのインストールは行っていない。

### 実行環境の制約と対処

Codexのサンドボックス内ではnpmのDNS通信、およびesbuildのバイナリ確認が`EPERM`で失敗した。
許可された通常実行権限で再試行し、依存関係の復元・ビルド・ループバックサーバーの動作を確認した。システム設定は変更していない。

Windows Chromeは小さいウィンドウ幅に下限があるため、スマートフォンの検査ではiframeに390pxを明示し、実際のフレーム幅も検査した。
WSLのUNCパスに置いた専用プロファイルではChromeのDBロック等の警告が出たが、DOMの生成、検索、遷移、画像保存はいずれも成功した。
Chromeの警告が一切ないことや、すべてのブラウザーでの互換性を保証する検証ではない。

## 判明した事実・考察

**実機で確認**: 元Markdownの移動・本文コピーなしで、Wiki化と既存の証跡リンクを両立できた。Node.jsの依存関係はPython環境から分離できた。
VitePressの通常リンクだけでは配信されない証跡や、HTML扱いされる`.log`・`.py`は、配信アダプターとレンダラーの調整が必要だった。

**提案**: 次Sprintはカテゴリ・Sprintの入口へリンクを追加する運用を継続し、資料の増加に応じてサイドバーを見直す。
VitePressの上位版を評価する際は、Node.js互換性とVite上書きの要否を再確認する。

## 制約・残課題

このサイトはローカル閲覧用。公開前のデータ選別やデプロイ設計は未実施。
依存関係の完全閉域網への搬入・再構築は今後の検証対象。
方式比較ページは計画の入口であり、Dify等の実機評価は行っていない。
外部公式サイトのリンク先はビルド時に一括検査していない。ローカル参照・アンカーの検査と区別する。

## 2026-12-27：研究方針の追記

以下は構築当時の記録と区別した、文書更新時の検証記録です。

- 目的・仮説: 既存構成・テーマを維持して、Achernarの完了条件、共通評価軸、役割分担、次回Sprintを追記できることを確認する。
- 入力: 研究オーナーによる2026-12-27の追記依頼。技術仕様の追加調査は行わず、公式資料・対象ツールの版は既存記録を参照する。
- 変更: トップ、研究方針、ロードマップ、README、Sprint一覧・予定ページ、サイドバー。Sprint 2は予定・未着手とし、実機検証は開始していない。
- 実機で確認: `npm run docs:build`、`npm run docs:check`、`python3 -B -m unittest discover -s tests -v`は終了コード0。26 HTMLページ、1,107ローカル参照・アンカー、66証跡ファイル一致、既存7テスト成功（本節追加前の検査値）。
- 公開候補: Allowlistから別出力先へ生成し、既存の生成器テスト、bundle監査、ビルド・リンク、Pythonテスト18件、ソース・資産検査、HTTP配信、秘密情報検査を実行し、すべて終了コード0。秘密情報候補は未検出、生成中の研究原本ハッシュは一致した。
- 制約: 初回の公開候補テストと開発サーバーはサンドボックスのループバック通信制限で失敗した。必要な権限で同じ検査を再実行して成功。外部参照サイト全体の可用性、Sprint 2の方式比較、完全閉域での再現性は今回の検証対象外。
- 考察・次回: 完了条件の決定と達成済みの事実を区別して掲載した。次回はSprint 2の依頼後に手順・対象版・測定条件を具体化する。

本節反映後も再ビルドする。公開前後の表示・検索確認、公開コミットと最終検査の詳細は管理側の公開更新記録へ保存し、内部レビューやブラウザープロファイルは公開しない。
