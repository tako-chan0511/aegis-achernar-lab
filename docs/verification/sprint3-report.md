# Sprint 3：実機検証結果・DRIVE分析

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

| 項目 | 実行状況 |
| --- | --- |
| Sprint Goal | Trivy 0.77.0とSprint 1の保存SBOMを固定し、専用キャッシュにおけるDB搬入の完全性と照合、異なる世代への更新差分、旧DBと更新前結果への復元、欠落・破損資材の拒否を証跡で説明できる状態を目指す。G4の達成判断は検証と所有者レビュー後に行う。 |
| 状態 | Done（所有者承認済み・限定達成） |
| 入力固定 | path：results/sprint3/S3-20261229-01-normal/freeze.json<br>sha256：162ecdd40f777601a99749493982ac9fed78842a8c2e52e50a4684566855dadf<br>frozen_at：2026-12-29T03:08:37.828698+00:00<br>negative_freeze：{"path": "results/sprint3/S3-20261229-02-negative/freeze.json", "sha256": "5830fed39cdf3da919d73a0ebb0df0b7b9d539a13230c0eed1e2a123e138a737"} |
| Goal評価 | status：達成<br>reason：正常系3（A→B→A）・異常系5の全8ケースの期待条件を保存済み証跡で確認。Trivy 0.77.0・固定SBOM・固定DB A/B・同一WSL2専用キャッシュに限る限定達成。計画A全域や本番運用への一般化は未承認。<br>owner_decision：所有者がSprint 3の限定達成と正式Doneを承認。G4は限定達成、ISS-03は限定解決。未検証事項はProduct Backlogへ引継ぎ、次Sprintには着手しない。 |

## 3観点と3つの個別テスト

| 観点 | 対応ID | 優先度 | 観点評価 | 実機結果・制約 |
| --- | --- | --- | --- | --- |
| DB搬入：ハッシュ一致・照合・異常拒否 | TP-A-04-03-001 | P0 | 限定合格（同一WSL2専用キャッシュ・所有者承認済み（限定達成）） | 正常系A1の搬入ハッシュ一致・照合CLI 0／23件と、専用コピーによる異常系5件を確認。欠落2・不正JSON・Schema不一致はTrivyが各終了1で拒否。DB破損はSHA-256ゲート終了1で拒否しTrivy未起動。 |
| DB更新：新旧照合差分 | TP-A-04-03-002 | P0 | 限定合格（同一WSL2専用キャッシュ・所有者承認済み（限定達成）） | A1とBは各CLI 0／23件。異なるDB本体ハッシュ・更新世代で追加0・削除0・属性変更1を保存。CVE-2026-44431／urllib3 1.24.1のVendorSeverity.almaが3→2、総合SeverityはHIGHのまま。 比較対象外References変更15 CVE、URL延べ追加41・削除20。 |
| 旧DB復元：ハッシュ・更新前照合一致 | TP-A-04-03-003 | P0 | 限定合格（同一WSL2専用キャッシュ・所有者承認済み（限定達成）） | A2の旧DB本体・metadata・SBOMのハッシュと、照合結果の正規化ハッシュがA1と一致。CLI 0／23件。生JSONの実行日時・ReportID差は別記し、未定義の対象外差分0。 |

| テストID | 現在判定 | 適用期待値改訂 | 判定根拠・利用条件 |
| --- | --- | --- | --- |
| TP-A-04-03-001 | 合格 | 1 | OBS-0046：正常系A1の搬入ハッシュ一致・照合CLI 0／23件と、専用コピーによる異常系5件を確認。欠落2・不正JSON・Schema不一致はTrivyが各終了1で拒否。DB破損はSHA-256ゲート終了1で拒否しTrivy未起動。 固定条件での限定判定・所有者承認済み（限定達成）。 同一WSL2専用キャッシュでの限定合格。 同一WSL2の専用キャッシュ、Trivy 0.77.0、固定SBOMとDB A/Bでの限定合格・条件付き利用可。所有者承認済み（限定達成）。別端末・完全閉域・署名真正性・任意入力への一般化は未検証。 |
| TP-A-04-03-002 | 合格 | 1 | OBS-0047：A1とBは各CLI 0／23件。異なるDB本体ハッシュ・更新世代で追加0・削除0・属性変更1を保存。CVE-2026-44431／urllib3 1.24.1のVendorSeverity.almaが3→2、総合SeverityはHIGHのまま。 固定条件での限定判定・所有者承認済み（限定達成）。 同一WSL2専用キャッシュでの限定合格。 比較対象属性1件とは別にReferences変更15 CVE、URL延べ追加41・削除20。 同一WSL2の専用キャッシュ、Trivy 0.77.0、固定SBOMとDB A/Bでの限定合格・条件付き利用可。所有者承認済み（限定達成）。別端末・完全閉域・署名真正性・任意入力への一般化は未検証。 |
| TP-A-04-03-003 | 合格 | 1 | OBS-0048：A2の旧DB本体・metadata・SBOMのハッシュと、照合結果の正規化ハッシュがA1と一致。CLI 0／23件。生JSONの実行日時・ReportID差は別記し、未定義の対象外差分0。 固定条件での限定判定・所有者承認済み（限定達成）。 同一WSL2専用キャッシュでの限定合格。 同一WSL2の専用キャッシュ、Trivy 0.77.0、固定SBOMとDB A/Bでの限定合格・条件付き利用可。所有者承認済み（限定達成）。別端末・完全閉域・署名真正性・任意入力への一般化は未検証。 |

## 全8ケースの期待結果・実測結果・判定・直接証跡

ケース数8とテストID数3は別の集計です。負のテストの終了1は、指定の拒否を確認した場合に限り合格としています。

### A1：旧DB Aの搬入・基準照合 {#s3-case-a1}

