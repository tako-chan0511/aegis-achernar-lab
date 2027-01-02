# Sprint 2：実機検証結果・DRIVE分析

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

| 項目 | 実行状況 |
| --- | --- |
| Sprint Goal | Trivy 0.77.0と版固定した公式Schemaを用い、同じ自作・既存入力に対するCycloneDX 1.7／SPDX 2.3の構造適合、部品・依存辺・ライセンス表現の保持・欠落と入力条件の差を、証跡に基づいて説明できる状態にする。 |
| 状態 | Done（所有者承認済み） |
| 入力固定 | path：samples/sprint2/freeze-v2.json<br>sha256：934f87d424e556abc68292f59ee9982e079211f69a2f146db477b20560cc8479<br>frozen_at：2026-12-28T03:49:41.218411+00:00 |
| Goal評価 | status：達成<br>reason：版固定の正式Schemaと全正負対照、SPDX生成・形式比較、固定グラフ3部品2辺、既知3licenseと欠落1件を確認。対象3 IDは改訂2で限定合格。回帰45件、3シートExcel・Wiki・HTMLの整合、PC/モバイル表示と実ダウンロードを確認し、承認済み受入条件を満たした。<br>owner_decision：所有者が受入基準の充足に基づきSprint Goal達成を承認。Sprint 2はDone。Achernar全体の完了判断とは別。 |

## 5観点と3つの個別テスト

| 観点 | 対応ID | 優先度 | 観点評価 | 実機結果・制約 |
| --- | --- | --- | --- | --- |
| CycloneDXの正式Schema適合 | TP-A-02-03-001 | P0 | 確認済み（限定条件） | 専用venvの承認済み固定6依存とpip check成功。5種類のformat登録、正常1・異常5のSchema対照、各formatの正常／異常対照が全成功。保存CDX3件・SPDX2件の正式Schemaエラー0。初回と同一freeze・期待値改訂2、Trivy生成の再実行なし。 |
| SPDX形式のSBOM生成 | TP-A-06-03-001 | P0 | 確認済み（限定条件） | SPDX-2.3、CC0-1.0、2入力のCLI0、SPDX Schemaエラー0、参照不整合0。 |
| CycloneDXとSPDXの比較 | TP-A-06-03-001 | P1 | 確認済み（限定条件） | 同一入力の両形式でname/version/purl・依存辺・licenseが正解と一致。宣言／結論license、生値・欠落・ラッパーを分離。 |
| 推移的依存関係の検出 | TP-A-02-02-002 | P1 | 確認済み（限定条件） | Poetry固定グラフの3library・alpha→beta→gammaの2辺が両形式で一致。依存解決器そのものの検証ではない。 |
| ライセンス情報の取得 | TP-A-02-02-002 | P1 | 確認済み（限定条件） | 隔離metadataの既知3license一致、未知1件は空欄/NOASSERTION。Poetry lock単独からのlicense取得は非対応条件として分離。 |

| テストID | 現在判定 | 適用期待値改訂 | 判定根拠・利用条件 |
| --- | --- | --- | --- |
| TP-A-02-02-002 | 合格 | 3 | 改訂3・OBS-0049：固定必須5ケースの部品・library間辺の欠落/余分0、版/purl一致。npm-prod=5/4、npm-dev=6/4、Poetry=5/4、requirements-direct=2/0、全5pin＋METADATA=5/0。npmと隔離METADATAではDのMIT OR Apache-2.0を保持し、Eの欠落、Poetry公式非対応、requirementsの入力不足を区別。 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 合格は固定した必須10回の条件に限り、探索の条件式欠落・OS別完全性は合格範囲外。 条件付き利用可（固定必須5ケース・改訂3）。部品/辺・版/purl・既知license/OR式の確認範囲に限定。条件式が保持されずOS別依存管理には利用未判断。一般的完全性も未確認。 |
| TP-A-02-03-001 | 合格 | 2 | 改訂2・OBS-0045：専用venvの承認済み固定6依存とpip check成功。5種類のformat登録、正常1・異常5のSchema対照、各formatの正常／異常対照が全成功。保存CDX3件・SPDX2件の正式Schemaエラー0。初回と同一freeze・期待値改訂2、Trivy生成の再実行なし。 条件付き利用可。固定CycloneDX 1.7 Schema閉包とDraft7Validator/FormatChecker、承認済み専用venvの範囲で正式適合を確認。Schema適合は部品・依存・licenseの一般的な完全性を保証しない。 |
| TP-A-06-03-001 | 合格 | 3 | 改訂3・OBS-0050：CDX 1.7／SPDX 2.3のネイティブ14出力は保存Schemaエラー0・参照不整合0。必須10出力を各expected.jsonへ個別照合し、部品・辺の欠落/余分0、版/purl一致、取得対象licenseとOR式保持を確認。SPDX declared/concluded、CDX expression、root/file関係を分離。 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 合格は固定した必須10回の条件に限り、探索の条件式欠落・OS別完全性は合格範囲外。 条件付き利用可（固定必須5ケース・改訂3）。部品/辺・版/purl・既知license/OR式の確認範囲に限定。条件式が保持されずOS別依存管理には利用未判断。一般的完全性も未確認。 |

