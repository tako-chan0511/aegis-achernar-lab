# Sprint 4：実機検証結果・DRIVE分析

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

| 項目 | 実行状況 |
| --- | --- |
| Sprint Goal | 固定した必須5ケースで部品・辺・版・purl・licenseの保持／欠落と入力方式の制約をCDX/SPDXへ各々照合し、探索2ケースの循環・条件付き依存の観察結果を必須合否と分離して説明できる状態にする。 |
| 状態 | Done（所有者承認済み・限定達成） |
| 入力固定 | path：samples/sprint4/freeze.json<br>sha256：85a15e012c1d0957d89c3f8fdb8142824c9a619868b830a20bb32aef40593da0<br>frozen_at：2026-12-30T04:53:19.897936+00:00 |
| Goal評価 | status：達成<br>reason：必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 固定条件の技術的結果を反映した段階で、第三者レビュー指摘反映済み・所有者承認待ち。 所有者が固定範囲の達成と正式Doneを承認。<br>owner_decision：Sprint 4正式Done・ISS-11限定解決・既存限定条件/残課題を保持した公開を所有者が明示承認。 |

## 5観点と2つの個別テスト

| 観点 | 対応ID | 優先度 | 観点評価 | 実機結果・制約 |
| --- | --- | --- | --- | --- |
| 必須5ケース：部品・依存辺・版・purlの完全性 | TP-A-02-02-002 | P0 | 確認済み（固定必須条件） | 必須10件の部品/辺の欠落・余分0、版/purl一致。Poetry5/4、npm-prod5/4、npm-dev6/4、requirements-direct2/0、全5pin＋METADATA5/0。root/file関係は別記録。 |
| 必須5ケース：licenseの複合OR式・欠落・公式非対応の区別 | TP-A-02-02-002 | P0 | 確認済み（固定入力・取得対応範囲） | npmとrequirements＋隔離METADATAでDのMIT OR Apache-2.0をCDX expression／SPDX declared・concludedへ保持。Eの欠落、Poetry公式非対応、requirements直接のみの入力不足を区別。 |
| 必須5＋探索2ケース：正式Schema・参照整合・CDX/SPDXの独立比較 | TP-A-06-03-001 | P0 | 保存記録で確認（実行時証跡に制約） | 保存Schemaエラー0・参照不整合0、CDX1.7/SPDX2.3。必須10件を独立正解へ個別照合。今回Schema再検証なし。 実行時validator/format/参照閉包・補助コード版の一式保存は不足し、全面的な厳密適合の保証とはしない。SPDX専用異常系対照も未検証。 |
| 探索：循環依存の停止・部品重複・辺保持 | TP-A-02-02-002 | P2 | 探索完了・固定循環構造一致 | 両形式5部品5辺、A→C→D→Aの循環辺保持。CLI0、重複/無限展開なし。必須合否とは別集計。 |
| 探索：条件付き依存と対象環境別の意味 | TP-A-02-02-002 | P2 | 探索完了・OS別完全性未確認 | 両形式5部品4辺はraw lockと一致するがsys_platform条件式未保持。linux/win32別の依存完全性は未確認。必須合否とは別集計。 |

| テストID | 現在判定 | 適用期待値改訂 | 判定根拠・利用条件 |
| --- | --- | --- | --- |
| TP-A-02-02-002 | 合格 | 3 | 改訂3・OBS-0049：固定必須5ケースの部品・library間辺の欠落/余分0、版/purl一致。npm-prod=5/4、npm-dev=6/4、Poetry=5/4、requirements-direct=2/0、全5pin＋METADATA=5/0。npmと隔離METADATAではDのMIT OR Apache-2.0を保持し、Eの欠落、Poetry公式非対応、requirementsの入力不足を区別。 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 合格は固定した必須10回の条件に限り、探索の条件式欠落・OS別完全性は合格範囲外。 条件付き利用可（固定必須5ケース・改訂3）。部品/辺・版/purl・既知license/OR式の確認範囲に限定。条件式が保持されずOS別依存管理には利用未判断。一般的完全性も未確認。 |
| TP-A-06-03-001 | 合格 | 3 | 改訂3・OBS-0050：CDX 1.7／SPDX 2.3のネイティブ14出力は保存Schemaエラー0・参照不整合0。必須10出力を各expected.jsonへ個別照合し、部品・辺の欠落/余分0、版/purl一致、取得対象licenseとOR式保持を確認。SPDX declared/concluded、CDX expression、root/file関係を分離。 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 合格は固定した必須10回の条件に限り、探索の条件式欠落・OS別完全性は合格範囲外。 条件付き利用可（固定必須5ケース・改訂3）。部品/辺・版/purl・既知license/OR式の確認範囲に限定。条件式が保持されずOS別依存管理には利用未判断。一般的完全性も未確認。 |

