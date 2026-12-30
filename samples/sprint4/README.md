# Sprint 4：ISS-11の自作入力と独立正解

作成日：2026-12-30。対象：TP-A-02-02-002、TP-A-06-03-001。状態：入力作成のみ、Trivy実行・機能判定は未検証。
正式な計画・期待値改訂・実績の管理正本は既存の`management/poc/achernar.json`であり、このフォルダーは入力資材である。今回は正本・Wiki・Excel・公開資材を更新していない。`fixture_revision`は資材の版であり、正本の期待値改訂番号ではない。

## モデルと独立性

[oracle.json](./oracle.json)は所有者指定モデルを入力やSBOMの解析結果から逆算せず固定した独立正解。Sprint 2の[oracle](../sprint2/oracle.json)と[freeze](../sprint2/freeze-v2.json)の分離を参考にした。パッケージ名はA〜Fに対して`aegis-a`〜`aegis-f`を使用し、実在パッケージの取得・導入は行わない。

| 部品 | 版 | 依存先 | 正解のlicense |
| --- | --- | --- | --- |
| A | 1.0.0 | C | MIT |
| B | 2.0.0 | C・E | Apache-2.0 |
| C | 3.0.0 | D | BSD-3-Clause |
| D | 1.2.0 | なし | MIT OR Apache-2.0（単一の複合式） |
| E | 1.1.0 | なし | 欠落（推定で補わない） |

直接依存はA・B、モデル全体は5部品4辺。root/fileラッパーとその辺はこの数に含めない。purlはPythonで`pkg:pypi/`、npmで`pkg:npm/`を用いる。入力は手書きの読取りfixtureで、Poetry/npmの依存解決結果ではない。Poetryのcontent-hashはSprint 2同様のゼロ埋めであり、整合済みlockの証明ではない。

## ケースと期待結果

| ケース | 区分 | 入力 | 期待部品／library間の辺 | licenseの比較範囲 |
| --- | --- | --- | --- | --- |
| [poetry](./poetry/expected.json) | 必須 | pyproject.toml＋poetry.lock 2.0 | A〜E：5／4、直接A・B | 公式非対応。Dの複合正解・Eの欠落とは別軸 |
| [npm-prod](./npm-prod/expected.json) | 必須 | package.json＋package-lock.json v3 | A〜E：5／4、F除外 | 既知単一3件＋複合D、欠落E |
| [npm-dev](./npm-dev/expected.json) | 必須 | npm-prodと同一バイト列、開発依存を含める設定 | A〜F：6／4、直接A・B・F | 上記＋FのMIT |
| [requirements-direct](./requirements-direct/expected.json) | 必須 | A・Bのexact pinのみ | A・B：2／0 | METADATAなし。既知licenseの入力不足 |
| [requirements-metadata](./requirements-metadata/expected.json) | 必須 | A〜Eのexact pin＋隔離METADATA 5件 | A〜E：5／0 | 既知単一3件＋複合D、欠落E |
| [cycle](./cycle/expected.json) | 探索 | Poetry、D→Aを追加 | A〜E：5／5、A→C→D→A | 公式非対応。停止・重複・辺保持は未検証 |
| [conditional](./conditional/expected.json) | 探索 | Poetry、B→Eに`sys_platform == 'win32'` | lock構造5／4、linuxの意味上4／3、win32は5／4 | 公式非対応。marker評価・保持は未検証 |

Fの版・licenseは所有者指定外の自作対照として1.0.0／MITに固定。FはrootのdevDependencyだけで、library間の辺を増やさない。npmの2入力には両方ともFを記載し、将来の実行時に`--include-dev-deps`の有無だけを変える。npmのlockに記載した`node_modules/…`はJSONキーであり、依存ディレクトリを作成していない。

requirements-directでモデルに比べC・D・Eと4辺が得られないこと、全5pinでも4辺が得られないことは、入力が持たない情報として説明する。全pinを直接依存と見なさず、部品列挙をグラフ網羅性の達成としない。METADATAはlicenseのみを持ち、`Requires-Dist`や実装コードは含めない。