## 所有者承認・Sprint 2 Done

所有者は報告された受入基準の充足に基づきSprint Goalの達成を承認しました。Sprint 2を正式にDoneとします。承認の登録日時は2026-12-28T06:15:24.523798+00:00です。対象3 IDの改訂2・固定対象版と自作入力の範囲での限定合格を維持し、任意入力の完全性や物理遮断を達成済みへ変更しません。Achernar全体の完了を意味しません。

## Sprint Retrospective

### 成果

- 版固定公式Schema・独立正解・正常／異常対照を実行前に固定し、構造適合と網羅性を分離できた。
- Trivyを再生成せず、固定6依存の隔離導入によって保存出力の厳密format再検証を完了。
- 初回失敗から再検証成功までの履歴と限定利用条件を同じ正本からExcel・Wikiへ反映。

### 課題

- Schema検証器のformat補助依存不足により初回未達。
- 手書きグラフ・少数のライセンス対照の結果を任意入力へ一般化できない。
- 既存の試験fixtureが新規履歴・状態追加を想定せず、検査側の修正が必要だった。

### 改善

- 次回は実行前ゲートでSchema閉包・必須format・依存整合と対照検査を確認する。
- 入力規模・欠落・循環・複数ライセンス等の正解付きケースを、別途計画レビューして拡張する。
- 公開用の入力freeze・証跡ハッシュは匿名化後のバイト列へ照合し、原本と公開コピーを区別する。

## Product Backlogと当時の次Sprint案（履歴・未採用）

以下の提案はSprint 2終了時の参考案。現行Sprint 3には採用せず、実際のSprint 3はG4・ISS-03として8ケースを実測済み・所有者承認済み（限定達成）。参考案は将来候補の履歴として保全し、次Sprintには着手しない。

<details><summary>Sprint 2終了時の提案原文（履歴として保持）</summary>

ISS-11に任意入力の完全性、既存ISS-04に物理遮断と通信観測をProduct Backlogとして登録しました。双方とも未着手で、開始条件・必要な承認・期待証跡を[既存の課題一覧](../testing/issues.md)へ正本から反映します。

次Sprintの案は「入力多様性に対する依存関係・ライセンス網羅性の評価」です。候補IDはTP-A-02-02-002、TP-A-06-03-001、対象BacklogはISS-11。まず入力種・規模・正解・採点規則・許容差をレビューします。具体的な閾値は未決定です。物理遮断は別の計画・設定変更承認が必要です。

計画案の提示のみで、実行・入力作成・追加導入・DB更新には着手しません。所有者のレビューと明示実行指示を待ちます。

</details>

## 再検証：固定6依存・pip check・正式Schema

専用venvの承認済み固定6依存とpip check成功。5種類のformat登録、正常1・異常5のSchema対照、各formatの正常／異常対照が全成功。保存CDX3件・SPDX2件の正式Schemaエラー0。初回と同一freeze・期待値改訂2、Trivy生成の再実行なし。

```bash
python3 -m venv --without-pip .cache/sprint2-execution/schema-venv
python3 -m pip --python .cache/sprint2-execution/schema-venv/bin/python install --no-index --find-links .cache/sprint2-execution/wheels --require-hashes --no-deps -r results/sprint2/S2-20261228-02-schema/approved-requirements.txt
python3 -m pip --python .cache/sprint2-execution/schema-venv/bin/python check
.cache/sprint2-execution/schema-venv/bin/python -B scripts/recheck_sprint2_schema.py
```