## 目的・結果の適用範囲とレビュー状態

【実機で確認（保存証跡）】必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。

自作固定7ケース・Trivy 0.77.0・期待値改訂3の必須条件に限定。任意入力・任意規模の一般的完全性とOS別依存管理は未確認。第三者レビュー指摘反映済み・所有者承認待ちで、正式Done・ISS-11解決確定・公開の判断は行わない。

【今回の作業】保存証跡・独立正解・SHA-256の整合確認と管理資料への反映だけ。Trivy/Schemaの再実行、追加調査、環境変更、公開は行わない。

[全14件の比較・JSONフィールド・ポインター](../../results/sprint4/result-registration-20261230/comparison.json)

## 必須：Poetry：期待結果・実測・直接証跡

【実機で確認（保存証跡）】両形式5部品4辺。部品/辺の欠落・余分0、版/purl一致、参照不整合0。

Poetryのlicense取得は公式非対応。既知licenseの未取得と、独立正解Eの元情報欠落を別軸で記録。

| 形式 | 実行記録・JSONポインター | 生JSON | 保存Schema記録 | CLI/Schema/参照 | 判定範囲 |
| --- | --- | --- | --- | --- | --- |
| cyclonedx | [実行記録](../../results/sprint4/S4-20261230T055013186242Z-poetry/execution.json) /0 | [生成物](../../results/sprint4/S4-20261230T055013186242Z-poetry/poetry.cdx.json) | [Schema](../../results/sprint4/S4-20261230T055013186242Z-poetry/schema-validation.json) /0 | 0 / 0 / 0 | 合格（必須・固定条件） |
| spdx-json | [実行記録](../../results/sprint4/S4-20261230T055013186242Z-poetry/execution.json) /1 | [生成物](../../results/sprint4/S4-20261230T055013186242Z-poetry/poetry.spdx.json) | [Schema](../../results/sprint4/S4-20261230T055013186242Z-poetry/schema-validation.json) /1 | 0 / 0 / 0 | 合格（必須・固定条件） |

終了コード0と期待結果の達成は別に照合済み。library間の辺とCDX wrapper依存／SPDX CONTAINS・DESCRIBESを別記録。直接依存の対象集合はCDXのfile-wrapper dependsOn、SPDXのfile-wrapper CONTAINSから入力と照合し、CONTAINSをlibrary間依存辺へ置き換えていない。

保存コマンド（cyclonedx、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T055013186242Z-poetry --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T055013186242Z-poetry/poetry.cdx.json samples/sprint4/poetry/input
```

実行日時：2026-12-30T05:50:13.653165+00:00 ～ 2026-12-30T05:50:13.768271+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`2410c1f777cdb43f33511f8316fff8484078f84792eae1932b758c52c209a25b`。

保存コマンド（spdx-json、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T055013186242Z-poetry --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T055013186242Z-poetry/poetry.spdx.json samples/sprint4/poetry/input
```

実行日時：2026-12-30T05:50:13.778072+00:00 ～ 2026-12-30T05:50:13.894371+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`eef5d9ecb6f8dc25e30551caa48a9037ab13c000ab4ea249592769c09d560bfe`。



## 必須：npm開発依存除外：期待結果・実測・直接証跡

【実機で確認（保存証跡）】両形式5部品4辺。部品/辺の欠落・余分0、版/purl一致、参照不整合0。