条件付きケースはraw lockの構造正解と対象環境ごとの意味上の正解を併記した。`expected_detection`の5部品4辺を、linuxで有効な依存の正解と混同しない。Trivyがmarkerを評価するかは未検証であり、探索ケースの期待挙動を検証済み仕様として扱わない。

## expected.jsonの読み方

- `domain_oracle`：モデル全体の正解。入力にない推移部品・licenseも含む。
- `expected_detection`：入力方式と設定に応じた比較対象。`libraries`は識別情報のみ、licenseの取得期待は`licenses`を参照する。
- `licenses.*.oracle_kind`：`single`／`compound`／`missing`。Dの複合式とEの欠落を表す。
- `licenses.*.availability`：`available`／`officially_unsupported`／`input_absent`／`missing`。正解の種類と取得可能条件を別々に表す。
- `input.files_sha256`：ケースディレクトリ基準の相対パスとSHA-256。scan入力と、使用する隔離metadata／空の隔離領域をすべて含む。
- `execution`：すべて未実行・未検証、日時・終了コード・実機結果はnull。新規テストIDや実行履歴の登録ではない。

Dの式はORの意味を保持することが期待条件。両形式が同じlicense ID配列へ分解していても、それだけでOR保持の成功としない。Eの空欄やSPDXのNOASSERTIONを取得成功とせず、Poetryの公式非対応やrequirementsの入力不足とも混同しない。

## 隔離と比較条件

各ケースの`input/`だけを将来のscan rootとする。全体やケースディレクトリを走査して、別ケース・expected・metadataを混入させない。requirements-metadataはケース内の`metadata/`を将来の子プロセスの`VIRTUAL_ENV`に指定する。requirements-directは`metadata-empty/`を使用し、一致するMETADATAのない対照とする。いずれもvenvを作成・有効化したものではなく、空の隔離領域の`.keep`はハッシュ保存用である。今回、環境変数や既存環境は変更していない。

必須ケースは対象の部品・library間の辺に欠落0／余分0を期待し、既知licenseは式の意味を比較する。入力不足・非対応は理由付きで別記録し、モデル全体の網羅性合格へ読み替えない。CDXとSPDXをそれぞれ独立正解と照合し、生値、declared/concluded、root辺、未解決参照も別々に記録する。Schema適合やCLI終了コード0だけでは網羅性の合格としない。

公式資料の確認日・対象版・取得失敗も[references.json](./references.json)に記録した。対象はTrivy 0.77.0で、Pythonの[版固定資料](https://github.com/aquasecurity/trivy/blob/v0.77.0/docs/guide/coverage/language/python.md)とnpmの[版固定資料](https://raw.githubusercontent.com/aquasecurity/trivy/v0.77.0/docs/guide/coverage/language/nodejs.md)を参照する。複合式・循環・条件付き依存の実動作は公式保証としていない。

## 静的確認と保存

[freeze.json](./freeze.json)は自分自身を除く全ファイルのSHA-256と、ケース別の入力SHA-256を保持する。[static-check.json](./static-check.json)は実施した静的確認の日時・コマンド・終了コード・結果・制約を保存する。

```bash
python3 -B samples/sprint4/verify.py
```

[verify.py](./verify.py)は標準ライブラリだけでJSON/TOML、部品・辺、license原文、条件、入力ハッシュ、全体freezeを読み取り検査する。Trivy・DB・依存解決器は起動しない。`--content-only`はfreeze作成前の資材内容確認用である。ハッシュは完全性確認であり真正性の保証ではない。静的確認の成功をTrivyの機能試験合格に数えない。

今回の範囲はこのフォルダーの新規資材だけ。Trivy実行、DB取得、依存導入、Wiki・Excel更新、公開、Git操作は行っていない。追加実行は所有者の別途指示と実行前の計画・期待条件のレビューを必要とする。