[全導入コマンド・終了コード](../../results/sprint2/S2-20261228-02-schema/installation.json)、[使用版・実行日時・入力ハッシュ](../../results/sprint2/S2-20261228-02-schema/execution.json)、[対照と生成物のSchema結果](../../results/sprint2/S2-20261228-02-schema/schema-validation.json)、[formatエラー内容](../../results/sprint2/S2-20261228-02-schema/format-error-details.json)を保存しました。venvには承認された6件だけが存在します。既存Python環境は変更していません。初回失敗のOBS-0042と今回成功のOBS-0045を同一IDへ追記し、期待値・正解を変えていません。

最終確認：回帰45件成功、全50項目・3シート実セル・Wikiデータ・HTML一致。ホーム・計画A・報告PC/モバイルの最新表示、検索・遷移・Excel実ダウンロードを確認しました。指定6依存以外は導入していません。既存開発環境の依存版は不変で、新規format補助2件は専用venvだけに存在します。Sprint Goalは受入条件に基づき技術的達成、所有者の最終判断待ちです。

## 初回記録：目的・仮説・事前固定

以下は初回実行時点の記録です。依存不足の現在の解消結果は冒頭の再検証記録を参照してください。

所有者がSprint 2計画と実機開始を承認した後、初回実行前に受入条件を改訂2として適用しました。改訂1の期待値・旧41観察・既存原本証跡は保持します。仮説は、同じ固定入力を使うと2形式で既知部品・依存辺・licenseを照合でき、Schema適合と内容の網羅性を独立に評価できることです。

[入力freeze v2](../../samples/sprint2/freeze-v2.json)と[独立正解](../../samples/sprint2/oracle.json)を実行前に固定しました。初版freezeも保持しています。v2は実行前にSchema本文へ照らしてIRI対照の予期エラー位置・キーワードを訂正したもので、入力・技術の期待条件を実行結果に合わせた変更ではありません。ロックは手書きの読取fixtureで、Poetryによる解決結果・実在パッケージの構成ではありません。

## 初回記録：実行手順・コマンド・来歴

以下は初回実行時点の記録です。依存不足の現在の解消結果は冒頭の再検証記録を参照してください。

実行日時：2026-12-28T03:58:30.030763+00:00 ～ 2026-12-28T03:58:33.366097+00:00。WSL2 Ubuntu 24.04.3、Python 3.12.3、Trivy 0.77.0。

```bash
python3 -B -m unittest discover -s tests -p test_sprint2.py -v
python3 -B scripts/run_sprint2.py --run-id S2-20261228-01
```

初回runner終了コードは1。Trivy CLIの4工程はすべて0ですが、厳密formatプロファイル未達のため全体は成功にしません。[実引数・子プロセス環境上書き・日時・終了コード](../../results/sprint2/S2-20261228-01/execution.json)、[実行時ソース](../../results/sprint2/S2-20261228-01/runner-source.py)、[成果物SHA-256](../../results/sprint2/S2-20261228-01/checksums.json)を保存しました。実行時ソースと後続の比較器強化は版を区別します。

licenseスキャナー、独立キャッシュ、offline/skip DB/version/telemetry指定を使用し、脆弱性DBは使用・更新していません。物理的な通信遮断・パケット観測は実施していません。

## 初回記録：V：実機で確認した事実

以下は初回実行時点の記録です。依存不足の現在の解消結果は冒頭の再検証記録を参照してください。

[独立正解との比較](../../results/sprint2/S2-20261228-01/comparison.json)は2入力×2形式の4件すべて差分0です。I-LOCKは3library・2辺、I-LICENSEは4library・既知license3件・欠落1件です。CycloneDX 1.7とSPDX 2.3を実出力の宣言で確認しました。SPDXのlicenseDeclaredとlicenseConcludedは生値を別々に保存し、欠落は双方NOASSERTIONでした。CDX欠落はlicenseの空状態です。

[Schema・対照](../../results/sprint2/S2-20261228-01/schema-validation.json)ではSPDX 2入力の正式Schemaにエラー0、ID参照不整合0。保存CDXと新規CDXにも構造上のエラーは出ませんでした。ただし不正timestamp・IRIが拒否されなかったので、CDXの正式適合は確認済みと記載しません。

## 初回記録：E：差異・原因分析と改善・再検証条件

以下は初回実行時点の記録です。依存不足の現在の解消結果は冒頭の再検証記録を参照してください。