DのOR式をCDX expressionとSPDX declared/concludedで保持。EはCDX空欄／SPDX NOASSERTIONとして欠落と区別。

| 形式 | 実行記録・JSONポインター | 生JSON | 保存Schema記録 | CLI/Schema/参照 | 判定範囲 |
| --- | --- | --- | --- | --- | --- |
| cyclonedx | [実行記録](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/execution.json) /0 | [生成物](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/npm-prod/npm-prod.cdx.json) | [Schema](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/schema-validation.json) /0 | 0 / 0 / 0 | 合格（必須・固定条件） |
| spdx-json | [実行記録](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/execution.json) /1 | [生成物](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/npm-prod/npm-prod.spdx.json) | [Schema](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/schema-validation.json) /1 | 0 / 0 / 0 | 合格（必須・固定条件） |

終了コード0と期待結果の達成は別に照合済み。library間の辺とCDX wrapper依存／SPDX CONTAINS・DESCRIBESを別記録。直接依存の対象集合はCDXのfile-wrapper dependsOn、SPDXのfile-wrapper CONTAINSから入力と照合し、CONTAINSをlibrary間依存辺へ置き換えていない。

保存コマンド（cyclonedx、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T060448511987Z-npm-prod --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T060448511987Z-npm-prod/npm-prod/npm-prod.cdx.json samples/sprint4/npm-prod/input
```

実行日時：2026-12-30T06:04:48.667280+00:00 ～ 2026-12-30T06:04:48.782737+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`50966d0d2f550bc11eb8c9a0c4228fdd653bbc76840d6c03f9527477a26dace7`。

保存コマンド（spdx-json、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T060448511987Z-npm-prod --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T060448511987Z-npm-prod/npm-prod/npm-prod.spdx.json samples/sprint4/npm-prod/input
```

実行日時：2026-12-30T06:04:48.787888+00:00 ～ 2026-12-30T06:04:48.903854+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`28c8e5772870d46fa0516776a8d69f143b5ed142d3e2322b1fa171b24913a586`。



## 必須：npm開発依存追加：期待結果・実測・直接証跡

【実機で確認（保存証跡）】両形式6部品4辺。部品/辺の欠落・余分0、版/purl一致、参照不整合0。

DのOR式をCDX expressionとSPDX declared/concludedで保持。EはCDX空欄／SPDX NOASSERTIONとして欠落と区別。 Fは1.0.0/MIT、root開発依存のみ。

| 形式 | 実行記録・JSONポインター | 生JSON | 保存Schema記録 | CLI/Schema/参照 | 判定範囲 |
| --- | --- | --- | --- | --- | --- |
| cyclonedx | [実行記録](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/execution.json) /2 | [生成物](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/npm-dev/npm-dev.cdx.json) | [Schema](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/schema-validation.json) /2 | 0 / 0 / 0 | 合格（必須・固定条件） |
| spdx-json | [実行記録](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/execution.json) /3 | [生成物](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/npm-dev/npm-dev.spdx.json) | [Schema](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/schema-validation.json) /3 | 0 / 0 / 0 | 合格（必須・固定条件） |

終了コード0と期待結果の達成は別に照合済み。library間の辺とCDX wrapper依存／SPDX CONTAINS・DESCRIBESを別記録。直接依存の対象集合はCDXのfile-wrapper dependsOn、SPDXのfile-wrapper CONTAINSから入力と照合し、CONTAINSをlibrary間依存辺へ置き換えていない。

保存コマンド（cyclonedx、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T060448511987Z-npm-prod --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --include-dev-deps --format cyclonedx --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T060448511987Z-npm-prod/npm-dev/npm-dev.cdx.json samples/sprint4/npm-dev/input
```

実行日時：2026-12-30T06:04:48.906920+00:00 ～ 2026-12-30T06:04:49.022780+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`132f5b19bc3cd917cc3ece9c3853808c60bc730feffae769caea7300e25f70a4`。

保存コマンド（spdx-json、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T060448511987Z-npm-prod --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --include-dev-deps --format spdx-json --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T060448511987Z-npm-prod/npm-dev/npm-dev.spdx.json samples/sprint4/npm-dev/input
```

