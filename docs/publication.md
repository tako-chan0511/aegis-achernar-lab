# 公開方針と公開用コピー

研究用Wikiで閲覧している技術調査、ソースコード、検証手順、実機検証結果、考察は、公開情報に基づいて独自に作成した成果物として原則収録します。
資料が既存であることや、ログ・JSONという形式であることだけを理由に除外しません。

## 必要最小限の変更

- プロジェクトの名称をProject AEGISへ統一します。
- 原本を保持し、公開用コピーの作業者・端末の識別子、実機絶対パス、プライベートIPを役割名や変数表記へ置換します。
- スキャンJSONの第三者アドバイザリー長文説明だけは転載条件を確認できないため省略します。CVE、対象・修正バージョン、判定、深刻度、CVSS、参照URL、独自の分析は保持します。
- 技術的なログ、環境JSON、ソースコード、検証の成功・失敗、当時の制約や残課題は残します。
- キャッシュ、脆弱性DB本体、認証情報、Git履歴、内部レビューは含めません。

## 原本と公開版のハッシュ

公開用コピーは名称・識別情報の加工により原本とバイト列が異なります。
各実行フォルダーのsha256sums.txtは公開版を対象に再生成します。
過去の検証JSONにある原本のハッシュは当時の測定記録として保持し、現在の公開版のハッシュとは区別します。
現在の収録一覧とハッシュはルートのPUBLIC_FILES.jsonで管理します。

## ローカル確認

```bash
npm run docs:build
npm run docs:check
npm test
npm run docs:preview
```

プレビューURLはhttp://127.0.0.1:4173/aegis-achernar-lab/です。
所有者の承認に基づき、公開用環境だけをGitHubとGitHub Pagesへ公開します。自作コードはMIT、独自技術資料・検証データはCC BY 4.0、権利者表示はtako-chan0511です。第三者資材の既存ライセンスは維持します。

- [公開Wiki](https://tako-chan0511.github.io/aegis-achernar-lab/)
- [公開リポジトリ](https://github.com/tako-chan0511/aegis-achernar-lab)
- [ライセンスと対象範囲](../RIGHTS.md)

各Sprint完了時の公開更新は[README](../README.md#公開wikiとsprint完了時の更新)に従います。

[権利の状態・第三者通知](./third-party-notices.md)

プレビューはPython標準ライブラリでビルド済みVitePress資材を配信します。ループバック限定で、再生成後のCSS・JavaScriptもファイル一覧をキャッシュせず読み直します。研究用のデザイン・本文は変更しません。ポート指定は`npm run docs:preview -- --port 4173`です。