初回環境のjsonschema 4.10.3にはdate-time・uri・iri-referenceの補助ライブラリがなく、FormatCheckerの当該検査が未登録でした。これは検証器の環境起因であり、Trivy出力のSchema違反という観測ではありません。

DRIVEのDで形式比較の範囲を固定し、Iで記録と比較を自動化、VでCLIと正負対照の結果を保存、Eで構造検査成功と厳密検証不足を分けました。Rとして6依存を専用venvへ固定版で導入する案を提示し承認待ちです。導入後は期待値・oracleを変更せず、別run IDで同じ入力を再検証し、初回の環境失敗を保持します。現時点で依存導入・厳密検証の改善実行は行っていません。TIP-04/05とISS-01へ利用条件・未達条件を反映しました。

## 初回記録：比較器の強化と保存rawの再照合

以下は初回実行時点の記録です。依存不足の現在の解消結果は冒頭の再検証記録を参照してください。

CLI実行後のコード確認で、primaryPackagePurpose=LIBRARYなのにpurlを欠くSPDXノードや未分類ノードも隠さず扱い、既知license部品の欠落をlicense観点にも反映するよう比較器を強化しました。固定入力への未収録ファイル・シンボリックリンクの追加も拒否します。単体試験でこれらの境界を確認した後、[保存raw 4件を再照合](../../results/sprint2/S2-20261228-01-comparison-audit/comparison-audit.json)し差分0を確認しました。これはTrivy CLIの再実行でも、厳密Schemaの改善再検証でもありません。[再照合時ソース](../../results/sprint2/S2-20261228-01-comparison-audit/comparison-source.py)と初回実行時ソースの版を区別し、初回のraw・実行記録・判定は上書きしていません。

## 初回記録：追加依存の事前承認

以下は初回実行時点の記録です。依存不足の現在の解消結果は冒頭の再検証記録を参照してください。

依存候補はjsonschema 4.10.3（Draft7検証）、attrs 23.2.0とpyrsistent 0.20.0（その依存）、six 1.16.0（日時補助の依存）、rfc3339-validator 0.1.4（date-time）、rfc3987 1.3.8（URI/IRI）です。前4件は既存環境と同版で、後2件が不足機能を補います。専用venvのみへ導入する案を提示済みですが未承認・未導入です。

[jsonschema 4.10.3公式文書](https://python-jsonschema.readthedocs.io/en/v4.10.3/validate/)、[rfc3339-validator 0.1.4](https://pypi.org/project/rfc3339-validator/0.1.4/)、[rfc3987 1.3.8](https://pypi.org/project/rfc3987/1.3.8/)を2026-12-28に確認しました。実際の導入は所有者承認後に限ります。

## 初回記録：利用条件・確認できなかったこと

以下は初回実行時点の記録です。依存不足の現在の解消結果は冒頭の再検証記録を参照してください。

利用条件はTrivy 0.77.0、自作の固定Poetryグラフ、または同版requirementsと隔離した一致METADATAです。Poetry lock単独のlicense検出非対応と、requirementsから未記載の推移依存を推論しない条件は版固定公式資料に従います。[Trivy Python対応](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/coverage/language/python.md)／[SBOM生成](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/supply-chain/sbom.md)／[licenseスキャナー](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/scanner/license.md)を参照してください。

未確認はCDX厳密Schema適合、任意規模の完全性・依存解決器の精度、全ライセンス式の意味・法的評価、実体の導入、相互変換ツール、物理遮断、性能・リソース測定です。ハッシュは完全性の確認で、電子署名による真正性の検証ではありません。

## 初回記録：管理反映・Sprint Goal・残課題

以下は初回実行時点の記録です。依存不足の現在の解消結果は冒頭の再検証記録を参照してください。

唯一の管理正本はmanagement/poc/achernar.jsonです。既存50項目のIDを維持し、対象3件の改訂2と実行履歴を追加しました。Wiki・正式Excel3シートは正本から自動生成します。単体試験の合格数は技術評価50項目へ加算しません。

個別2件の合格だけでSprint Goalを達成としません。厳密Schemaの受入条件が未達のためSprint 2は未完了です。次の作業は依存導入の承認、専用venv導入、全正負対照・同一入力での厳密Schema再検証です。AchernarのG1〜G6、署名による真正性、計画横断E2E等の既存候補は今回の結果から完了へ変更しません。