実行日時：2026-12-30T06:04:49.028223+00:00 ～ 2026-12-30T06:04:49.143638+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`4fa760f0b796d39161a649db10d01081271f2a0d19626997cc5bd919b01e8bad`。



## 必須：requirements直接依存のみ：期待結果・実測・直接証跡

【実機で確認（保存証跡）】両形式2部品0辺。部品/辺の欠落・余分0、版/purl一致、参照不整合0。

METADATAなしのA/Bはlicense入力不足。C/D/Eと4辺は未記載情報であり、推移依存の完全性達成とはしない。

pin全体を直接依存の正解と見なさない。METADATA付きでもlibrary間の依存辺は0で、モデル4辺の復元を確認したことにはならない。VIRTUAL_ENVは保存argv/環境記録の子プロセス設定を参照。

| 形式 | 実行記録・JSONポインター | 生JSON | 保存Schema記録 | CLI/Schema/参照 | 判定範囲 |
| --- | --- | --- | --- | --- | --- |
| cyclonedx | [実行記録](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/execution.json) /0 | [生成物](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/requirements-direct/requirements-direct.cdx.json) | [Schema](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/schema-validation.json) /0 | 0 / 0 / 0 | 合格（必須・固定条件） |
| spdx-json | [実行記録](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/execution.json) /1 | [生成物](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/requirements-direct/requirements-direct.spdx.json) | [Schema](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/schema-validation.json) /1 | 0 / 0 / 0 | 合格（必須・固定条件） |

終了コード0と期待結果の達成は別に照合済み。library間の辺とCDX wrapper依存／SPDX CONTAINS・DESCRIBESを別記録。直接依存の対象集合はCDXのfile-wrapper dependsOn、SPDXのfile-wrapper CONTAINSから入力と照合し、CONTAINSをlibrary間依存辺へ置き換えていない。

保存コマンド（cyclonedx、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T061127637407Z-requirements-direct --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T061127637407Z-requirements-direct/requirements-direct/requirements-direct.cdx.json samples/sprint4/requirements-direct/input
```

実行日時：2026-12-30T06:11:27.748344+00:00 ～ 2026-12-30T06:11:27.864146+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`57b7ecdafc7e0c6efa4b10cccf3080033fd985c31ba55e4a763425aefe00157d`。

保存コマンド（spdx-json、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T061127637407Z-requirements-direct --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T061127637407Z-requirements-direct/requirements-direct/requirements-direct.spdx.json samples/sprint4/requirements-direct/input
```

実行日時：2026-12-30T06:11:27.868018+00:00 ～ 2026-12-30T06:11:27.983681+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`6d85cc84269b1df7c67523e1fecd073a25ecdf5211a9f4ec91ffa4280ce7e9ca`。



## 必須：全5pin＋隔離METADATA：期待結果・実測・直接証跡

【実機で確認（保存証跡）】両形式5部品0辺。部品/辺の欠落・余分0、版/purl一致、参照不整合0。

DのOR式をCDX expressionとSPDX declared/concludedで保持。EはCDX空欄／SPDX NOASSERTIONとして欠落と区別。

pin全体を直接依存の正解と見なさない。METADATA付きでもlibrary間の依存辺は0で、モデル4辺の復元を確認したことにはならない。VIRTUAL_ENVは保存argv/環境記録の子プロセス設定を参照。

| 形式 | 実行記録・JSONポインター | 生JSON | 保存Schema記録 | CLI/Schema/参照 | 判定範囲 |
| --- | --- | --- | --- | --- | --- |
| cyclonedx | [実行記録](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/execution.json) /2 | [生成物](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/requirements-metadata/requirements-metadata.cdx.json) | [Schema](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/schema-validation.json) /2 | 0 / 0 / 0 | 合格（必須・固定条件） |
| spdx-json | [実行記録](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/execution.json) /3 | [生成物](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/requirements-metadata/requirements-metadata.spdx.json) | [Schema](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/schema-validation.json) /3 | 0 / 0 / 0 | 合格（必須・固定条件） |

