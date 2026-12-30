# Sprint 4：実行計画の登録・整合性検査

記録日：2026-12-30。今回の対象は計画と生成物の整合性であり、Trivyの実機検証は行っていない。

現在は[保存済み全14実行の結果](./sprint4-report.md)と[第三者レビュー指摘](./sprint4-review-update.md)を反映し、所有者承認待ち。以下の初回登録と[期待値改訂3の採用](#expectation-adoption)は、その時点の状態として保持する。最新の判定・制約は検証報告書を参照する。

## 目的と変更範囲

ISS-11の実行前計画を既存正本の`sprint_preparations`へ追記し、対象2 IDの候補SprintとISS-11の状態を関連付けた。[計画本文・受入条件・14実行の未実行テンプレート](../testing/plans.md#sprint-4-preparation)を正本から生成し、[Sprint 4](../sprints/sprint-04.md)から参照する。計画本文をこの記録へ複製しない。

状態は**所有者実行承認待ち**。`execution_authorized=false`、`expectations_adopted=false`、実行実績0を維持する。既存2 IDの期待値改訂2・期待本文・判定・選択履歴・全実機履歴を維持し、今回の案を適用していない。固定済みの`samples/sprint4/`とfreezeはバイト列を変更しない。

仮説は、正本の準備計画へ登録すると、現在の技術判定を変えずにWikiと既存3シートExcelへ同じ条件を提示できること。確認対象はこの管理上の整合性に限定する。

## 公式資料と固定fixtureの分離

`${TMP_ROOT}/sprint4-official/`の`python.md`・`nodejs.md`を、`results/sprint4/official/trivy-0.77.0/`へ元のバイト列のまま保存した。[公式証跡manifest](../../results/sprint4/official/trivy-0.77.0/sources.json)に版固定URL・コミット・SHA-256・該当行・番号付き本文抜粋を記録した。fixture内の既存`references.json`には追記していない。

【公式資料で確認】Python本文のL7–13・L26–33・L85–89・L112–121・L130–136と、Node.js本文のL6–12・L15–21・L38–46を計画の参照箇所にした。提供本文は保存済み公式Git treeのblobと一致し、v0.77.0の保存tag記録が指すコミット`4443afacf0ed5869ea54462418ba06d9aaecdc0d`へ対応する。保存tag原本とtree抜粋も別領域へ保持した。今回、ネットワーク再取得・署名による真正性確認は実施していない。

公式Markdownは独自構文と元リポジトリ向けの相対リンクを保つため、2原本だけをWikiページ変換から除外した。配信アダプターの拡張子・配信対象は拡大せず、Wikiはmanifestの本文該当箇所・ハッシュを参照する。原本の省略・書換えはしていない。

【未検証】複合OR式の実出力、循環・条件markerの挙動、14生成物の正式Schema適合・参照整合・独立正解一致、実用可否。公式対応表や静的検査を実機成功に読み替えない。

## 手順・コマンド・確認記録

作成前の正本・既存ファイルのハッシュ・Git状態をローカル一時領域へ退避した。事前の[生成物一致とfixture確認](../../results/sprint4/plan-registration-20261230/baseline-checks.json)はともに終了コード0。計画登録後は次の整合性検査を実施した。

```bash
npm run poc:refresh
python3 -B scripts/manage_poc.py --check
python3 -B scripts/check_poc_consistency.py --built
python3 -B -m unittest tests.test_poc_management -v
python3 -B samples/sprint4/verify.py
```

`poc:refresh`は既存環境でWiki・Excelを生成し、ローカルのビルド・リンク・アンカー・証跡・Excel実セル／表示データ／HTMLの突合まで行う。管理機構の既存単体試験も整合性確認だけを目的とし、Trivy・DB・Schema機能試験は起動しない。外部リンクの可用性・実ブラウザー表示・Excelアプリでの描画互換性は今回の確認対象外。

【コード確認・整合性検査】[コマンド・日時・終了コード](../../results/sprint4/plan-registration-20261230/checks.json)と[原本保全確認](../../results/sprint4/plan-registration-20261230/preservation-check.json)を保存した。

| 検査 | 結果 |
| --- | --- |
| 初回`poc:refresh` | 終了1。ビルドとローカルリンク検査は成功したが、新規入力欄のMarkdownリンク表記とHTML可視文字の比較が不一致 |
| 修正後`poc:refresh` | 終了0。新規計画の入力欄を既存の文字列形式へ合わせた。検査の緩和・fixture変更なし |
| `manage_poc.py --check` | 終了0。50項目・48観察履歴・18生成物が一致 |
| `check_poc_consistency.py --built` | 終了0。既存3シートの実セル・Wikiデータ・HTML、旧41 ID、計画・課題・判定の整合を確認 |
| 既存管理機構の単体試験 | 終了0、37件成功。対象技術の実機試験には数えない |
| 固定fixtureの静的検査 | 終了0。7ケース・freeze・入力SHA-256が一致 |
| 原本保全 | fixtureの31ファイルを含む388保護対象ファイルのSHA-256一致。既存50項目の期待値・判定、48観察履歴、既存Sprint 2/3の準備計画を保持 |

初回失敗のstdout/stderrも保持し、修正後の成功で上書きしていない。ビルドには500 kB超のchunk警告があるが、ビルド・整合性検査は成功した。性能・描画互換性をこの結果から判断しない。今回の登録・検査記録を反映した後にも`poc:refresh`で最終突合し、固定資材と現行技術判定が変わっていないことを確認する。

## 制約・残課題

今回の計画登録・整合性成功を実行承認・期待値採用・Sprint完了・公開許可としない。次の活動は所有者による14実行と期待値改訂案の判断。承認後の適用改訂登録・実行前環境確認・新規実行証跡の保存は未実施である。追加依存導入・DB取得・Trivy実行・公開・Git add/commit/pushは行っていない。

## 所有者承認と期待値改訂3の採用（2026-12-30） {#expectation-adoption}

所有者が新期待値の採用と必須10回・探索4回の計14回の実機検証を明示承認した。`execution_authorized=true`、`expectations_adopted=true`とし、承認受領日と反映日時を分けて正本へ登録した。実機検証は研究オーナーとChatGPTが担当し、今回Codexは反映・整合性検査だけを実施する。

【所有者報告】事前確認は全件成功との報告を受領。個別の実施日時・コマンド・証跡は本依頼に未提示のため、推定で補わず、Codexによる確認済みとも記載しない。承認・事前確認成功と、14回の実機結果・Sprint完了は別の状態である。

| 対象ID | 保持する過去判定 | 新期待値と現在判定 |
| --- | --- | --- |
| TP-A-02-02-002 | 改訂2・限定合格・OBS-0043 | 改訂3採用、未検証、選択履歴なし |
| TP-A-06-03-001 | 改訂2・限定合格・OBS-0044 | 改訂3採用、未検証、選択履歴なし |

改訂2の期待値・前提・手順・過去判定・選択履歴・利用条件等を`expectation_revisions`へ退避した。既存の改訂1アーカイブと全48観察履歴を変更せず、改訂3へ旧合格を継承しない。現在の選択履歴はnullとし、改訂2の実機結果を新期待値に対する実機結果欄へ表示しない。影響する3機能の利用判断も保留へ更新し、過去の利用判断・根拠は正本に保持した。

受入条件・実行テンプレート・入力と独立正解・fixture/freeze・公式証跡は変更しない。必須10回と探索4回は分離したまま、実機結果・新規観察履歴は未登録。新期待値の本文は[正本から生成した計画](../testing/plans.md#sprint-4-preparation)と各テストIDに一元化する。

[承認・採用記録](../../results/sprint4/expectation-adoption-20261230/adoption.json)と[変更前の生成物・fixture確認](../../results/sprint4/expectation-adoption-20261230/baseline-checks.json)を保存した。検査範囲は正本・既存3シートExcel・Wiki/HTML・リンク・証跡の一致と、旧期待値・過去判定・履歴・固定資材の保全。管理機構の既存試験を実機14回の成功へ加算しない。

【コード確認・整合性検査】[コマンド・日時・終了コード](../../results/sprint4/expectation-adoption-20261230/checks.json)と[旧期待値・履歴・原本の保全確認](../../results/sprint4/expectation-adoption-20261230/preservation-check.json)を保存した。

| 検査 | 結果 |
| --- | --- |
| `npm run poc:refresh` | 終了0。正本からWiki・既存3シートExcelを再生成し、ビルド・リンク・実セル／表示データ／HTMLを突合 |
| `manage_poc.py --check` | 終了0。50項目・48観察履歴・18生成物が一致 |
| `check_poc_consistency.py --built` | 終了0。承認状態・現行期待値・判定・過去履歴を3シート／Wiki／HTMLで照合 |
| 管理機構の既存試験 | 終了0、37件成功。対象技術の実機試験には加算しない |
| fixtureの静的検査 | 終了0。7ケース・freeze・入力SHA-256が一致 |
| 保全確認 | 固定fixture31ファイルを含む424保護対象ファイルが不変。改訂1アーカイブ・改訂2の全管理項目・限定合格・全48観察履歴を保持。対象外48項目の現在値も不変 |

現在の集計は合格23・未検証27。これは対象2 IDの改訂3を未検証として数えた結果であり、改訂2の合格履歴を削除したものではない。新規実機履歴・結果は0件。実ブラウザー表示・Excelアプリでの描画互換性・外部リンク可用性の再確認は今回対象外。ビルドのchunkサイズ警告は残るが、ビルド・整合性検査は成功した。

記録反映後の最終ビルド・突合ログは管理側の`.cache/sprint4-adoption/`へ保存し、公開証跡の内容をビルド後に変更しない。Trivy実行・依存導入・DB取得・公開は行っていない。

## 保存済み全14実行の結果反映（2026-12-30） {#result-registration}

対象2 IDの期待値改訂3を変更せず、保存済み4実行群・14生成物に基づく観察OBS-0049／OBS-0050を追記した。既存48観察履歴・改訂1/2の期待値・限定合格と、固定fixture/freeze・元証跡を保持する。状態は第三者レビュー待ち、ISS-11は限定解決候補。

[保存出力と独立正解の照合](../../results/sprint4/result-registration-20261230/comparison.json)で、必須10/10合格・探索4/4完了、保存Schemaエラー0・参照不整合0を確認した。条件付き依存は両形式5部品4辺だがsys_platform式未保持。OS別完全性と任意入力の一般的完全性は残課題とし、正式Done・解決確定へ拡張しない。本文・全14件の直接証跡・保存コマンドは[正本から生成する検証報告書](./sprint4-report.md)に一元化する。

[登録記録](../../results/sprint4/result-registration-20261230/registration.json)に入力実行群・対象改訂・新観察ID・SHA-256を保存した。今回実施するのは保存証跡と正本・既存3シートExcel・Wiki/HTMLの整合性検査だけで、Trivy/Schema再実行・追加調査・環境変更・公開は行わない。[整合性検査記録](../../results/sprint4/result-registration-20261230/checks.json)は全コマンド終了0、管理機構の既存37試験成功。正本・3シート実セル・Wiki/HTML・リンク・証跡を突合した。[原本保全確認](../../results/sprint4/result-registration-20261230/preservation-check.json)で旧48履歴・改訂3期待値/受入条件・fixture31ファイル・保存実行証跡80ファイルの不変を確認。最終の記録反映後も生成・突合し、管理側.cache/sprint4-results/へログを保存する。
