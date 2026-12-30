# Sprint 4：第三者レビュー指摘反映・整合性と匿名化検査

記録日：2026-12-30。状態：**所有者承認待ち**。今回の対象は所有者が提示した第三者レビュー指摘の反映であり、追加調査・実機再検証・環境変更・公開・次Sprint着手は行わない。

## 変更内容と原本保全

[正本のSprint 4](../testing/plans.md#sprint-4-preparation)を更新し、対象2 IDの改訂3実機結果登録フラグをtrueへ修正した。現在の登録情報を`result_registration`に置き、採用時の未登録状態は`expectation_adoption_history`に保持する。現在判定の限定合格、選択履歴OBS-0049／OBS-0050、期待値本文、全50観察履歴、固定fixture/freeze、保存実行証跡は変更しない。

[検証報告書](./sprint4-report.md)へSchemaの実行時証跡の制約を追記し、[Tips・Backlog](../testing/issues.md)へTIP-10〜12とISS-13〜16を追加した。計画Aの現在評価・状態とG2を更新したが、G2の対応IDは維持し、正式達成・Sprint正式Done・ISS-11の限定解決確定は所有者未判断とする。

## Schema記録と利用条件の区別

【保存証跡で確認】全14生成物の保存Schema記録はエラー0。部品・辺・版/purl・OR式・参照の固定正解との比較結果も保持する。

【証跡の制約】実行時のvalidator版・FormatChecker登録一覧と正負対照結果、Schema参照閉包・補助コード版・環境情報が、全runで一式として保存されているわけではない。Poetry単独runはrunner本体も未保存。現在環境の確認や再実行で当時の証跡を後付けせず、既存の期待値・判定を変更しないまま制約を所有者判断へ提示する。SPDX専用異常系対照は未検証である。

複合OR式保持はnpmと隔離METADATAの固定範囲。条件式未保持はOS別完全性未確認として残す。SPDXのCONTAINSは包含関係として別記録し、DEPENDS_ONのlibrary間依存辺へ加算しない。

## Product Backlog

| ID | 内容 | 状態 |
| --- | --- | --- |
| ISS-13 | 任意入力・任意規模の一般的完全性 | Product Backlog・未着手 |
| ISS-14 | 条件付き依存のOS別依存管理 | Product Backlog・未着手 |
| ISS-15 | SPDX Schemaの異常系対照 | Product Backlog・未着手 |
| ISS-16 | 実行時証跡の自動保存・命名規則 | Product Backlog・未着手 |

各課題の対応ID・理由・優先度・開始条件・必要な承認・期待証跡は正本と生成課題一覧に一元化した。Backlog登録を追加実行や次Sprint着手の許可としない。

## 公開用出力の加工と検査範囲

研究原本はそのまま保持し、`.publication/projection.py`で公開用コピーにだけ絶対パス・旧名称の置換を適用する。`${PROJECT_ROOT}`などの役割表記を用い、版・purl・ライセンス・実測結果・判定・課題の内容を保持する。

加工後の現行ファイル参照、実行記録のoutput_sha256、チェックサム、freezeは公開用バイト列へ結び直す。実行当時の正本ハッシュや本文の研究原本ハッシュは履歴値として明示し、公開コピーの現行ハッシュと混同しない。公開版の正本からWiki原稿・表示データ・既存3シートExcelを再生成し、Excelの全XMLを展開して検査する。

今回の公開用出力は管理側の検査領域への投影であり、Allowlist同期・既存公開用チェックアウトへの反映・外部公開は行わない。公開用HTML・検索データ・配信資産の全体ビルドは公開候補の検査と分け、今回未実施とする。

## コマンド・結果・制約

作業前の[生成物一致確認](../../results/sprint4/review-registration-20261230/baseline-check.json)は終了0。原本のSHA-256とGit状態を変更前に保存した。

```bash
npm run poc:refresh
python3 -B scripts/manage_poc.py --check
python3 -B scripts/check_poc_consistency.py --built
python3 -B -m unittest tests.test_poc_management -v
python3 -B -m unittest discover -s .publication -p test_projection.py -v
```

上記は管理機構・投影と生成物の整合性確認で、TrivyやSchema機能試験は起動しない。匿名化・ハッシュ再計算の投影テストは実機14実行の合格へ加算しない。ローカルWikiのビルド・リンク・実セル/表示データ/HTMLを確認し、実ブラウザー表示・Excelアプリでの描画・外部リンク可用性は今回の対象外とする。

[コマンド・日時・終了コード](../../results/sprint4/review-registration-20261230/checks.json)、[匿名化結果](../../results/sprint4/review-registration-20261230/anonymization-check.json)、[原本保全](../../results/sprint4/review-registration-20261230/preservation-check.json)を保存した。

| 検査 | 結果 |
| --- | --- |
| 正本からの生成・Wikiビルド・リンク・全3シート実セル／表示データ／HTMLの突合 | 全コマンド終了0 |
| 管理機構の既存試験 | 37件成功 |
| 公開用投影の試験 | 11件成功 |
| 隔離した公開用出力の匿名化・参照ハッシュ・3シート整合 | 391ファイル、検出事項0、成功 |
| 原本保全 | 全50観察履歴・対象2 IDの期待値改訂3と限定合格、fixture31ファイル・実行証跡80ファイルを含む512保護対象ファイルが不変 |

初回の投影テストは、旧移行観察にもexpected_snapshotが必須であるというテスト側の仮定で終了1となった。任意フィールドの有無も保持して比較するよう修正し、技術結果・原本を変更せず11件成功。[初回失敗記録](../../results/sprint4/review-registration-20261230/projection-tests-initial.json)も保持する。

記録反映後の最終生成・突合・投影結果は管理側.cache/sprint4-third-party-review/へ保存する。ビルドのchunkサイズ警告は残るが整合性検査は成功。公開用サイト全体ビルド・実ブラウザー表示・検索/配信資産の検査・外部公開は今回の結果へ含めない。