終了コード0と期待結果の達成は別に照合済み。library間の辺とCDX wrapper依存／SPDX CONTAINS・DESCRIBESを別記録。直接依存の対象集合はCDXのfile-wrapper dependsOn、SPDXのfile-wrapper CONTAINSから入力と照合し、CONTAINSをlibrary間依存辺へ置き換えていない。

保存コマンド（cyclonedx、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T061127637407Z-requirements-direct --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T061127637407Z-requirements-direct/requirements-metadata/requirements-metadata.cdx.json samples/sprint4/requirements-metadata/input
```

実行日時：2026-12-30T06:11:27.986146+00:00 ～ 2026-12-30T06:11:28.102086+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`7820a1e238d8543ab9cc5d4710a8e2561e789ba5da9efb1ad0863f786a92dcc8`。

保存コマンド（spdx-json、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T061127637407Z-requirements-direct --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T061127637407Z-requirements-direct/requirements-metadata/requirements-metadata.spdx.json samples/sprint4/requirements-metadata/input
```

実行日時：2026-12-30T06:11:28.106504+00:00 ～ 2026-12-30T06:11:28.222450+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`253562cd213de97f3788216dc8e757ddc660804d5448f2533c1b30f8aa22af0b`。



## 探索：循環依存：期待結果・実測・直接証跡

【実機で確認（保存証跡）】両形式5部品5辺。部品/辺の欠落・余分0、版/purl一致、参照不整合0。

Poetryのlicense取得は公式非対応。既知licenseの未取得と、独立正解Eの元情報欠落を別軸で記録。

A→C→D→Aの循環を5部品5辺として列挙。両CLI0でタイムアウトなし。探索2回の完了であり、必須10回の分母へ加算しない。

| 形式 | 実行記録・JSONポインター | 生JSON | 保存Schema記録 | CLI/Schema/参照 | 判定範囲 |
| --- | --- | --- | --- | --- | --- |
| cyclonedx | [実行記録](../../results/sprint4/S4-20261230T061503666766Z-cycle/execution.json) /0 | [生成物](../../results/sprint4/S4-20261230T061503666766Z-cycle/cycle/cycle.cdx.json) | [Schema](../../results/sprint4/S4-20261230T061503666766Z-cycle/schema-validation.json) /0 | 0 / 0 / 0 | 探索完了・循環構造一致 |
| spdx-json | [実行記録](../../results/sprint4/S4-20261230T061503666766Z-cycle/execution.json) /1 | [生成物](../../results/sprint4/S4-20261230T061503666766Z-cycle/cycle/cycle.spdx.json) | [Schema](../../results/sprint4/S4-20261230T061503666766Z-cycle/schema-validation.json) /1 | 0 / 0 / 0 | 探索完了・循環構造一致 |

終了コード0と期待結果の達成は別に照合済み。library間の辺とCDX wrapper依存／SPDX CONTAINS・DESCRIBESを別記録。直接依存の対象集合はCDXのfile-wrapper dependsOn、SPDXのfile-wrapper CONTAINSから入力と照合し、CONTAINSをlibrary間依存辺へ置き換えていない。

保存コマンド（cyclonedx、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T061503666766Z-cycle --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T061503666766Z-cycle/cycle/cycle.cdx.json samples/sprint4/cycle/input
```

実行日時：2026-12-30T06:15:03.760301+00:00 ～ 2026-12-30T06:15:03.875952+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`0081fd30283cfd182cb936ea1a18fa1e1b56bf7d38ecc16c6ba8ac48b5ec8239`。

保存コマンド（spdx-json、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T061503666766Z-cycle --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T061503666766Z-cycle/cycle/cycle.spdx.json samples/sprint4/cycle/input
```

実行日時：2026-12-30T06:15:03.880534+00:00 ～ 2026-12-30T06:15:03.997110+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`4bd2afd2e5a29c6b099faeb16abdfe7b0b622a3a664d8d748cc358c2af62fa13`。



## 探索：条件付き依存：期待結果・実測・直接証跡

【実機で確認（保存証跡）】両形式5部品4辺。部品/辺の欠落・余分0、版/purl一致、参照不整合0。

Poetryのlicense取得は公式非対応。既知licenseの未取得と、独立正解Eの元情報欠落を別軸で記録。