対象：[TP-A-04-03-001](../testing/plan-a.md#tp-a-04-03-001)。[実測・判定根拠](../../results/sprint3/S3-20261229-01-normal/A1/result.json)／[実引数・終了コード](../../results/sprint3/S3-20261229-01-normal/A1/command.json)／[生の照合JSON](../../results/sprint3/S3-20261229-01-normal/A1/scan.json)／[正規化結果](../../results/sprint3/S3-20261229-01-normal/A1/normalized.json)／[搬入DBハッシュ](../../results/sprint3/S3-20261229-01-normal/A1/db-before.json)／[実行後DBハッシュ](../../results/sprint3/S3-20261229-01-normal/A1/db-after.json)／[DB metadata](../../results/sprint3/S3-20261229-01-normal/A1/db-metadata.json)／[stderr](../../results/sprint3/S3-20261229-01-normal/A1/scan.stderr.log)／[stdout](../../results/sprint3/S3-20261229-01-normal/A1/scan.stdout.log)

| 項目 | 内容 |
| --- | --- |
| 種別 | 正常系 |
| 期待結果 | 資材AのDB本体・metadataのSHA-256一致、照合CLI終了0、正規化処理が成功。、A1は今回新たに測定する基準。Sprint 1の件数23を一般的な正解件数とせず、CLI 0を脆弱性なしと判断しない。 |
| 実測結果 | CLI終了0、検出23件（一意CVE 23件）。DB SHA-256=2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5、metadata SHA-256=b151020345dca1b5f219ed9197df35ee1e63985c9a2cb45a42c145a1fd471cbb、正規化結果SHA-256=0b165603ceecd17316ba4315e705fadeba6bb89119bf8914a1fcae1d75106ecb。 |
| 判定 | 合格 |
| 判定範囲 | 同一WSL2専用キャッシュ、固定資材・指定条件での限定合格。所有者承認済み（限定達成）。 |
| 終了コード | 0 |
| 観測した拒否層 | 正常照合（拒否なし） |
| Trivy起動 | True |
| 実測日時 | 2026-12-29T03:09:18.345080+00:00 |

### B：新DB Bへ更新・差分照合 {#s3-case-b}

対象：[TP-A-04-03-002](../testing/plan-a.md#tp-a-04-03-002)。[実測・判定根拠](../../results/sprint3/S3-20261229-01-normal/B/result.json)／[実引数・終了コード](../../results/sprint3/S3-20261229-01-normal/B/command.json)／[生の照合JSON](../../results/sprint3/S3-20261229-01-normal/B/scan.json)／[正規化結果](../../results/sprint3/S3-20261229-01-normal/B/normalized.json)／[搬入DBハッシュ](../../results/sprint3/S3-20261229-01-normal/B/db-before.json)／[実行後DBハッシュ](../../results/sprint3/S3-20261229-01-normal/B/db-after.json)／[DB metadata](../../results/sprint3/S3-20261229-01-normal/B/db-metadata.json)／[stderr](../../results/sprint3/S3-20261229-01-normal/B/scan.stderr.log)／[stdout](../../results/sprint3/S3-20261229-01-normal/B/scan.stdout.log)

| 項目 | 内容 |
| --- | --- |
| 種別 | 正常系 |
| 期待結果 | BのDB本体・metadata SHA-256一致、照合CLI終了0。DB世代と本体ハッシュがAと異なることを確認する。、新旧の照合差分0も有効な観測。差分が必ず発生することは合格条件にしない。差分理由の不明点は未確定とする。 |
| 実測結果 | CLI終了0、検出23件（一意CVE 23件）。DB SHA-256=36ea95714a583027decfa3a83e43a4e93aee17b8940f11acd0973f6490466431、metadata SHA-256=54d709b1773c002d5ad803dbf38e3cf04e04c5f88a4fd76056ec474cc56a0f0d、正規化結果SHA-256=0e8795411be65f773bcb9069ffa89eca2c021e2024437f1c86db5dd03c4335d6。A1→Bは追加0・削除0・比較対象属性変更1件。 比較対象外のReferencesは15 CVEで変更し、URL延べ追加41・削除20。 |
| 判定 | 合格 |
| 判定範囲 | 同一WSL2専用キャッシュ、固定資材・指定条件での限定合格。所有者承認済み（限定達成）。 |
| 終了コード | 0 |
| 観測した拒否層 | 正常照合（拒否なし） |
| Trivy起動 | True |
| 実測日時 | 2026-12-29T03:09:55.009568+00:00 |

### A2：旧DB Aへ復元・一致照合 {#s3-case-a2}

対象：[TP-A-04-03-003](../testing/plan-a.md#tp-a-04-03-003)。[実測・判定根拠](../../results/sprint3/S3-20261229-01-normal/A2/result.json)／[実引数・終了コード](../../results/sprint3/S3-20261229-01-normal/A2/command.json)／[生の照合JSON](../../results/sprint3/S3-20261229-01-normal/A2/scan.json)／[正規化結果](../../results/sprint3/S3-20261229-01-normal/A2/normalized.json)／[搬入DBハッシュ](../../results/sprint3/S3-20261229-01-normal/A2/db-before.json)／[実行後DBハッシュ](../../results/sprint3/S3-20261229-01-normal/A2/db-after.json)／[DB metadata](../../results/sprint3/S3-20261229-01-normal/A2/db-metadata.json)／[stderr](../../results/sprint3/S3-20261229-01-normal/A2/scan.stderr.log)／[stdout](../../results/sprint3/S3-20261229-01-normal/A2/scan.stdout.log)

| 項目 | 内容 |
| --- | --- |
| 種別 | 正常系 |
| 期待結果 | 旧DB本体・metadata・SBOMのハッシュがA1と一致し、照合CLI終了0。、A1=A2の正規化結果完全一致。生JSONの実行固有値によるバイト差と検出内容の一致は分けて保存する。 |
| 実測結果 | CLI終了0、検出23件（一意CVE 23件）。DB SHA-256=2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5、metadata SHA-256=b151020345dca1b5f219ed9197df35ee1e63985c9a2cb45a42c145a1fd471cbb、正規化結果SHA-256=0b165603ceecd17316ba4315e705fadeba6bb89119bf8914a1fcae1d75106ecb。A1とDB一式・正規化結果のハッシュ一致。生JSONの日時・実行識別子差は別に保存。 |
| 判定 | 合格 |
| 判定範囲 | 同一WSL2専用キャッシュ、固定資材・指定条件での限定合格。所有者承認済み（限定達成）。 |
| 終了コード | 0 |
| 観測した拒否層 | 正常照合（拒否なし） |
| Trivy起動 | True |
| 実測日時 | 2026-12-29T03:12:11.042501+00:00 |

### db-missing：trivy.db欠落 {#s3-case-db-missing}

対象：[TP-A-04-03-001](../testing/plan-a.md#tp-a-04-03-001)。[実測・判定根拠](../../results/sprint3/S3-20261229-02-negative/db-missing/result.json)／[実引数・終了コード](../../results/sprint3/S3-20261229-02-negative/db-missing/command.json)／[エラー全文](../../results/sprint3/S3-20261229-02-negative/db-missing/stderr.log)／[stdout](../../results/sprint3/S3-20261229-02-negative/db-missing/stdout.log)／[SHA-256検査結果](../../results/sprint3/S3-20261229-02-negative/db-missing/sha256-check.json)／[意図した異常入力](../../results/sprint3/S3-20261229-02-negative/db-missing/mutation.json)／[改変前コピー](../../results/sprint3/S3-20261229-02-negative/db-missing/copy-before-mutation.json)／[異常資材の実行前ハッシュ](../../results/sprint3/S3-20261229-02-negative/db-missing/fixture-before-execution.json)／[実行後ハッシュ](../../results/sprint3/S3-20261229-02-negative/db-missing/fixture-after-execution.json)／[DB自動更新の観測](../../results/sprint3/S3-20261229-02-negative/db-missing/db-auto-update-observation.json)

| 項目 | 内容 |
| --- | --- |
| 種別 | 異常系 |
| 期待結果 | Trivy CLIを起動し、欠落DBに対する非ゼロ終了とエラーを保存する。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、前4ケースは意図した異常をTrivyへ渡す試験。正常資材用の事前ハッシュ／存在検査による拒否だけで、Trivyエラーの成功へ読み替えない。 |
| 実測結果 | 観測した拒否層：Trivy、終了コード1。Trivy起動：あり。<br>2026-12-29T12:29:03+09:00	ERROR	[vulndb] The first run cannot skip downloading DB<br>2026-12-29T12:29:03+09:00	FATAL	Fatal error	run error: init error: DB error: database error: --skip-db-update cannot be specified on the first run<br>コピー直後の正常資材ハッシュ一致。改変後：DB本体=欠落、metadata=b151020345dca1b5f219ed9197df35ee1e63985c9a2cb45a42c145a1fd471cbb。 |
| 判定 | 合格 |
| 判定範囲 | 同一WSL2専用キャッシュ、固定資材・指定条件での限定合格。所有者承認済み（限定達成）。指定した拒否層の確認であり、エラーを正常処理の成功とはしない。 |
| 終了コード | 1 |
| 観測した拒否層 | Trivy |
| Trivy起動 | True |
| 実測日時 | 2026-12-29T03:29:03.134324+00:00 |

### metadata-missing：metadata.json欠落 {#s3-case-metadata-missing}

対象：[TP-A-04-03-001](../testing/plan-a.md#tp-a-04-03-001)。[実測・判定根拠](../../results/sprint3/S3-20261229-02-negative/metadata-missing/result.json)／[実引数・終了コード](../../results/sprint3/S3-20261229-02-negative/metadata-missing/command.json)／[エラー全文](../../results/sprint3/S3-20261229-02-negative/metadata-missing/stderr.log)／[stdout](../../results/sprint3/S3-20261229-02-negative/metadata-missing/stdout.log)／[SHA-256検査結果](../../results/sprint3/S3-20261229-02-negative/metadata-missing/sha256-check.json)／[意図した異常入力](../../results/sprint3/S3-20261229-02-negative/metadata-missing/mutation.json)／[改変前コピー](../../results/sprint3/S3-20261229-02-negative/metadata-missing/copy-before-mutation.json)／[異常資材の実行前ハッシュ](../../results/sprint3/S3-20261229-02-negative/metadata-missing/fixture-before-execution.json)／[実行後ハッシュ](../../results/sprint3/S3-20261229-02-negative/metadata-missing/fixture-after-execution.json)／[DB自動更新の観測](../../results/sprint3/S3-20261229-02-negative/metadata-missing/db-auto-update-observation.json)

| 項目 | 内容 |
| --- | --- |
| 種別 | 異常系 |
| 期待結果 | Trivy CLIを起動し、metadata欠落に対する非ゼロ終了とエラーを保存する。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、前4ケースは意図した異常をTrivyへ渡す試験。正常資材用の事前ハッシュ／存在検査による拒否だけで、Trivyエラーの成功へ読み替えない。 |
| 実測結果 | 観測した拒否層：Trivy、終了コード1。Trivy起動：あり。<br>2026-12-29T12:30:11+09:00	ERROR	[vulndb] The first run cannot skip downloading DB<br>2026-12-29T12:30:11+09:00	FATAL	Fatal error	run error: init error: DB error: database error: --skip-db-update cannot be specified on the first run<br>コピー直後の正常資材ハッシュ一致。改変後：DB本体=2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5、metadata=欠落。 |
| 判定 | 合格 |
| 判定範囲 | 同一WSL2専用キャッシュ、固定資材・指定条件での限定合格。所有者承認済み（限定達成）。指定した拒否層の確認であり、エラーを正常処理の成功とはしない。 |
| 終了コード | 1 |
| 観測した拒否層 | Trivy |
| Trivy起動 | True |
| 実測日時 | 2026-12-29T03:30:15.949449+00:00 |

### metadata-invalid-json：metadata.json不正JSON {#s3-case-metadata-invalid-json}

対象：[TP-A-04-03-001](../testing/plan-a.md#tp-a-04-03-001)。[実測・判定根拠](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/result.json)／[実引数・終了コード](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/command.json)／[エラー全文](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/stderr.log)／[stdout](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/stdout.log)／[SHA-256検査結果](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/sha256-check.json)／[意図した異常入力](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/mutation.json)／[改変前コピー](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/copy-before-mutation.json)／[異常資材の実行前ハッシュ](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/fixture-before-execution.json)／[実行後ハッシュ](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/fixture-after-execution.json)／[DB自動更新の観測](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/db-auto-update-observation.json)

| 項目 | 内容 |
| --- | --- |
| 種別 | 異常系 |
| 期待結果 | Trivy CLIを起動し、JSON読取りに対する非ゼロ終了とエラーを保存する。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、前4ケースは意図した異常をTrivyへ渡す試験。正常資材用の事前ハッシュ／存在検査による拒否だけで、Trivyエラーの成功へ読み替えない。 |
| 実測結果 | 観測した拒否層：Trivy、終了コード1。Trivy起動：あり。<br>2026-12-29T12:31:23+09:00	ERROR	[vulndb] The first run cannot skip downloading DB<br>2026-12-29T12:31:23+09:00	FATAL	Fatal error	run error: init error: DB error: database error: --skip-db-update cannot be specified on the first run<br>コピー直後の正常資材ハッシュ一致。改変後：DB本体=2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5、metadata=021fb596db81e6d02bf3d2586ee3981fe519f275c0ac9ca76bbcf2ebb4097d96。 |
| 判定 | 合格 |
| 判定範囲 | 同一WSL2専用キャッシュ、固定資材・指定条件での限定合格。所有者承認済み（限定達成）。指定した拒否層の確認であり、エラーを正常処理の成功とはしない。 |
| 終了コード | 1 |
| 観測した拒否層 | Trivy |
| Trivy起動 | True |
| 実測日時 | 2026-12-29T03:31:27.960689+00:00 |

### schema-mismatch：DBスキーマ不一致 {#s3-case-schema-mismatch}

対象：[TP-A-04-03-001](../testing/plan-a.md#tp-a-04-03-001)。[実測・判定根拠](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/result.json)／[実引数・終了コード](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/command.json)／[エラー全文](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/stderr.log)／[stdout](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/stdout.log)／[SHA-256検査結果](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/sha256-check.json)／[意図した異常入力](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/mutation.json)／[改変前コピー](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/copy-before-mutation.json)／[異常資材の実行前ハッシュ](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/fixture-before-execution.json)／[実行後ハッシュ](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/fixture-after-execution.json)／[DB自動更新の観測](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/db-auto-update-observation.json)

| 項目 | 内容 |
| --- | --- |
| 種別 | 異常系 |
| 期待結果 | Trivy CLIを起動し、対象Schemaと異なるVersionに対する非ゼロ終了とエラーを保存する。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、前4ケースは意図した異常をTrivyへ渡す試験。正常資材用の事前ハッシュ／存在検査による拒否だけで、Trivyエラーの成功へ読み替えない。 |
| 実測結果 | 観測した拒否層：Trivy、終了コード1。Trivy起動：あり。<br>2026-12-29T12:32:17+09:00	ERROR	The local DB has an old schema version which is not supported by the current version of Trivy CLI. DB needs to be updated.<br>2026-12-29T12:32:17+09:00	FATAL	Fatal error	run error: init error: DB error: database error: validate error: --skip-db-update cannot be specified with the old DB schema. Local DB: 1, Expected: 2<br>コピー直後の正常資材ハッシュ一致。改変後：DB本体=2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5、metadata=7e51296ca6aa2f72a14ba4fa77db595a269b511fb0d67330e043016ca4efb5a7。 |
| 判定 | 合格 |
| 判定範囲 | 同一WSL2専用キャッシュ、固定資材・指定条件での限定合格。所有者承認済み（限定達成）。指定した拒否層の確認であり、エラーを正常処理の成功とはしない。 |
| 終了コード | 1 |
| 観測した拒否層 | Trivy |
| Trivy起動 | True |
| 実測日時 | 2026-12-29T03:32:22.611049+00:00 |

### db-corrupted：trivy.db破損 {#s3-case-db-corrupted}

対象：[TP-A-04-03-001](../testing/plan-a.md#tp-a-04-03-001)。[実測・判定根拠](../../results/sprint3/S3-20261229-02-negative/db-corrupted/result.json)／[実引数・終了コード](../../results/sprint3/S3-20261229-02-negative/db-corrupted/command.json)／[エラー全文](../../results/sprint3/S3-20261229-02-negative/db-corrupted/stderr.log)／[stdout](../../results/sprint3/S3-20261229-02-negative/db-corrupted/stdout.log)／[SHA-256検査結果](../../results/sprint3/S3-20261229-02-negative/db-corrupted/sha256-check.json)／[意図した異常入力](../../results/sprint3/S3-20261229-02-negative/db-corrupted/mutation.json)／[改変前コピー](../../results/sprint3/S3-20261229-02-negative/db-corrupted/copy-before-mutation.json)／[異常資材の実行前ハッシュ](../../results/sprint3/S3-20261229-02-negative/db-corrupted/fixture-before-execution.json)／[実行後ハッシュ](../../results/sprint3/S3-20261229-02-negative/db-corrupted/fixture-after-execution.json)／[SHA-256拒否の実測](../../results/sprint3/S3-20261229-02-negative/db-corrupted/gate-result.json)

| 項目 | 内容 |
| --- | --- |
| 種別 | 異常系 |
| 期待結果 | 正常資材AのDB本体SHA-256と比較し、不一致をSHA-256検査で非ゼロ拒否する。Trivy CLIは起動しない。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、DB本体の不一致ハッシュ・期待ハッシュ・検査器非ゼロ終了と、Trivy未起動を保存する。 |
| 実測結果 | 観測した拒否層：SHA-256検査、終了コード1。Trivy起動：なし。<br>SHA-256 mismatch: expected=2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5 actual=dc1496d59e0e45345dbeae4b74d78f342e5a9a9b80decc2150dc8150eb35dae7<br>コピー直後の正常資材ハッシュ一致。改変後：DB本体=dc1496d59e0e45345dbeae4b74d78f342e5a9a9b80decc2150dc8150eb35dae7、metadata=b151020345dca1b5f219ed9197df35ee1e63985c9a2cb45a42c145a1fd471cbb。 |
| 判定 | 合格 |
| 判定範囲 | 同一WSL2専用キャッシュ、固定資材・指定条件での限定合格。所有者承認済み（限定達成）。指定した拒否層の確認であり、エラーを正常処理の成功とはしない。 |
| 終了コード | 1 |
| 観測した拒否層 | SHA-256検査 |
| Trivy起動 | False |
| 実測日時 | 2026-12-29T03:34:32.573236+00:00 |

## レビュー状態と評価範囲

全8ケースは同一WSL2の専用キャッシュ、固定SBOM・Trivy 0.77.0・DB A/Bでの**限定合格**です。第三者レビュー指摘の反映後、所有者が**Sprint 3の限定達成・正式Done、G4限定達成、ISS-03限定解決**を承認しました。8ケースは既存3テストID内のシナリオであり、50項目へ8件を追加しません。別端末・完全閉域・本番運用の一括承認ではありません。

## 目的・仮説・事前固定

Trivy 0.77.0と同じSprint 1保存SBOMに対し、DBだけをA→B→Aへ切り替えると更新による差分を特定し、旧DBへ戻した際は同じ正規化結果を再現できるか確認しました。

[正常系の実行前freeze](../../results/sprint3/S3-20261229-01-normal/freeze.json)／[異常系の実行前freeze](../../results/sprint3/S3-20261229-02-negative/freeze.json)／[正常系計画スナップショット](../../results/sprint3/S3-20261229-01-normal/plan-snapshot.json)／[異常系計画スナップショット](../../results/sprint3/S3-20261229-02-negative/plan-snapshot.json)を実行前に保存しています。期待値を実測結果へ合わせる変更・再試行は行っていません。

## 実行手順・コマンド・来歴

正常系：2026-12-29T03:07:04.181387+00:00 ～ 2026-12-29T03:12:31.062602+00:00。異常系：2026-12-29T03:28:21.193786+00:00 ～ 2026-12-29T03:35:42.867520+00:00。日時は保存記録のタイムゾーン付き値です。

[正常系の全実行記録](../../results/sprint3/S3-20261229-01-normal/execution.json)／[異常系の全実行記録](../../results/sprint3/S3-20261229-02-negative/execution.json)／[正常系の実行時コード](../../results/sprint3/S3-20261229-01-normal/runner-source.py)／[異常系の実行時コード](../../results/sprint3/S3-20261229-02-negative/runner-source.py)／[SHA-256検査コード](../../results/sprint3/S3-20261229-02-negative/sha256-gate.py)。以下のコマンドは各command.jsonのargvから生成し、推測で引数を補完しません。

### 初心者向け：何を実行したコマンドか

以下は8ケースの主処理です。版確認等を含む全工程は各実行記録へ保存しています。Trivyの終了0は安全の証明ではなく、異常系の終了1は期待した拒否の確認です。

#### A1：旧DB Aの搬入・基準照合

Trivy：保存SBOMと配置済みDBを照合する実行。SBOM生成・DB取得ではない。

[実行コマンドの原記録](../../results/sprint3/S3-20261229-01-normal/A1/command.json)。終了コード 0。2026-12-29T03:09:13.265326+00:00 ～ 2026-12-29T03:09:13.482172+00:00。

<div data-execution-command="A1"><pre class="recorded-command"><code data-execution-command-value="command">trivy --config '' --cache-dir '${PROJECT_ROOT}/.cache/sprint3-db/validation/S3-20261229-01-normal/active-cache' --timeout 5m sbom --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --scanners vuln --ignorefile '' --exit-code 0 --format json --output '${PROJECT_ROOT}/results/sprint3/S3-20261229-01-normal/A1/scan.json' '${PROJECT_ROOT}/results/sprint3/S3-20261229-01-normal/inputs/sbom.cdx.json'</code></pre></div>

[入力](../../results/sprint3/S3-20261229-01-normal/inputs/sbom.cdx.json)／[出力](../../results/sprint3/S3-20261229-01-normal/A1/scan.json)／[ログ](../../results/sprint3/S3-20261229-01-normal/A1/scan.stdout.log)／[ログ](../../results/sprint3/S3-20261229-01-normal/A1/scan.stderr.log)

#### B：新DB Bへ更新・差分照合

Trivy：保存SBOMと配置済みDBを照合する実行。SBOM生成・DB取得ではない。

[実行コマンドの原記録](../../results/sprint3/S3-20261229-01-normal/B/command.json)。終了コード 0。2026-12-29T03:09:49.927522+00:00 ～ 2026-12-29T03:09:50.143560+00:00。

<div data-execution-command="B"><pre class="recorded-command"><code data-execution-command-value="command">trivy --config '' --cache-dir '${PROJECT_ROOT}/.cache/sprint3-db/validation/S3-20261229-01-normal/active-cache' --timeout 5m sbom --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --scanners vuln --ignorefile '' --exit-code 0 --format json --output '${PROJECT_ROOT}/results/sprint3/S3-20261229-01-normal/B/scan.json' '${PROJECT_ROOT}/results/sprint3/S3-20261229-01-normal/inputs/sbom.cdx.json'</code></pre></div>

[入力](../../results/sprint3/S3-20261229-01-normal/inputs/sbom.cdx.json)／[出力](../../results/sprint3/S3-20261229-01-normal/B/scan.json)／[ログ](../../results/sprint3/S3-20261229-01-normal/B/scan.stdout.log)／[ログ](../../results/sprint3/S3-20261229-01-normal/B/scan.stderr.log)

#### A2：旧DB Aへ復元・一致照合

Trivy：保存SBOMと配置済みDBを照合する実行。SBOM生成・DB取得ではない。

[実行コマンドの原記録](../../results/sprint3/S3-20261229-01-normal/A2/command.json)。終了コード 0。2026-12-29T03:11:19.962314+00:00 ～ 2026-12-29T03:12:06.083315+00:00。

<div data-execution-command="A2"><pre class="recorded-command"><code data-execution-command-value="command">trivy --config '' --cache-dir '${PROJECT_ROOT}/.cache/sprint3-db/validation/S3-20261229-01-normal/active-cache' --timeout 5m sbom --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --scanners vuln --ignorefile '' --exit-code 0 --format json --output '${PROJECT_ROOT}/results/sprint3/S3-20261229-01-normal/A2/scan.json' '${PROJECT_ROOT}/results/sprint3/S3-20261229-01-normal/inputs/sbom.cdx.json'</code></pre></div>

[入力](../../results/sprint3/S3-20261229-01-normal/inputs/sbom.cdx.json)／[出力](../../results/sprint3/S3-20261229-01-normal/A2/scan.json)／[ログ](../../results/sprint3/S3-20261229-01-normal/A2/scan.stdout.log)／[ログ](../../results/sprint3/S3-20261229-01-normal/A2/scan.stderr.log)

#### db-missing：trivy.db欠落

Trivy自身のDBエラーを観測。正常資材用の事前検査による拒否ではない。

[実行コマンドの原記録](../../results/sprint3/S3-20261229-02-negative/db-missing/command.json)。終了コード 1。2026-12-29T03:29:02.156516+00:00 ～ 2026-12-29T03:29:03.131904+00:00。

<div data-execution-command="db-missing"><pre class="recorded-command"><code data-execution-command-value="command">trivy --config '' --cache-dir '${PROJECT_ROOT}/.cache/sprint3-db/validation/S3-20261229-02-negative/negative/db-missing-cache' --timeout 5m sbom --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --scanners vuln --ignorefile '' --exit-code 0 --format json --output '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/db-missing/scan.json' '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/inputs/sbom.cdx.json'</code></pre></div>

[入力](../../results/sprint3/S3-20261229-02-negative/inputs/sbom.cdx.json)／[ログ](../../results/sprint3/S3-20261229-02-negative/db-missing/stdout.log)／[ログ](../../results/sprint3/S3-20261229-02-negative/db-missing/stderr.log)

#### metadata-missing：metadata.json欠落

Trivy自身のDBエラーを観測。正常資材用の事前検査による拒否ではない。

[実行コマンドの原記録](../../results/sprint3/S3-20261229-02-negative/metadata-missing/command.json)。終了コード 1。2026-12-29T03:30:10.203392+00:00 ～ 2026-12-29T03:30:11.228109+00:00。

<div data-execution-command="metadata-missing"><pre class="recorded-command"><code data-execution-command-value="command">trivy --config '' --cache-dir '${PROJECT_ROOT}/.cache/sprint3-db/validation/S3-20261229-02-negative/negative/metadata-missing-cache' --timeout 5m sbom --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --scanners vuln --ignorefile '' --exit-code 0 --format json --output '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/metadata-missing/scan.json' '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/inputs/sbom.cdx.json'</code></pre></div>

[入力](../../results/sprint3/S3-20261229-02-negative/inputs/sbom.cdx.json)／[ログ](../../results/sprint3/S3-20261229-02-negative/metadata-missing/stdout.log)／[ログ](../../results/sprint3/S3-20261229-02-negative/metadata-missing/stderr.log)

#### metadata-invalid-json：metadata.json不正JSON

Trivy自身のDBエラーを観測。正常資材用の事前検査による拒否ではない。

[実行コマンドの原記録](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/command.json)。終了コード 1。2026-12-29T03:31:21.728602+00:00 ～ 2026-12-29T03:31:23.269683+00:00。

<div data-execution-command="metadata-invalid-json"><pre class="recorded-command"><code data-execution-command-value="command">trivy --config '' --cache-dir '${PROJECT_ROOT}/.cache/sprint3-db/validation/S3-20261229-02-negative/negative/metadata-invalid-json-cache' --timeout 5m sbom --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --scanners vuln --ignorefile '' --exit-code 0 --format json --output '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/metadata-invalid-json/scan.json' '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/inputs/sbom.cdx.json'</code></pre></div>

[入力](../../results/sprint3/S3-20261229-02-negative/inputs/sbom.cdx.json)／[ログ](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/stdout.log)／[ログ](../../results/sprint3/S3-20261229-02-negative/metadata-invalid-json/stderr.log)

#### schema-mismatch：DBスキーマ不一致

Trivy自身のDBエラーを観測。正常資材用の事前検査による拒否ではない。

[実行コマンドの原記録](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/command.json)。終了コード 1。2026-12-29T03:32:17.630035+00:00 ～ 2026-12-29T03:32:17.898244+00:00。

<div data-execution-command="schema-mismatch"><pre class="recorded-command"><code data-execution-command-value="command">trivy --config '' --cache-dir '${PROJECT_ROOT}/.cache/sprint3-db/validation/S3-20261229-02-negative/negative/schema-mismatch-cache' --timeout 5m sbom --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --scanners vuln --ignorefile '' --exit-code 0 --format json --output '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/schema-mismatch/scan.json' '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/inputs/sbom.cdx.json'</code></pre></div>

[入力](../../results/sprint3/S3-20261229-02-negative/inputs/sbom.cdx.json)／[ログ](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/stdout.log)／[ログ](../../results/sprint3/S3-20261229-02-negative/schema-mismatch/stderr.log)

#### db-corrupted：trivy.db破損

自作SHA-256検査スクリプトによる拒否。Trivyは起動しない。

[実行コマンドの原記録](../../results/sprint3/S3-20261229-02-negative/db-corrupted/command.json)。終了コード 1。2026-12-29T03:34:23.042416+00:00 ～ 2026-12-29T03:34:27.875775+00:00。

<div data-execution-command="db-corrupted"><pre class="recorded-command"><code data-execution-command-value="command">'${PYTHON_EXECUTABLE}' -B '${PROJECT_ROOT}/results/sprint3/S3-20261229-02-negative/sha256-gate.py' '${PROJECT_ROOT}/.cache/sprint3-db/validation/S3-20261229-02-negative/negative/db-corrupted-cache/db/trivy.db' 2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5</code></pre></div>

[出力](../../results/sprint3/S3-20261229-02-negative/db-corrupted/gate-result.json)／[ログ](../../results/sprint3/S3-20261229-02-negative/db-corrupted/stdout.log)／[ログ](../../results/sprint3/S3-20261229-02-negative/db-corrupted/stderr.log)

### オプションの意味と指定理由

| コマンド・オプション | 初心者向け解説 |
| --- | --- |
| sbom | 保存済みSBOMを読み、配置した脆弱性DBと照合するサブコマンド。SBOMを新しく生成する処理ではありません。 |
| --config '' | 設定ファイルの指定を空にし、既存設定ファイルの影響を避けます。 |
| --cache-dir | このケースだけで使う専用キャッシュを指定します。A→B→Aでは同じ作業先のDBを切り替え、異常系は各々独立コピーです。 |
| --timeout 5m | 照合コマンドの待機上限です。DB取得時に承認された15mとは別の、確定済み照合条件です。 |
| --offline-scan | 依存解析で外部参照を抑止する指定です。ネットワークの物理遮断を証明するものではありません。 |
| --skip-db-update / --skip-java-db-update | 配置したDBを自動更新しない指定です。欠落・不正な資材を外部取得で自動修復しません。 |
| --disable-telemetry / --skip-version-check | テレメトリー送信と新しいTrivy版の確認を抑止します。 |
| --scanners vuln | 脆弱性照合を対象にします。ライセンス検査やSBOM生成とは区別します。 |
| --ignorefile '' | 既存の除外ファイルの影響を避けるため空指定にしています。 |
| --exit-code 0 | 脆弱性が見つかっても正常な照合は終了0にします。安全・検出ゼロの意味ではなく、DB初期化等の致命的エラーは非ゼロです。 |
| --format json / --output | 照合結果を指定ファイルにJSON形式で保存します。stdoutが空でも結果が未生成とは限りません。 |
| Python -B と sha256-gate.py | 最後の異常系はTrivyではなく自作Pythonスクリプトを実行します。-Bはバイトコードキャッシュ作成を抑止し、指定ファイルのSHA-256が期待値と違えば終了1で拒否します。 |

## V：実機で確認した事実

正常系A1・B・A2の照合CLIは各終了0、検出23件（一意CVE23、HIGH 8・MEDIUM 15）。異常系は4件のTrivy拒否と1件のSHA-256検査拒否を確認しました。

[新旧DBの照合差分](../../results/sprint3/S3-20261229-01-normal/A1-to-B-diff.json)：追加0、削除0、比較対象属性変更1。[復元前後の照合差分](../../results/sprint3/S3-20261229-01-normal/A1-to-A2-diff.json)：差分0。[正規化対象外を含む生データ側の差分](../../results/sprint3/S3-20261229-01-normal/A1-to-A2-uncompared-diff.json)はCreatedAt・ReportIDだけでした。

[実行前に固定した比較規則](../../results/sprint3/S3-20261229-01-normal/comparison-policy.json)に従い、Target/Class/Typeと脆弱性ID・部品名・版・修正版・状態・深刻度・採点元・CVSS・VendorSeverityを比較しました。欠落／null／空値・重複を保持します。ReportIDは正規化対象に含まない実行識別子として値と差分を保存し、未知の対象外差分を自動無視しない条件で確認しました。生JSONのバイト一致と正規化結果の一致を混同しません。

### A→B→Aのハッシュ・照合結果比較

| 工程 | DB本体SHA-256 | metadata SHA-256 | 正規化照合SHA-256 | 件数／CLI |
| --- | --- | --- | --- | --- |
| A1 | 2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5 | b151020345dca1b5f219ed9197df35ee1e63985c9a2cb45a42c145a1fd471cbb | 0b165603ceecd17316ba4315e705fadeba6bb89119bf8914a1fcae1d75106ecb | 23件／0 |
| B | 36ea95714a583027decfa3a83e43a4e93aee17b8940f11acd0973f6490466431 | 54d709b1773c002d5ad803dbf38e3cf04e04c5f88a4fd76056ec474cc56a0f0d | 0e8795411be65f773bcb9069ffa89eca2c021e2024437f1c86db5dd03c4335d6 | 23件／0 |
| A2 | 2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5 | b151020345dca1b5f219ed9197df35ee1e63985c9a2cb45a42c145a1fd471cbb | 0b165603ceecd17316ba4315e705fadeba6bb89119bf8914a1fcae1d75106ecb | 23件／0 |

A1=A2のDB本体・metadata・正規化照合ハッシュを確認。Bは新旧世代とDB本体ハッシュが異なり、照合件数は同じでも属性差分が1件ありました。

### 比較対象外Referencesの変更

比較対象属性変更1件と、比較対象外References変更15 CVE（URL延べ追加41・削除20）は別集計です。Referencesは正規化比較の採点対象外ですが、変化を省略せず保存差分と下表で明示します。採点対象の定義・判定は変更しません。

| CVE | パッケージ | URL追加 | URL削除 |
| --- | --- | --- | --- |
| CVE-2023-32681 | requests 2.19.1 | 10 | 2 |
| CVE-2023-43804 | urllib3 1.24.1 | 6 | 1 |
| CVE-2023-45803 | urllib3 1.24.1 | 2 | 1 |
| CVE-2024-22195 | Jinja2 2.10.1 | 2 | 1 |
| CVE-2024-34064 | Jinja2 2.10.1 | 2 | 1 |
| CVE-2024-35195 | requests 2.19.1 | 2 | 1 |
| CVE-2024-37891 | urllib3 1.24.1 | 2 | 1 |
| CVE-2024-47081 | requests 2.19.1 | 2 | 1 |
| CVE-2024-56326 | Jinja2 2.10.1 | 2 | 1 |
| CVE-2025-27516 | Jinja2 2.10.1 | 2 | 1 |
| CVE-2025-66418 | urllib3 1.24.1 | 2 | 2 |
| CVE-2025-66471 | urllib3 1.24.1 | 2 | 2 |
| CVE-2026-21441 | urllib3 1.24.1 | 1 | 1 |
| CVE-2026-44431 | urllib3 1.24.1 | 2 | 3 |
| CVE-2026-97689 | urllib3 1.24.1 | 2 | 1 |

[Referencesを含む保存済みの比較対象外差分](../../results/sprint3/S3-20261229-01-normal/A1-to-B-uncompared-diff.json)。同じURLが複数CVEに現れる場合は各CVEで数えた延べ数です。

## E：差異・原因分析と確認の限界

保存された新旧DB照合差分では、脆弱性ID **CVE-2026-44431**、対象 **urllib3 1.24.1** の **VendorSeverity.alma** が **3 → 2** でした。総合SeverityはHIGHのままで、他の採用比較フィールドに変更はありません。

[比較対象属性変更の根拠・前後値](../../results/sprint3/S3-20261229-02-negative/normal-attribute-change.json)。DB世代差による観測結果であり、採点元が値を変更した理由は追加調査していません。対応優先度の自動変更やリスク解消を意味しません。

DB欠落・metadata欠落・不正JSONはすべてTrivyが初回状態扱いで「--skip-db-update cannot be specified on the first run」と拒否しました。不正JSONについて独立したJSON解析エラー文を観測したとは記載しません。スキーマ不一致はLocal DB 1 / Expected 2で拒否しました。破損DBは自作SHA-256ゲートが拒否したため、破損DBに対するTrivy自身の動作はこのケースでは未検証です。

比較対象属性変更1件と、比較対象外References変更15 CVE（URL延べ追加41・削除20）は別集計です。Referencesは正規化比較の採点対象外ですが、変化を省略せず保存差分と下表で明示します。採点対象の定義・判定は変更しません。 A2の照合コマンドの保存時刻差は46.121秒です。原因は未確定で、DBコピー・ハッシュ検査を含む工程全体の時間でも正式な性能測定でもありません。再調査・再測定は行いません。

## 原本・既存環境の保護結果

正常系：[保護対象の実行前ハッシュ](../../results/sprint3/S3-20261229-01-normal/source-integrity-before.json)／[実行後ハッシュ](../../results/sprint3/S3-20261229-01-normal/source-integrity-after.json)。異常系：[保護対象の実行前ハッシュ](../../results/sprint3/S3-20261229-02-negative/protected-integrity-before.json)／[実行後ハッシュ](../../results/sprint3/S3-20261229-02-negative/protected-integrity-after.json)／[先行ケースのコピー不変確認](../../results/sprint3/S3-20261229-02-negative/case-copies-final-integrity.json)。

原本SBOM・新旧の基準DB・既存DBキャッシュ・正常系キャッシュと証跡は前後で一致しました。DB操作は各実行用の専用コピーだけです。DB自動更新抑止フラグを維持し、異常系のログにDB取得・更新イベントはありませんでした。追加ツール導入・既存環境の設定変更は行っていません。これはファイル保全と実行条件の確認であり、物理遮断・システム全領域の無変更証明ではありません。

[正常系の最終証跡ハッシュ一覧](../../results/sprint3/S3-20261229-01-normal/sha256sums.txt)／[異常系の最終証跡ハッシュ一覧](../../results/sprint3/S3-20261229-02-negative/sha256sums.txt)。正常系の実行中一覧は原記録として別名で保持し、プロセス終了後のログまで最終一覧へ封緘しました。

## 業務適用の見通し・利用条件・残存課題

確認範囲では、固定SBOMに対するDB更新影響の比較、搬入資材の完全性確認、旧DBへの復元手順、異常資材の受入検査の設計資料に活用できます。利用条件はTrivy 0.77.0、固定SBOM、新旧の固定Schema 2 DB、同一WSL2の独立キャッシュ、保存済み比較規則です。限定的な方式の確認であり、本番運用の一括承認ではありません。

未確認は別端末への搬入、物理的通信遮断と通信観測、署名による配布元の真正性、任意入力の検出精度、他版・他Schema・大規模入力、採点元の判断根拠、運用権限・監視・自動化です。SHA-256一致は完全性であり真正性を保証しません。既存ISS-03は限定解決（所有者承認済み）、ISS-04・ISS-09等の残課題は未完了のままです。

## 管理反映・所有者承認・正式Done

保存済み正常系3・異常系5の限定合格と第三者レビュー6項目の反映に基づき、所有者がSprint 3正式Done・G4限定達成・ISS-03限定解決を承認。期待値改訂1・原本証跡・過去履歴は不変。未検証事項はISS-04・05・06・09・11・12へProduct Backlogとして引継ぐ。追加調査・実機再検証・次Sprint着手は行わない。

承認記録日時：2026-12-29T05:22:22.994098+00:00。今回の公開は明示承認の範囲で行い、再調査・実機再検証・次Sprint着手は行いません。

## DRIVEの適用

| 力 | 今回の実施・制約 |
| --- | --- |
| D | G4・ISS-03、既存3 IDと正常系3・異常系5の計8ケース、固定SBOM・DB A/B・停止条件を実行前に確定した。 |
| I | 固定した実行時コードで専用コピー・コマンド・時刻・終了コード・SHA-256・正規化比較を記録した。 |
| V | 正常系の搬入／更新／復元、4件のTrivy拒否と1件のSHA-256拒否、保護対象の前後ハッシュ一致を実測した。 |
| E | 新旧DBの属性変更1件と、正規化の対象／対象外、生JSONの実行固有値、拒否層と業務適用の限界を分けて分析した。採点元の変更理由は未調査。 |
| R | 第三者レビュー指摘を文書と生成物へ反映した。期待値改訂1・原本・過去履歴を保全し、所有者の限定達成承認により正式Doneとする。追加調査・実機再検証・次Sprint着手は行わない。 |


## 第三者レビュー指摘と技術Tips

[TIP-06：DB鮮度と固定条件](../testing/issues.md#tip-06)／[TIP-07：A2の記録時間](../testing/issues.md#tip-07)／[TIP-08：拒否層](../testing/issues.md#tip-08)／[TIP-09：比較対象とReferences](../testing/issues.md#tip-09)。Trivy v0.77の公式参照先をTipsに併記します。今回は公式本文の再取得・再調査はせず、本文未確認の範囲は公式適合未判定のままです。

## Sprint Retrospective

### 成果

- 固定資材・期待値改訂1・比較規則に基づき、A→B→Aと異常系5件を証跡付きで評価できた。
- Trivy拒否4件と独自SHA-256ゲート拒否1件、属性差分とReferences差分、完全性と真正性を区別した。
- 正本からWiki・既存3シートExcelを生成し、第三者レビューを反映して限定達成の所有者承認を得た。

### 課題

- 同一WSL2専用キャッシュの限定結果であり、別端末・物理遮断・真正性・一般運用へ一般化できない。
- A2の46.121秒の原因は未確定で、DB鮮度基準と正式な性能評価も未整備。
- 概要の旧記述と公開コピーの絶対パス・証跡ハッシュの整合に注意が必要だった。

### 改善

- 概要・機能別評価・持越し状態まで正本の現状と揃え、限定範囲と残課題を先に示す。
- 次の検証を行う場合は対象／対象外属性・鮮度・計測区間・拒否層を実行前に明確化する。
- 匿名化は公開コピーだけに適用し、公開バイトに証跡ハッシュを再対応させる。残課題は既存Product Backlogで管理し、開始には別途承認を要する。

## Product Backlogへの引継ぎ

未検証事項は[既存課題一覧](../testing/issues.md)へ引継ぎます。ISS-04：物理遮断・通信観測、ISS-05：精度・採点根拠、ISS-06：A2の時間と性能、ISS-09：署名真正性、ISS-11：任意入力の完全性、ISS-12：他環境・他版・鮮度・運用設計。いずれも未着手。優先度・開始条件・必要承認・期待証跡は同じ正本で管理し、次Sprintの実作業には着手しません。