sys_platform == 'win32'の条件式は両出力に保持されていない。raw lockは5部品4辺だが、linuxの意味上の正解は4部品3辺、win32は5部品4辺。件数一致だけでwin32を含むOS別完全性を確認したとは扱わない。内部原因・OS別管理方式の追加調査は未実施。探索2回の完了と意味保持の未確認を分ける。

| 形式 | 実行記録・JSONポインター | 生JSON | 保存Schema記録 | CLI/Schema/参照 | 判定範囲 |
| --- | --- | --- | --- | --- | --- |
| cyclonedx | [実行記録](../../results/sprint4/S4-20261230T061503666766Z-cycle/execution.json) /2 | [生成物](../../results/sprint4/S4-20261230T061503666766Z-cycle/conditional/conditional.cdx.json) | [Schema](../../results/sprint4/S4-20261230T061503666766Z-cycle/schema-validation.json) /2 | 0 / 0 / 0 | 探索完了・条件式欠落／OS別完全性未確認 |
| spdx-json | [実行記録](../../results/sprint4/S4-20261230T061503666766Z-cycle/execution.json) /3 | [生成物](../../results/sprint4/S4-20261230T061503666766Z-cycle/conditional/conditional.spdx.json) | [Schema](../../results/sprint4/S4-20261230T061503666766Z-cycle/schema-validation.json) /3 | 0 / 0 / 0 | 探索完了・条件式欠落／OS別完全性未確認 |

終了コード0と期待結果の達成は別に照合済み。library間の辺とCDX wrapper依存／SPDX CONTAINS・DESCRIBESを別記録。直接依存の対象集合はCDXのfile-wrapper dependsOn、SPDXのfile-wrapper CONTAINSから入力と照合し、CONTAINSをlibrary間依存辺へ置き換えていない。

保存コマンド（cyclonedx、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T061503666766Z-cycle --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T061503666766Z-cycle/conditional/conditional.cdx.json samples/sprint4/conditional/input
```

実行日時：2026-12-30T06:15:04.000284+00:00 ～ 2026-12-30T06:15:04.115449+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`d7eb9040fab6bc330e5ab3f04606d6d05a4bd66db25654db39448cb4b34e2f12`。

保存コマンド（spdx-json、再実行用の指示ではない）：

```text
${TRIVY_EXECUTABLE} --config '' --cache-dir ${PROJECT_ROOT}/.cache/sprint4-execution/S4-20261230T061503666766Z-cycle --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output ${PROJECT_ROOT}/results/sprint4/S4-20261230T061503666766Z-cycle/conditional/conditional.spdx.json samples/sprint4/conditional/input
```

実行日時：2026-12-30T06:15:04.119145+00:00 ～ 2026-12-30T06:15:04.235161+00:00。出力SHA-256（研究原本の当時値。公開コピーは公開用管理データ・証跡一覧のハッシュを参照）：`802e294faa136292ad2b44280563d7d21ba6c301752d513cce8254e06db8ae19`。



## 公式仕様・Schema記録・証跡の来歴

【公式資料で確認】入力別対応・license非対応・METADATA条件は既存の版固定参照を維持する。[公式本文該当行・コミット・SHA-256](../../results/sprint4/official/trivy-0.77.0/sources.json)。今回、外部文書の再取得・追加調査はしていない。

【実機で確認（保存証跡）】各runのtrivy-version.txtは0.77.0、plan-snapshotは期待値改訂3・fixture_revision=1、freeze SHA-256は全群で一致。全14の保存schema-validation.jsonはCDX1.7/SPDX2.3の宣言一致・errors=[]・structural_passed=true。今回の新しいSchema検証結果ではない。

【コード確認】保存runnerの記載は既存schema_profile・ローカル参照・必須format登録の確認を利用する。ただしPoetry単独runのrunner本体が保存されておらず、実行時Schema補助モジュールの完全なコード版追跡には証拠の限界がある。厳密な実行時来歴の課題（ISS-07）は継続。

14件すべてのCLI終了コードは0。offline/更新抑止フラグの使用を保存引数で確認したが、物理遮断・通信観測の成功を確認した証跡ではない。

【実行時証跡の制約】保存Schema記録の14件エラー0と、実行時検証環境の完全な再現・厳密format保証は区別する。実行時jsonschema版、FormatCheckerの登録一覧・正負対照結果、参照閉包/補助コードのハッシュ・環境情報は全runで一式として保存されていない。Poetry単独runはrunner本体も未保存。後から現在環境で補完して当時の実行時証跡としない。既存改訂3と限定合格は変更せず、証跡制約を所有者の承認判断へ提示する。

SPDXは正常生成物の保存Schema記録を確認した範囲であり、SPDX専用の異常系対照を実施済みとはしない。ISS-15へ未着手のProduct Backlogとして登録。

## 利用条件・残課題・所有者承認への引継ぎ

自作固定7ケース・Trivy 0.77.0・期待値改訂3の必須条件に限定。任意入力・任意規模の一般的完全性とOS別依存管理は未確認。第三者レビュー指摘反映済み・所有者承認待ちで、正式Done・ISS-11解決確定・公開の判断は行わない。

| 対応ID・課題 | 理由・優先度 | 開始条件・必要な承認 | 期待する証跡 |
| --- | --- | --- | --- |
| TP-A-02-02-002／TP-A-06-03-001・ISS-11：一般的完全性 | 固定7ケースの結果は任意入力・規模へ一般化できない。高 | 代表入力・規模・独立正解・指標・許容差を定め、所有者の別途計画／実行承認後 | 版・入力SHA-256・独立正解・欠落/余分・license区分・形式別結果 |
| TP-A-02-02-002／TP-A-06-03-001・ISS-11：OS別依存管理 | sys_platform条件式未保持。OS別有効依存の完全性未確認。高 | 対象OS・条件式・期待有効グラフと保持要件を事前固定し、追加調査／実行は所有者の別途指示後 | 条件入力と出力条件表現、linux/win32別正解、条件保持／欠落と原因の証跡 |

ISS-11は限定解決候補であり解決確定ではない。今回、上記の追加作業・OS変更・追加導入を行わない。第三者レビュー結果・残課題・正式Doneの所有者判断は別に登録する。

第三者レビュー指摘は反映済み。一般的完全性はISS-13、OS別依存管理はISS-14、SPDX異常系対照はISS-15、実行時証跡の自動保存・命名規則はISS-16へ登録した。いずれもProduct Backlog・未着手で、追加調査・実装・実機再検証の指示ではない。

## DRIVE：事実確認と差異・原因分析

【V：保存事実】必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。

【E：差異・原因分析】要求に対する固定必須範囲の一致と、入力不足・公式非対応・元情報欠落を分けた。OR式保持はnpm/隔離METADATAの範囲で確認。条件式未保持は観測事実であり、パーサー内部・出力仕様のどちらが原因かは未確定。raw lock構造一致をOS別完全性へ読み替えず、今後の期待条件自体の妥当性もレビュー対象とする。

【R→D：提案・未実施】第三者レビューを受けて限定解決の可否・OS別保持要件・代表入力拡張の目的を見直す。今回の結果登録を追加調査・再実行・公開の許可とはしない。

## 今回の登録・整合性検査と原本保全

原本14生成物・実行記録・schema-validation・checksums・固定fixture・旧履歴を変更せず、保存出力の読取り照合を新規領域へ保存した。[全14件の照合](../../results/sprint4/result-registration-20261230/comparison.json)。

保存照合ツール初版はSPDXの直接部品集合をwrapper DEPENDS_ONだけで取得すると仮定して終了1となった。file-wrapper CONTAINSを別枠で照合するよう修正し、原本・期待条件を変更せず終了0。これは今回の照合コードの修正であり、14回の技術実行に失敗があったという記録ではない。[初回照合の記録](../../results/sprint4/result-registration-20261230/review-initial-failure.json)。

登録後は既存のnpm run poc:refresh、manage_poc.py --check、check_poc_consistency.py --built、管理機構の既存試験で正本・既存3シート実セル・Wiki/HTML・リンク・証跡を突合する。技術試験を再実行しない。最終の検査記録は管理側へ保存し、技術結果・Sprint完了とは分離する。

【今回の整合性検査結果】npm run poc:refresh、manage_poc.py --check、check_poc_consistency.py --built、固定fixtureの静的検査は終了0。管理機構の既存37試験も成功。50項目・50観察履歴・19生成物を正本・3シート実セル・Wiki/HTMLで突合した。

[コマンド・日時・終了コード](../../results/sprint4/result-registration-20261230/checks.json)／[旧期待値・原本保全](../../results/sprint4/result-registration-20261230/preservation-check.json)。旧48履歴・改訂3の期待値本文・受入条件は不変。fixture31ファイルと保存実行証跡80ファイルを含む520保護対象ファイルの不変を確認した。

最終記録反映後も同じ生成・突合を行い、最終ログは管理側.cache/sprint4-results/へ保存する。ビルドのchunkサイズ警告は残るが、整合性検査は成功。実ブラウザー表示・Excelアプリ描画・外部リンク可用性は今回対象外であり、技術14実行や正式Doneの判定へ加算しない。

## 第三者レビュー指摘反映・G2との関係

対象2 IDは改訂3実機結果登録済み（OBS-0049／OBS-0050）。採用時の未登録フラグは履歴に保持し、現行フラグをtrueへ修正した。期待値・判定・全50観察履歴・原本14生成物は変更していない。

Sprint 4はG2の形式比較を固定7ケース・14出力の証拠で補完する。G2の対応IDはTP-A-02-03-001／TP-A-06-03-001のまま変更せず、入力完全性のTP-A-02-02-002をG2必須項目へ追加しない。技術的な固定範囲の確認と、G2正式達成・Sprint正式Done・ISS-11限定解決の所有者判断を分ける。SPDX異常系対照のBacklog登録を新しいG2必須条件の自動追加とはしない。

複合OR式保持、条件式未保持、CONTAINSとDEPENDS_ONの区別をTIP-10〜12へ追加。一般的完全性・OS別依存管理・SPDX異常系対照・証跡自動保存と命名規則はISS-13〜16のProduct Backlog・未着手。

公開用コピーだけに絶対パス・旧名称の匿名化と参照ハッシュ再計算を適用し、研究原本・過去履歴は保持する。匿名化後のJSON・Wiki・Excel XMLをローカル検査する。状態は所有者承認待ち。追加調査・実機再検証・公開・次Sprint着手は行わない。[レビュー反映・検査記録](./sprint4-review-update.md)。

【整合性・匿名化検査】正本・Wiki/HTML・既存3シート実セル・表示データの突合は終了0。管理機構37件・投影11件成功。公開用コピー391ファイルのJSON・Wiki原稿・全Excel XMLと参照ハッシュを検査し、検出事項0。原本50観察履歴・期待値改訂3・判定・fixture31ファイル・既存実行証跡80ファイルを保持。[検査結果](../../results/sprint4/review-registration-20261230/anonymization-check.json)／[コマンドと終了コード](../../results/sprint4/review-registration-20261230/checks.json)／[原本保全](../../results/sprint4/review-registration-20261230/preservation-check.json)。

公開用投影は管理側の隔離検査であり、公開用HTML・検索/配信資産の全体ビルドは今回未実施。初回投影テストの旧移行履歴フィールド仮定を修正した記録も保持した。最終記録反映後の突合ログは管理側.cache/sprint4-third-party-review/へ保存する。所有者承認待ちを維持し、追加調査・実機再検証・公開・次Sprint着手は行わない。

## 所有者承認・Sprint 4正式Done

Sprint 4正式Done・ISS-11限定解決・既存限定条件/残課題を保持した公開を所有者が明示承認。 必須10/10合格・探索4/4完了の限定範囲。一般的完全性・OS別依存管理・SPDX異常系対照・実行時証跡自動保存/命名規則はISS-13〜16のProduct Backlog・未着手として維持。Schema実行時証跡の制約、条件式未保持、CONTAINSとDEPENDS_ONの区別も維持する。今回、追加調査・実機再検証・次Sprint着手は行わない。

