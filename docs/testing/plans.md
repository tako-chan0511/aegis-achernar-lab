# 個別テスト計画一覧

> 過去判定は履歴です。現在の機能評価は[総合評価](./index.md)・各計画ページを参照してください。DB初回取得の現在の判定は合格です。再試験を含め同一目的の1項目として集計します。

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `f25a2be52e760c025b669ee1b5dd961fc2ab1d4872b9a4d52c6df4923e67bb3a`。Sprint 2 Doneを維持。Sprint 3は同一WSL2専用キャッシュでの限定合格・第三者レビュー指摘反映済み・所有者承認済み（限定達成）。Sprint 3正式Done・公開承認済み。次Sprintには未着手。生成処理はPoCを実行しません。

## TP-A：SBOM・サプライチェーン管理

| 項目 | 内容 |
| --- | --- |
| 研究課題 | 台帳と脆弱性評価を分離し、入力・DBを固定して比較と優先度整理を再現できるか。 |
| 検証目的 | 台帳と脆弱性評価を分離し、入力・DBを固定して比較と優先度整理を再現できるか。 |
| 対象技術 | CycloneDX、SPDX、Trivy、CVE・CVSS・VEX、AIBOM |
| 検証範囲 | SBOM自動生成・形式比較・依存関係・脆弱性・DB搬入更新復元。モデル由来の台帳もAで主管。 |
| 評価基準 | 部品・版・purl・依存辺を正解と照合し欠落を記録。脆弱性は独立正解と採点元を示す。DB復元・更新差分をハッシュで追跡。 |
| 完了条件 | v0.1必須条件G1〜G4の対応項目に証跡・差異・利用制約・未達理由をそろえ、所有者が達成判断。VEX/AIBOMは探索項目で別判断。 |
| 位置付け | v0.1中心 |
| 主管と境界 | DB搬入はA、物理遮断条件・証跡規約はD。LLM品質・エージェント制御はB/Cに委譲。 |
| 9評価軸 | 機能性：台帳・形式・DB照合を正解と確認<br>精度：欠落・FP/FNを独立正解で比較。未検証<br>性能：入力規模・DB固定の反復時間。閾値未定<br>リソース：CPU・ピークメモリ未測定。GPUは対象外<br>セキュリティ：採点元・影響根拠・優先度。認可はD主管<br>閉域網適合性：同一WSL2専用キャッシュのDB搬入・更新・復元と拒否層を限定確認。別端末・完全閉域は未検証。物理遮断はDを参照。<br>拡張性：形式相互運用はA、API方式はCを参照<br>運用性：DB切替・監査証跡・保守条件。費用比較はD<br>再現性：Sprint 1の旧5フィールド同一DB比較と、Sprint 3の実行時コード・固定SBOM／DB・比較規則・ハッシュによるA→B→Aを区別して記録。 |
| 状態 | Sprint 2・3の限定実測結果を反映済み。Sprint 3は第三者レビュー指摘反映済み・所有者承認済み（限定達成）。計画全域の評価は未完了。Sprint 3は限定達成として正式Done。 |

## TP-B：ローカルLLM・SLM

| 項目 | 内容 |
| --- | --- |
| 研究課題 | 制限資源・閉域条件で、対象用途に必要な回答品質と推論性能を実現できるか。 |
| 検証目的 | 制限資源・閉域条件で、対象用途に必要な回答品質と推論性能を実現できるか。 |
| 対象技術 | ローカルLLM・SLM、MoE、ONNX Runtime、CPU・GPU推論 |
| 検証範囲 | モデル・推論方式比較、品質、性能、資源、モデル資材と利用条件。 |
| 評価基準 | 自作正解・禁止入力条件を固定して品質指標を測定。時間・スループット・ピーク資源・モデル版を記録。数値閾値は用途選定後にレビューする。 |
| 完了条件 | 選定用途の必須項目を合格とし、9評価軸の未測定・対象外と利用条件を報告。用途・閾値未選定の現在は完了不可。 |
| 位置付け | 探索・v0.1必須外の提案 |
| 主管と境界 | モデルの由来・ライセンス台帳はA、推論品質はB。エージェントのタスク成否はC。 |
| 9評価軸 | 機能性：用途別の推論機能。対象モデル未選定<br>精度：自作正解と回答・棄却指標。閾値未定<br>性能：応答時間・スループット・反復条件未定<br>リソース：CPU/GPU/ピークメモリと量子化版を固定。未検証<br>セキュリティ：モデル由来はA、入力保護・権限規範はD<br>閉域網適合性：モデル資材搬入・依存・再ロードをD隔離条件で評価<br>拡張性：推論APIとC連携の互換性。未検証<br>運用性：モデル更新・ライセンス・費用。比較基準未定<br>再現性：モデルハッシュ・シード・推論設定と許容差。未検証 |
| 状態 | 設計レビュー待ち |

## TP-C：AIエージェント・連携基盤

| 項目 | 内容 |
| --- | --- |
| 研究課題 | 権限境界と証跡を維持し、CLIの検証能力をAPI・ツールから再利用できるか。 |
| 検証目的 | 権限境界と証跡を維持し、CLIの検証能力をAPI・ツールから再利用できるか。 |
| 対象技術 | Python・FastAPI、API、MCP、AIエージェント・ワークフロー |
| 検証範囲 | v0.1はAPI化方式の整理。エージェント実行、MCP、ジョブ・タイムアウト・障害制御は段階的な探索。 |
| 評価基準 | 入力制限・同期非同期・ジョブ・証跡参照・権限境界・失敗時制御の方式と代替案を比較。実装の合格には別の結合証跡が必要。 |
| 完了条件 | G6のAPI化方式に設計根拠・制約・未検証をそろえる。方式整理の完了とAPI実装・エージェント実行の完了を別に判断。 |
| 位置付け | v0.1は方式整理／実装は探索 |
| 主管と境界 | ポリシーの規範はD、API/MCPへの適用・ツール動作はC。SBOM検出結果をCで重複集計しない。 |
| 9評価軸 | 機能性：API方式設計をv0.1対象。実装・MCPは探索<br>精度：タスク正解・ツール選択・誤実行率。未検証<br>性能：API/ジョブ時間・並列度と待ち時間。閾値未定<br>リソース：プロセス・ツール別資源。GPU推論自体はB<br>セキュリティ：Dの認可規範に基づく許可拒否・承認・入力制限<br>閉域網適合性：依存ツール資材と外部照会をD条件で評価<br>拡張性：API/MCP仕様版・タイムアウト・互換性<br>運用性：中断・再開・リトライ・ジョブ監査。未検証<br>再現性：同じシナリオと実行履歴・期待値改訂を保存 |
| 状態 | 設計レビュー待ち |

## TP-D：ガバナンス・信頼性・共通検証基盤

| 項目 | 内容 |
| --- | --- |
| 研究課題 | 証跡・権限・閉域条件を管理し、限定した結果から再現可能な利用判断を行えるか。 |
| 検証目的 | 証跡・権限・閉域条件を管理し、限定した結果から再現可能な利用判断を行えるか。 |
| 対象技術 | 再現性・監査、物理遮断試験、ポリシー・OPA（候補）、情報保護・認証認可、方式比較 |
| 検証範囲 | 共通の実行証跡・判定・再検証、完全閉域の確認方法、権限・監査・費用比較。 |
| 評価基準 | 遮断条件と通信観測を分離し、規則・期待値・証跡の対応を評価。環境起因と仕様上の制約、真正性と完全性を分ける。 |
| 完了条件 | G5の完全閉域想定の再現性に必要な証跡を確保し所有者が判断。他のガバナンス実装は探索項目として別の実行指示後に評価。 |
| 位置付け | v0.1は閉域再現性／他は探索 |
| 主管と境界 | A/B/Cを横断する基準の主管。各技術の実行結果は主管計画の項目を参照し複製しない。 |
| 9評価軸 | 機能性：規則・監査・遮断条件の実現。未検証<br>精度：正負の自作規則例の一致、誤許可・誤拒否<br>性能：制御・監査処理の付加時間。閾値未定<br>リソース：共通制御のCPU・メモリ。GPU直接評価はB<br>セキュリティ：認可・人間承認・情報保護・真正性。未検証<br>閉域網適合性：物理遮断・観測条件はD主管。DB試験はA参照<br>拡張性：ポリシー適用はCとの境界・互換性を確認<br>運用性：更新・監査・保守・費用の共通比較基準を固定<br>再現性：実行ID・時刻・コード入力資材ハッシュ・比較規約を評価 |
| 状態 | 設計レビュー待ち |

## Sprint 2：検証計画と実行状況 {#sprint-2-preparation}

| 項目 | 計画案 |
| --- | --- |
| テーマ | CycloneDX・SPDX・依存関係管理の比較検証 |
| 計画作成日 | 2026-12-28 |
| 状態 | Done（所有者承認済み） |
| Sprint Goal | Trivy 0.77.0と版固定した公式Schemaを用い、同じ自作・既存入力に対するCycloneDX 1.7／SPDX 2.3の構造適合、部品・依存辺・ライセンス表現の保持・欠落と入力条件の差を、証跡に基づいて説明できる状態にする。 |
| 対象ID | TP-A-02-03-001、TP-A-06-03-001、TP-A-02-02-002 |
| 補助証拠（重複集計しない） | TP-A-02-01-001、TP-A-02-01-002、TP-A-02-02-001 |
| 対象版 | Trivy 0.77.0（既存版）、CycloneDX JSON 1.7、SPDX JSON 2.3、JSON Schema Draft-07、Python 3.12.3、jsonschema 4.10.3。生成物の版フィールドは実行時にも照合し、想定外の版へ無断で基準を切り替えない。 |
| 範囲 | 対象はJSON形式のネイティブSBOM生成・公式Schema検証・部品／依存／ライセンス比較。パッケージのインストール・実行、DB取得・更新、脆弱性スキャン、Docker/GPU、完全なネットワーク物理遮断、全形式への相互変換、ライセンスの法的適合性評価は対象外。 |
| 期待値の扱い | 承認済み受入条件を実行前に改訂2として適用する。改訂1の期待値・既存観察・原本証跡は保持。期待値変更と再実行履歴を分離し、Schemaと網羅性、個別合否とSprint Goalを別評価する。 |

### Sprint Goalの評価（個別合否と別）

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 版固定の正式Schemaと全正負対照、SPDX生成・形式比較、固定グラフ3部品2辺、既知3licenseと欠落1件を確認。対象3 IDは改訂2で限定合格。回帰45件、3シートExcel・Wiki・HTMLの整合、PC/モバイル表示と実ダウンロードを確認し、承認済み受入条件を満たした。 |
| owner_decision | 所有者が受入基準の充足に基づきSprint Goal達成を承認。Sprint 2はDone。Achernar全体の完了判断とは別。 |

[実機検証の事実・差異分析・利用条件・実行証跡](../verification/sprint2-report.md)

### 現在のWSL2環境

| 確認項目 | 事実・制約 |
| --- | --- |
| 確認日 | 2026-12-28T06:01:33.650239+00:00 |
| 確認範囲 | 実機CLI4工程と独立正解比較・Schema対照を実行。既存環境の厳密format不足を対照で確認。 |
| 環境 | Ubuntu 24.04.3 LTS / WSL2 / x86_64 |
| 既存ツール | Trivy 0.77.0、Python 3.12.3、jsonschema 4.10.3、Draft7Validator、ローカルRefResolverを確認。Poetry/uv、CycloneDX CLI、spdx-toolsの追加導入を必須としない。 |
| 制約 | 専用venvのformat有効化を確認。一般的な完全性、性能、物理的通信遮断は未検証。 |
| 実施可否 | WSL2で対象3 ID・5観点の受入条件を確認。 |
| 必要な承認 | 指定6依存の専用venv導入を所有者が明示承認。追加依存・版変更は改めて承認が必要。 |

### 入力と独立正解の設計

| 入力ID | 入力 | 作成・利用方法 | 正解と制約 | 準備状況 |
| --- | --- | --- | --- | --- |
| I0 | 既存の解析専用requirementsと保存SBOM | samples/python/requirements.txtと既存CycloneDX 1.7の保存SBOMを読取り専用で使用。脆弱な実体はインストール・実行しない。Schema検証時はコピーをresults配下へ保存する。 | 固定入力の3ライブラリだけを基準とする。requirements単独から未記載の推移依存やライセンスを補完できるという期待は置かない。 | 実行前に固定済み。samples/sprint2/freeze-v2.jsonと独立正解oracle.json参照。 |
| I-LOCK | 自作の固定依存グラフ | レビュー後に自作pyproject.toml＋poetry.lock（lock-version 2.0）を作成する。aegis-alpha 1.0.0 → aegis-beta 1.0.0 → aegis-gamma 1.0.0。アプリからの直接依存はalphaだけ。Poetryやパッケージをインストール・実行しない。 | library集合3、library間の依存辺2（alpha→beta、beta→gamma）。出力を見て正解を作らず、入力と正解を実行前に版・SHA-256で固定する。依存解決器の正しさを評価する入力ではない。 | 実行前に固定済み。samples/sprint2/freeze-v2.jsonと独立正解oracle.json参照。 |
| I-LICENSE | 自作ライセンスmetadataと欠落対照 | レビュー後に自作requirementsと隔離したenv/lib/python3.12/site-packages内の.dist-info/METADATAを作成。既知3部品のLicense-ExpressionをMIT・Apache-2.0・BSD-3-Clauseとし、4番目はLicense情報欠落の対照。VIRTUAL_ENVは当該Trivy子プロセスだけに指定し、既存Python環境を変更しない。 | 既知3部品のライセンス識別子が保持され、欠落対照は空／NOASSERTION等の状態と理由を記録する。ライセンス未対応のPoetry入力へ取得成功を期待しない。自作ダミーmetadataの読取りであり、実在依存の利用権を認定しない。 | 実行前に固定済み。samples/sprint2/freeze-v2.jsonと独立正解oracle.json参照。 |
| I-SCHEMA | 公式Schema閉包と正負の対照 | CycloneDX 1.7の本体・spdx.schema.json・jsf-0.82.schema.json・cryptography-defs.schema.json、SPDX 2.3 Schemaを公式コミット・SHA-256で固定。レビュー後に正常な自作JSONと、bomFormat必須欠落・型違反・不正timestamp等の負例を用意する。 | 参照はローカルstoreだけで解決し、未取得参照や必須format未登録を検証成功としない。全対照の期待合否・エラー位置を先に固定する。 | 実行前に固定済み。samples/sprint2/freeze-v2.jsonと独立正解oracle.json参照。 |

### CycloneDXの正式Schema適合（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-02-03-001 |
| 公式資料ID | REF-CDX17-FIXED、REF-CDX17-DEFS、REF-CDX17-JSF、REF-CDX17-LICENSES、REF-JSONSCHEMA410 |
| 必要ツール | 専用venv：jsonschema 4.10.3、attrs 23.2.0、pyrsistent 0.20.0、six 1.16.0、rfc3339-validator 0.1.4、rfc3987 1.3.8。Draft7Validator＋全format有効。 |
| 入力ID | I0、I-SCHEMA |
| 実機手順 | 公式Schemaと参照先の取得元・コミット・SHA-256を照合する。、レビュー済みプロファイルでローカル参照だけを許可し、Schema自体の検査と正負対照を先に実行する。、コピーした保存SBOMと、後続の同版生成SBOMへ適用し、コマンド・終了コード・JSONパス・エラー内容を保存する。 |
| 受入条件（現行改訂へ適用） | 正常対照が成功し、必須項目欠落・型違反・不正timestamp等の負例が予定どおり失敗する。、CycloneDX 1.7の生成物が版固定Schemaに適合することを独立検証する。失敗時は差異・位置・利用制約を記録して未達とする。、必須formatを実際に検査できることを確認する。未登録format・未解決参照・JSON読取だけでは合格としない。 |
| 開始条件 | 計画・検証プロファイルのレビュー、厳密format検査不足の解消または明示的な範囲判断。追加依存の導入は事前承認。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 確認済み（限定条件） |
| result | 専用venvの承認済み固定6依存とpip check成功。5種類のformat登録、正常1・異常5のSchema対照、各formatの正常／異常対照が全成功。保存CDX3件・SPDX2件の正式Schemaエラー0。初回と同一freeze・期待値改訂2、Trivy生成の再実行なし。 |

### SPDX形式のSBOM生成（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-06-03-001 |
| 公式資料ID | REF-T077-SBOM、REF-SPDX23-FIXED、REF-CLI |
| 必要ツール | 既存Trivy 0.77.0、Python jsonschema 4.10.3。spdx-jsonを使用し、タグ値のテキスト形式とは混同しない。 |
| 入力ID | I-LOCK、I-LICENSE |
| 実機手順 | 正解付き入力を固定し、同じ入力に--format spdx-jsonを指定して新しい実行先へ生成する。、spdxVersion=SPDX-2.3、dataLicense、SPDXID、packages・relationships・externalRefsを読取り、SPDX 2.3 Schemaと識別子参照を検査する。、終了コード・stdout/stderr・JSON・版・入力と生成物のハッシュを保存する。 |
| 受入条件（現行改訂へ適用） | CLIが0で有効なJSONを生成し、spdxVersionはSPDX-2.3、dataLicenseはCC0-1.0である。、SPDX 2.3 Schema適合と、packages／relationships内IDの参照整合、入力のlibrary識別を確認する。、終了コード0だけを生成品質の合格や脆弱性なしの根拠にしない。 |
| 開始条件 | 計画レビュー・実行指示と自作入力／正解の固定。SPDX実出力版は未観測のため実行時に必ず照合。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 確認済み（限定条件） |
| result | SPDX-2.3、CC0-1.0、2入力のCLI0、SPDX Schemaエラー0、参照不整合0。 |

### CycloneDXとSPDXの比較（P1）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-06-03-001 |
| 公式資料ID | REF-T077-SBOM、REF-CDX17-FIXED、REF-SPDX23-FIXED、REF-SPDX23-REL、REF-SPDX23-PKG |
| 必要ツール | Trivy 0.77.0の2つのネイティブ出力と、Python標準ライブラリによる自作の正規化比較。比較コード自体の単体試験を技術評価と区別。 |
| 入力ID | I-LOCK、I-LICENSE |
| 実機手順 | 同一入力・同一ツール版・同一スキャナー設定でCycloneDX 1.7とSPDX 2.3を生成する。、libraryのname/version/purl、依存辺、既知license・欠落状態を入力の正解表へそれぞれ照合する。、CycloneDXのdependsOnとSPDXのDEPENDS_ONを同方向へ正規化する。root・CONTAINS・DESCRIBESはlibrary間依存と分け、対応表・除外根拠・差分を保存する。 |
| 受入条件（現行改訂へ適用） | 既知部品・version/purl・入力が持つlibrary間依存・license情報の保持／欠落を形式ごとに説明できる。、形式固有ID・UUID・時刻・document namespace、root／fileラッパーは理由付きで比較対象を分離し、生JSONも保持する。、既知情報の欠落・誤った依存を差分なしとして扱わない。licenseDeclaredとlicenseConcluded、空欄／NOASSERTIONの意味を混同しない。ネイティブ出力比較が対象で、相互変換ツールの検証は今回対象外。 |
| 開始条件 | 両形式の生成・Schema結果を確認し、正規化対象・許容差・除外理由を実行前に固定。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 確認済み（限定条件） |
| result | 同一入力の両形式でname/version/purl・依存辺・licenseが正解と一致。宣言／結論license、生値・欠落・ラッパーを分離。 |

### 推移的依存関係の検出（P1）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-02-02-002 |
| 公式資料ID | REF-T077-PY、REF-CDX17-FIXED、REF-SPDX23-REL |
| 必要ツール | Trivy 0.77.0、自己作成のpoetry.lock＋pyproject.toml、Python標準ライブラリ。Poetry実行・pip install不要。 |
| 入力ID | I0、I-LOCK |
| 実機手順 | requirements単独は記載された依存の列挙に限られるという基準を確認する。、I-LOCKの同一入力から2形式を生成し、直接alphaと推移beta/gamma、2本のlibrary間依存辺を正解と比較する。、部品の列挙と依存グラフの保持を別々に判定し、未対応・入力不足・検出欠落の原因を記録する。 |
| 受入条件（現行改訂へ適用） | I-LOCKの既知3libraryと2辺が両形式で保持され、余分なlibrary間依存がない。、requirementsの件数一致を推移的依存の網羅性と呼ばない。自作固定グラフの読取り範囲に結論を限定する。 |
| 開始条件 | 自作入力と独立正解のレビュー・版とハッシュ固定。未対応を推測で合格にしない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 確認済み（限定条件） |
| result | Poetry固定グラフの3library・alpha→beta→gammaの2辺が両形式で一致。依存解決器そのものの検証ではない。 |

### ライセンス情報の取得（P1）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-02-02-002 |
| 公式資料ID | REF-T077-PY、REF-T077-LIC、REF-SPDX23-PKG、REF-CDX17-LICENSES |
| 必要ツール | Trivy 0.77.0の標準licenseスキャナー、自作の隔離METADATA。--license-fullや外部依存導入は必須としない。 |
| 入力ID | I-LICENSE |
| 実機手順 | VIRTUAL_ENVを自作入力の隔離metadataへ子プロセス内だけ指定し、--scanners licenseで2形式を生成する。、既知3部品のLicense-Expressionと出力licenseを照合し、4番目の欠落対照が未知・未記載として区別されることを確認する。、抽出元・生値・正規化値・未知理由・警告と利用条件を保存し、依存ファイル形式ごとの対応差を説明する。 |
| 受入条件（現行改訂へ適用） | 既知3部品のMIT・Apache-2.0・BSD-3-Clauseが識別可能で、入力にないライセンスを別環境から混入させない。、欠落対照の空／NOASSERTION等を取得成功と数えず、欠落と理由を報告する。Poetry lock単独のライセンス取得は公式非対応条件として区別する。 |
| 開始条件 | 対象metadataの安全性・正解・環境分離をレビュー。既存venvや解析用の脆弱依存をインストール・変更しない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 確認済み（限定条件） |
| result | 隔離metadataの既知3license一致、未知1件は空欄/NOASSERTION。Poetry lock単独からのlicense取得は非対応条件として分離。 |

### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）

```text
承認済み実行。実引数・日時・終了コード・環境上書きはresults/sprint2/S2-20261228-01/execution.jsonに保存。
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output "$RUN_DIR/bom.cdx.json" "$INPUT_DIR"
```

```text
同じ入力・条件で--format spdx-json、出力先は"$RUN_DIR/bom.spdx.json"へ変更する。I-LICENSEではVIRTUAL_ENVを自作のmetadata領域へ子プロセス内だけ指定する。
```

```text
自作runner・独立正解・正負対照を固定し実行。自作比較器の単体試験はTrivy技術評価と別集計。
```

### 開始条件とSprint完了条件

| 区分 | 条件 |
| --- | --- |
| 実行開始 | 計画・実機開始と指定6依存の専用venv導入は所有者承認済み。版変更・追加導入は改めて事前承認。、対象3項目の適用条件・期待値改訂をレビューし、現在の判定・過去41観察を保全。、自作入力と正解、出力／正規化仕様、コード・ツール・Schema版・全参照のハッシュを実行前に固定。、厳密format検証の不足を解消する方針と、必要な追加依存の版・導入範囲を事前承認。、独立キャッシュと新規results実行先、コマンド・時刻・上位／工程終了コード・失敗時生成物を保存する手順を確認。 |
| 実機検証後の完了条件 | 正式Schemaの正負対照と生成物検証、SPDX生成、形式比較、推移依存、ライセンスの5観点に独立した根拠・実行ID・結果・差異・利用制約をそろえる。、既存3テストIDの各受入条件を満たす。複数観点を含む項目は一部成功だけで合格にせず、未達・証拠不足を残して所有者へ報告する。、入力・ツール／DB使用有無・コード版・Schema閉包・生成物・比較設定・日時・コマンド・終了コード・SHA-256を保存し、再現条件を説明できる。、DRIVEのV（確認事実）とE（差異・原因）を分け、期待値自体の誤りも理由と改訂を残す。許可された改善・再試行は元履歴を残す。、共通JSONから3シートExcel・Wikiを生成し、単体試験・ビルド・リンク・全実セルと表示データ・HTMLの突合、ローカル表示・ダウンロードを確認する。、G2のSPDX比較に関する判断材料をそろえる。全Achernar・完全閉域・精度全般の完了を自動宣言せず、未達条件を隠してSprint完了扱いしない。 |

### DRIVEと9評価軸

| 力 | 適用 |
| --- | --- |
| D | 形式間で何が保持・欠落するかを研究課題として固定し、対象3 IDと5観点の範囲を定める。 |
| I | 固定入力・独立正解・2形式生成・ハッシュ・工程終了コード・対照検証・比較を自作runnerで自動化。 |
| V | CLI結果、Schemaと対照、部品・依存辺・licenseの観測値を保存する。 |
| E | 仕様差、入力不足、実装制約、環境・検証器不足、期待値の不備を区別して分析する。 |
| R | 固定6依存を承認後に隔離導入し、同一freeze・期待値改訂2で厳密Schemaを再検証。初回失敗と今回成功を両方保存。 |

| 評価軸 | 対象・対象外の理由と見直し条件 |
| --- | --- |
| 機能性 | 対象3 IDの生成・Schema・比較を評価。 |
| 精度 | 既知の自作グラフ・license正解に限定して欠落と誤検出を確認。一般的な検出精度へ拡張しない。 |
| 性能 | 対象外：正式ベンチマークは含めない。将来の入力規模・許容時間選定時に見直す。実行時刻は来歴として保存。 |
| リソース | 対象外：CPU/メモリ/GPU負荷測定は含めない。負荷要件が定まった段階で別途見直す。 |
| セキュリティ | 脆弱な実体は導入・実行せず、公開・自作データだけを解析する。脆弱性検出・法的評価は今回対象外。 |
| 閉域網適合性 | DB更新・外部参照取得を抑止した検証条件を記録。物理遮断・通信観測の試験は対象外で、G5の合格へ流用しない。 |
| 拡張性 | CycloneDX/SPDXの相互運用上の保持・欠落を確認。API/MCP・全形式変換は対象外。 |
| 運用性 | 工程の終了コード・失敗理由・未生成物・利用条件を保存する。 |
| 再現性 | 版固定資料・入力・正解・コード・Schema閉包・比較設定をハッシュと実行IDへ対応付ける。 |

### 公式資料・対象版・確認日

| 参照ID | 公式資料 | 対象版・確認日 | 確認した範囲 | 本文SHA-256 |
| --- | --- | --- | --- | --- |
| REF-CLI | [保存参照](../../results/trivy-sbom-help.txt) | Trivy 0.77.0／2026-12-26 | fs/sbomの保存CLIヘルプ | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-T077-PY | [公式資料](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/coverage/language/python.md) | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d／2026-12-28（公式GitHub版固定本文を確認） | Python：入力別の推移的依存・依存グラフ・ライセンス対応とMETADATA条件 | 2dc1127da48c028c614509b9d5f86ea242e7d77c2bbacd575fa606959c68b968 |
| REF-T077-LIC | [公式資料](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/scanner/license.md) | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d／2026-12-28（公式GitHub版固定本文を確認） | 標準のライセンス検出とfull検出の違い。今回はmetadata抽出を対象とする | 802e236c6292f9c34ca961a17aa2eca167dd9194794afe39f520442c613c9b17 |
| REF-T077-SBOM | [公式資料](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/supply-chain/sbom.md) | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d／2026-12-28（公式GitHub版固定本文を確認） | CycloneDX/SPDXの生成形式・CLI指定。文書内の出力例を現版の実機結果と混同しない | 9f729a8f1af3786a0ad79325ec84314803f1bed1b0eb4d57ac99be0c92e3ba28 |
| REF-CDX17-FIXED | [公式資料](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/bom-1.7.schema.json) | CycloneDX 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e／2026-12-28（公式Schema本文を確認。SBOM検証は未実施） | 正式JSON Schema、JSON Schema Draft-07。参照閉包・format検査は別途明示 | df472ef4aaf593904c479293723a1a5c191d6672715c93b3c0b5c318f3914221 |
| REF-SPDX23-FIXED | [公式資料](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/schemas/spdx-schema.json) | SPDX 2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7／2026-12-28（公式Schema本文を確認。SBOM検証は未実施） | SPDX 2.3の正式JSON Schema。Schema適合と意味上の完全性を区別 | 239208b7ac287b3cf5d9a9af23f9d69863971102a5e1587a27a398b43490b89b |
| REF-CDX17-DEFS | [公式資料](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/cryptography-defs.schema.json) | CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e／2026-12-28（公式本文・参照閉包を確認） | CycloneDX 1.7の参照Schema：cryptography-defs.schema.json | 018ea7f78b5208ec647cfd10f669cc9c26aba6aceb79c4da7f9c0ef4c99b60de |
| REF-CDX17-JSF | [公式資料](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/jsf-0.82.schema.json) | CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e／2026-12-28（公式本文・参照閉包を確認） | CycloneDX 1.7の参照Schema：jsf-0.82.schema.json | 8bae002c25e723db7ee1f26afde680ae1a2b1a8f6b4b4b0fd65dc3becb090aae |
| REF-CDX17-LICENSES | [公式資料](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/spdx.schema.json) | CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e／2026-12-28（公式本文・参照閉包を確認） | CycloneDX 1.7の参照Schema：spdx.schema.json | 54a6288292bc6c90b0d3952f5f939f17436fa76704ffe68a46e5b78539c7cc1b |
| REF-JSONSCHEMA410 | [公式資料](https://python-jsonschema.readthedocs.io/en/v4.10.3/validate/) | jsonschema 4.10.3（現在の導入版）／2026-12-28（版固定公式文書を確認） | Draft7Validator、RefResolver、FormatChecker。未登録formatは厳密検査の成功根拠にしない | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-SPDX23-REL | [公式資料](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/chapters/relationships-between-SPDX-elements.md) | SPDX v2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7／2026-12-28（公式版固定本文を確認） | SPDX 2.3：関係の型・方向 | e2a917031ac013422d4c2a350343682f64e917602537641b84791eb639b76f98 |
| REF-SPDX23-PKG | [公式資料](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/chapters/package-information.md) | SPDX v2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7／2026-12-28（公式版固定本文を確認） | SPDX 2.3：パッケージ識別・purl・宣言ライセンスと結論ライセンス | 100080d1bd421b014e49dc2e6bfea7d56bc8d112065f2586b54b7f4b373ebe08 |

S2-20261228-02-schemaで厳密format・正式Schemaの再検証が成功。pip check終了0。初回失敗を保持し、対象3件が限定合格、5観点の受入条件を確認。Sprint Goalは技術的達成、所有者の最終判断待ち。 所有者がSprint Goal達成を承認しSprint 2をDoneとした。次Sprintは計画案のレビュー待ち。

## Sprint 3：検証計画と実行状況 {#sprint-3-preparation}

| 項目 | 計画案 |
| --- | --- |
| テーマ | G4・ISS-03：脆弱性DBの搬入・更新・復元 |
| 計画作成日 | 2026-12-28 |
| 状態 | Done（所有者承認済み・限定達成） |
| Sprint Goal | Trivy 0.77.0とSprint 1の保存SBOMを固定し、専用キャッシュにおけるDB搬入の完全性と照合、異なる世代への更新差分、旧DBと更新前結果への復元、欠落・破損資材の拒否を証跡で説明できる状態を目指す。G4の達成判断は検証と所有者レビュー後に行う。 |
| 対象ID | TP-A-04-03-001、TP-A-04-03-002、TP-A-04-03-003 |
| 補助証拠（重複集計しない） |  |
| 対象版 | Trivy 0.77.0（既存確認済み版）、Sprint 1保存CycloneDX 1.7 SBOM、旧DB Aと新DB Bはmetadata Version 2。DBパス・SHA-256・metadataは資材表で固定。Schema番号の一致だけでTrivyの読取り互換性・照合成功を確認済みとしない。 |
| 範囲 | 同一WSL2の専用キャッシュで、固定SBOM・Trivy 0.77.0・DB A/Bを用いた正常系3・異常系5を実測した限定検証。別端末搬入・完全閉域・物理遮断・署名真正性・任意入力への一般化は未検証。所有者の限定達成承認に基づき正式Doneとし、管理反映・検査・公開のみを実施する。追加調査・実機再検証・次Sprint着手は行わない。 |
| 期待値の扱い | 実行前に確定した正常系3＋異常系5（計8）の条件を、各実行のplan-snapshot／freezeへ固定済み。既存3テストIDの期待値本文・改訂1は変更せず、原本証跡と旧履歴を保持して今回の観察を追記する。個別の限定合格、Sprint Goalの評価、G4の正式完了は別に管理する。 |

### Sprint Goalの評価（個別合否と別）

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 正常系3（A→B→A）・異常系5の全8ケースの期待条件を保存済み証跡で確認。Trivy 0.77.0・固定SBOM・固定DB A/B・同一WSL2専用キャッシュに限る限定達成。計画A全域や本番運用への一般化は未承認。 |
| owner_decision | 所有者がSprint 3の限定達成と正式Doneを承認。G4は限定達成、ISS-03は限定解決。未検証事項はProduct Backlogへ引継ぎ、次Sprintには着手しない。 |

[実機検証の事実・差異分析・利用条件・実行証跡](../verification/sprint3-report.md)

### 現在のWSL2環境

| 確認項目 | 事実・制約 |
| --- | --- |
| 確認日 | 2026-12-29（保存済み準備記録の反映。今回の環境再検証なし） |
| 確認範囲 | 保存済み正常系・異常系の実行記録を反映。Trivy 0.77.0、同一WSL2の専用コピー・専用キャッシュで実行。今回は追加調査・再検証をしていない。 |
| 環境 | WSL2（既存研究環境を想定。搬入先は専用キャッシュで模擬） |
| 既存ツール | 実行記録でTrivy 0.77.0を確認。Python標準ライブラリだけで記録・比較・SHA-256検査を実施。追加依存・環境設定変更はなし。 |
| 制約 | 別端末、物理的通信遮断、署名による真正性、任意入力の検出精度・DB更新元の判断の正しさ、本番運用全般は未確認。 |
| 実施可否 | 期待値改訂1を維持。全8ケースは同一WSL2専用キャッシュの限定合格。所有者がSprint 3の限定達成と正式Doneを承認。 |
| 必要な承認 | 所有者が限定達成を明示承認し、Product Backlog引継ぎ・第三者レビュー・Retrospectiveの正本反映、整合性・匿名化検査後の公開を指示。 正常系3・異常系5の過去の個別実行承認と証跡を保持し、今回実機再検証は行わない。 |

### 入力と独立正解の設計

| 入力ID | 入力 | 作成・利用方法 | 正解と制約 | 準備状況 |
| --- | --- | --- | --- | --- |
| S3-SBOM | Sprint 1の保存SBOM（読取り専用） | results/sprint1/20261226T080728.845966Z/sbom.cdx.json を固定入力とする。計画作成時SHA-256: fa670b08f3a4393b52c17af21f5d78f2fb6864699c9396319efb64d31a30ffad。原本を上書きせず実行用コピーを用いる。 | 全工程で同一SBOMハッシュを維持。更新前の旧DB照合結果を復元時の独立した比較基準として保全する。Sprint 1の23件を別世代DBの期待件数として固定しない。 | 実行前に資材・条件を固定し、8ケースの保存済み実測結果を反映済み。現在は所有者承認済み（限定達成）。 |
| S3-OLD | 旧DBの搬入資材と更新前ベースライン | A：固定済み資材表のDB本体とmetadataを一組で使用する。基準キャッシュは読取り専用で保全し、実行承認後に専用作業キャッシュへコピーする。 | 読取り専用の旧DB資材マニフェストと、そのDBによる固定SBOM照合生JSON／正規化結果を正解とする。DB実体がない場合は開始不可とし、未保全DBを推測で再構成しない。 | 実行前に資材・条件を固定し、8ケースの保存済み実測結果を反映済み。現在は所有者承認済み（限定達成）。 |
| S3-NEW | 異なる更新世代の新DB | B：固定済み資材表のDB本体とmetadataを一組で使用する。基準キャッシュは読取り専用で保全し、実行承認後に専用作業キャッシュへコピーする。 | 同じSBOM・同じTrivy・同じ照合条件で旧／新DBを比較する。差分が0でも、DB世代が異なることと比較の完全性を確認できれば更新差分確認として成立する。 | 実行前に資材・条件を固定し、8ケースの保存済み実測結果を反映済み。現在は所有者承認済み（限定達成）。 |
| S3-NEG | 専用コピーによる異常系5ケース | 基準資材Aから独立した専用コピーを作り、確定した5つの異常入力・拒否層を検証済み。原本・新旧DB・既存キャッシュは保全。今回、コピー作成・入力改変・再実行は行わない。 | 所有者指定の拒否層で採点する。DB本体欠落・metadata欠落・不正JSON・Schema不一致はTrivyエラー、DB本体破損はSHA-256検査で拒否しTrivy未起動。補助検査の拒否とCLIエラーを混同しない。 | 実行前に資材・条件を固定し、8ケースの保存済み実測結果を反映済み。現在は所有者承認済み（限定達成）。 |

### 固定DB資材 A：旧DB

| 項目 | 保存記録に基づく固定値 |
| --- | --- |
| キャッシュ | .cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/old-cache |
| DB本体 | .cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/old-cache/db/trivy.db |
| DB SHA-256 | 2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5 |
| DBサイズ（bytes） | 1996828672 |
| metadata | .cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/old-cache/db/metadata.json |
| metadata SHA-256 | b151020345dca1b5f219ed9197df35ee1e63985c9a2cb45a42c145a1fd471cbb |
| 準備記録日時 | 2026-12-28T23:57:09.262607+00:00 |
| 来歴 | Sprint 1保存DBの専用コピー（元DBとの一致は準備記録で確認） |
| 記録元（配信リンクではない） | .cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/verification.json |
| 記録元 SHA-256 | a97ec0fcfd7b03530f4f722e5018a14d97107a5c091db7664ef94c67375eafe7 |
| 状態 | 固定資材による同一WSL2専用キャッシュの限定検証済み。原本保全・所有者承認済み（限定達成）。 |

```json
{
  "Version": 2,
  "NextUpdate": "2026-12-27T01:21:17.553550786Z",
  "UpdatedAt": "2026-12-26T01:21:17.553551056Z",
  "DownloadedAt": "2026-12-26T08:08:10.091715294Z"
}
```

### 固定DB資材 B：新DB

| 項目 | 保存記録に基づく固定値 |
| --- | --- |
| キャッシュ | .cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/download-cache |
| DB本体 | .cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/download-cache/db/trivy.db |
| DB SHA-256 | 36ea95714a583027decfa3a83e43a4e93aee17b8940f11acd0973f6490466431 |
| DBサイズ（bytes） | 1995264000 |
| metadata | .cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/download-cache/db/metadata.json |
| metadata SHA-256 | 54d709b1773c002d5ad803dbf38e3cf04e04c5f88a4fd76056ec474cc56a0f0d |
| 準備記録日時 | 2026-12-29T00:49:51.312374+00:00 |
| 来歴 | mirror.gcr.io/aquasec/trivy-db:2／timeout 15m／1回の取得成功 |
| 記録元（配信リンクではない） | .cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/download-mirror-1-result.json |
| 記録元 SHA-256 | 016da9dc7d9593c4e14a3b32628a6f95bdb9c08ce76077a8e9f9e9b4d034bbd8 |
| 状態 | 固定資材による同一WSL2専用キャッシュの限定検証済み。原本保全・所有者承認済み（限定達成）。 |

```json
{
  "Version": 2,
  "NextUpdate": "2026-12-29T19:13:12.21406611Z",
  "UpdatedAt": "2026-12-28T19:13:12.21406638Z",
  "DownloadedAt": "2026-12-29T00:49:49.300304893Z"
}
```

### A→B→Aの照合条件（実測結果反映済み）

| 工程 | 資材 | 対象ID | 専用作業キャッシュ | 手順 | 受入条件 | 状態 |
| --- | --- | --- | --- | --- | --- | --- |
| A1：更新前：旧DBの搬入・基準照合 | A | TP-A-04-03-001 | .cache/sprint3-db/validation/<RUN_ID>/active-cache | 基準資材Aと固定SBOMのハッシュを確認する。原本・準備用old-cache・download-cacheは変更しない。、空の専用active-cache/dbへAのDB本体とmetadataをコピーし、両SHA-256一致を確認して固定コマンドで照合する。、A1の生JSON・終了コード・ログ・DB情報・正規化結果とそのハッシュを保存し、A2の比較基準として保全する。 | 資材AのDB本体・metadataのSHA-256一致、照合CLI終了0、正規化処理が成功。、A1は今回新たに測定する基準。Sprint 1の件数23を一般的な正解件数とせず、CLI 0を脆弱性なしと判断しない。 | 同一WSL2専用キャッシュで限定合格（所有者承認済み（限定達成）） |
| B：更新後：新DBの差分照合 | B | TP-A-04-03-002 | .cache/sprint3-db/validation/<RUN_ID>/active-cache | A1の生JSON・正規化結果と、基準資材Aを保全する。、Bの存在・両ファイルのハッシュ・metadata Versionを検査してから、停止中の同じactive-cache/dbだけをB一式に置き換える。旧DBを混在させない。、同一Trivy・同一SBOM・同一オプションで照合し、A1→Bの追加・削除・属性変更・件数とDB世代差を保存する。 | BのDB本体・metadata SHA-256一致、照合CLI終了0。DB世代と本体ハッシュがAと異なることを確認する。、新旧の照合差分0も有効な観測。差分が必ず発生することは合格条件にしない。差分理由の不明点は未確定とする。 | 同一WSL2専用キャッシュで限定合格（所有者承認済み（限定達成）） |
| A2：復元後：旧DBへの復帰・一致確認 | A | TP-A-04-03-003 | .cache/sprint3-db/validation/<RUN_ID>/active-cache | Bの生JSON・正規化結果と基準資材Aを保全する。、停止中の同じactive-cache/dbからB一式を除去し、基準資材AのDB本体とmetadataを再配置する。新旧を混在させない。、A2のDB本体・metadataと固定SBOMのハッシュを確認し、同一条件で照合する。、A1とA2の正規化結果ハッシュ・全比較対象を照合し、差分0を確認する。 | 旧DB本体・metadata・SBOMのハッシュがA1と一致し、照合CLI終了0。、A1=A2の正規化結果完全一致。生JSONの実行固有値によるバイト差と検出内容の一致は分けて保存する。 | 同一WSL2専用キャッシュで限定合格（所有者承認済み（限定達成）） |

### 正常系・異常系の件数と適用範囲

| 項目 | 確認状況 |
| --- | --- |
| status | 5ケースの指定拒否層を確認・所有者承認済み（限定達成） |
| normal_case_count | 3 |
| negative_case_count | 5 |
| total_case_count | 8 |
| source | 2026-12-29の所有者訂正・指定条件。正常系3＋異常系5＝計8。 |
| decision | 正常系3＋異常系5の計8を実測。異常系の前4件はTrivyエラー（各終了1）、DB破損はSHA-256検査で拒否（終了1、Trivy未起動）。期待した拒否の確認として限定合格。所有者が限定達成としてSprint 3正式Doneを承認。 |
| execution_authorized | True |

### 異常系5ケース（全てTP-A-04-03-001、実測結果反映済み）

各ケースは正常系と分離した専用コピーを使用し、DB自動更新は禁止します。前4ケースのTrivyエラーと、DB破損のSHA-256検査による拒否を分けて採点します。

#### trivy.db欠落

| 項目 | 確定した計画条件 |
| --- | --- |
| 対応ID | TP-A-04-03-001 |
| 専用コピー | .cache/sprint3-db/validation/<RUN_ID>/negative/db-missing-cache |
| 異常入力 | 専用コピー内のdb/trivy.dbだけを除去し、正常なmetadata.jsonは保持する。 |
| 期待する拒否層 | Trivyエラー |
| Trivy起動予定 | True |
| 手順 | 実行承認後に基準資材Aからケースごとに独立した使い捨てコピーを作成する。コピー前に元資材の固定ハッシュを検査し、意図した欠落・変更だけをケース用マニフェストへ記録する。原本・old-cache・download-cache・正常系active-cacheは変更しない。、専用コピー内のdb/trivy.dbだけを除去し、正常なmetadata.jsonは保持する。、Trivy CLIを起動し、欠落DBに対する非ゼロ終了とエラーを保存する。、DB自動更新は禁止。Trivyを呼ぶ4ケースは固定SBOMと既存照合テンプレートを使い、--offline-scan --skip-db-update --skip-java-db-update --disable-telemetry --skip-version-checkを維持する。DB取得・フォールバック取得・自動修復・再試行は行わない。この条件は物理的通信遮断の証明ではない。 |
| 受入条件 | Trivy CLIを起動し、欠落DBに対する非ゼロ終了とエラーを保存する。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、前4ケースは意図した異常をTrivyへ渡す試験。正常資材用の事前ハッシュ／存在検査による拒否だけで、Trivyエラーの成功へ読み替えない。 |
| 状態 | 指定した拒否層で限定合格（所有者承認済み（限定達成）） |

#### metadata.json欠落

| 項目 | 確定した計画条件 |
| --- | --- |
| 対応ID | TP-A-04-03-001 |
| 専用コピー | .cache/sprint3-db/validation/<RUN_ID>/negative/metadata-missing-cache |
| 異常入力 | 専用コピー内のdb/metadata.jsonだけを除去し、正常なtrivy.dbは保持する。 |
| 期待する拒否層 | Trivyエラー |
| Trivy起動予定 | True |
| 手順 | 実行承認後に基準資材Aからケースごとに独立した使い捨てコピーを作成する。コピー前に元資材の固定ハッシュを検査し、意図した欠落・変更だけをケース用マニフェストへ記録する。原本・old-cache・download-cache・正常系active-cacheは変更しない。、専用コピー内のdb/metadata.jsonだけを除去し、正常なtrivy.dbは保持する。、Trivy CLIを起動し、metadata欠落に対する非ゼロ終了とエラーを保存する。、DB自動更新は禁止。Trivyを呼ぶ4ケースは固定SBOMと既存照合テンプレートを使い、--offline-scan --skip-db-update --skip-java-db-update --disable-telemetry --skip-version-checkを維持する。DB取得・フォールバック取得・自動修復・再試行は行わない。この条件は物理的通信遮断の証明ではない。 |
| 受入条件 | Trivy CLIを起動し、metadata欠落に対する非ゼロ終了とエラーを保存する。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、前4ケースは意図した異常をTrivyへ渡す試験。正常資材用の事前ハッシュ／存在検査による拒否だけで、Trivyエラーの成功へ読み替えない。 |
| 状態 | 指定した拒否層で限定合格（所有者承認済み（限定達成）） |

#### metadata.json不正JSON

| 項目 | 確定した計画条件 |
| --- | --- |
| 対応ID | TP-A-04-03-001 |
| 専用コピー | .cache/sprint3-db/validation/<RUN_ID>/negative/metadata-invalid-json-cache |
| 異常入力 | 専用コピー内のmetadata.jsonを単一の開き波括弧「{」のみの不正JSONへ置き換える。DB本体は正常なまま保持する。 |
| 期待する拒否層 | Trivyエラー |
| Trivy起動予定 | True |
| 手順 | 実行承認後に基準資材Aからケースごとに独立した使い捨てコピーを作成する。コピー前に元資材の固定ハッシュを検査し、意図した欠落・変更だけをケース用マニフェストへ記録する。原本・old-cache・download-cache・正常系active-cacheは変更しない。、専用コピー内のmetadata.jsonを単一の開き波括弧「{」のみの不正JSONへ置き換える。DB本体は正常なまま保持する。、Trivy CLIを起動し、JSON読取りに対する非ゼロ終了とエラーを保存する。、DB自動更新は禁止。Trivyを呼ぶ4ケースは固定SBOMと既存照合テンプレートを使い、--offline-scan --skip-db-update --skip-java-db-update --disable-telemetry --skip-version-checkを維持する。DB取得・フォールバック取得・自動修復・再試行は行わない。この条件は物理的通信遮断の証明ではない。 |
| 受入条件 | Trivy CLIを起動し、JSON読取りに対する非ゼロ終了とエラーを保存する。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、前4ケースは意図した異常をTrivyへ渡す試験。正常資材用の事前ハッシュ／存在検査による拒否だけで、Trivyエラーの成功へ読み替えない。 |
| 状態 | 指定した拒否層で限定合格（所有者承認済み（限定達成）） |

#### DBスキーマ不一致

| 項目 | 確定した計画条件 |
| --- | --- |
| 対応ID | TP-A-04-03-001 |
| 専用コピー | .cache/sprint3-db/validation/<RUN_ID>/negative/schema-mismatch-cache |
| 異常入力 | 専用コピー内のmetadata.jsonのVersionだけを正常値2から1へ変更する。他のmetadataフィールドとDB本体は保持する。 |
| 期待する拒否層 | Trivyエラー |
| Trivy起動予定 | True |
| 手順 | 実行承認後に基準資材Aからケースごとに独立した使い捨てコピーを作成する。コピー前に元資材の固定ハッシュを検査し、意図した欠落・変更だけをケース用マニフェストへ記録する。原本・old-cache・download-cache・正常系active-cacheは変更しない。、専用コピー内のmetadata.jsonのVersionだけを正常値2から1へ変更する。他のmetadataフィールドとDB本体は保持する。、Trivy CLIを起動し、対象Schemaと異なるVersionに対する非ゼロ終了とエラーを保存する。、DB自動更新は禁止。Trivyを呼ぶ4ケースは固定SBOMと既存照合テンプレートを使い、--offline-scan --skip-db-update --skip-java-db-update --disable-telemetry --skip-version-checkを維持する。DB取得・フォールバック取得・自動修復・再試行は行わない。この条件は物理的通信遮断の証明ではない。 |
| 受入条件 | Trivy CLIを起動し、対象Schemaと異なるVersionに対する非ゼロ終了とエラーを保存する。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、前4ケースは意図した異常をTrivyへ渡す試験。正常資材用の事前ハッシュ／存在検査による拒否だけで、Trivyエラーの成功へ読み替えない。 |
| 状態 | 指定した拒否層で限定合格（所有者承認済み（限定達成）） |

#### trivy.db破損

| 項目 | 確定した計画条件 |
| --- | --- |
| 対応ID | TP-A-04-03-001 |
| 専用コピー | .cache/sprint3-db/validation/<RUN_ID>/negative/db-corrupted-cache |
| 異常入力 | 専用コピー内のtrivy.dbの先頭1バイトだけを反転する。metadata.jsonは正常なまま保持する。 |
| 期待する拒否層 | SHA-256検査で拒否 |
| Trivy起動予定 | False |
| 手順 | 実行承認後に基準資材Aからケースごとに独立した使い捨てコピーを作成する。コピー前に元資材の固定ハッシュを検査し、意図した欠落・変更だけをケース用マニフェストへ記録する。原本・old-cache・download-cache・正常系active-cacheは変更しない。、専用コピー内のtrivy.dbの先頭1バイトだけを反転する。metadata.jsonは正常なまま保持する。、正常資材AのDB本体SHA-256と比較し、不一致をSHA-256検査で非ゼロ拒否する。Trivy CLIは起動しない。、DB自動更新は禁止。Trivyを呼ぶ4ケースは固定SBOMと既存照合テンプレートを使い、--offline-scan --skip-db-update --skip-java-db-update --disable-telemetry --skip-version-checkを維持する。DB取得・フォールバック取得・自動修復・再試行は行わない。この条件は物理的通信遮断の証明ではない。 |
| 受入条件 | 正常資材AのDB本体SHA-256と比較し、不一致をSHA-256検査で非ゼロ拒否する。Trivy CLIは起動しない。、正常な照合成功として扱わず、拒否層・工程・終了コード・stdout／stderrとエラー内容を保存する。、DB自動更新・取得を行わず、元資材と他ケースのDBが不変であることを確認する。、DB本体の不一致ハッシュ・期待ハッシュ・検査器非ゼロ終了と、Trivy未起動を保存する。 |
| 状態 | 指定した拒否層で限定合格（所有者承認済み（限定達成）） |

### DB搬入：ハッシュ一致・照合・異常拒否（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-04-03-001 |
| 公式資料ID | REF-TRIVY、REF-CLI、REF-AIR、REF-T077-AIR、REF-T077-SBOM |
| 必要ツール | Trivy 0.77.0、既存Python標準ライブラリの補助処理（未実装）。固定SBOM、DB本体／metadata／マニフェスト、実行ログ。 |
| 入力ID | S3-SBOM、S3-OLD、S3-NEG |
| 実機手順 | 基準資材Aと固定SBOMのハッシュを確認する。原本・準備用old-cache・download-cacheは変更しない。、空の専用active-cache/dbへAのDB本体とmetadataをコピーし、両SHA-256一致を確認して固定コマンドで照合する。、A1の生JSON・終了コード・ログ・DB情報・正規化結果とそのハッシュを保存し、A2の比較基準として保全する。、正常系A1とは別の専用コピーで異常系5ケースを実施する計画。前4ケースはTrivyエラー、DB本体破損はSHA-256検査による拒否を確認する。、DB自動更新は禁止。Trivyを呼ぶ4ケースは固定SBOMと既存照合テンプレートを使い、--offline-scan --skip-db-update --skip-java-db-update --disable-telemetry --skip-version-checkを維持する。DB取得・フォールバック取得・自動修復・再試行は行わない。この条件は物理的通信遮断の証明ではない。、trivy.db欠落：専用コピー内のdb/trivy.dbだけを除去し、正常なmetadata.jsonは保持する。 Trivy CLIを起動し、欠落DBに対する非ゼロ終了とエラーを保存する。、metadata.json欠落：専用コピー内のdb/metadata.jsonだけを除去し、正常なtrivy.dbは保持する。 Trivy CLIを起動し、metadata欠落に対する非ゼロ終了とエラーを保存する。、metadata.json不正JSON：専用コピー内のmetadata.jsonを単一の開き波括弧「{」のみの不正JSONへ置き換える。DB本体は正常なまま保持する。 Trivy CLIを起動し、JSON読取りに対する非ゼロ終了とエラーを保存する。、DBスキーマ不一致：専用コピー内のmetadata.jsonのVersionだけを正常値2から1へ変更する。他のmetadataフィールドとDB本体は保持する。 Trivy CLIを起動し、対象Schemaと異なるVersionに対する非ゼロ終了とエラーを保存する。、trivy.db破損：専用コピー内のtrivy.dbの先頭1バイトだけを反転する。metadata.jsonは正常なまま保持する。 正常資材AのDB本体SHA-256と比較し、不一致をSHA-256検査で非ゼロ拒否する。Trivy CLIは起動しない。 |
| 受入条件（現行改訂へ適用） | 資材AのDB本体・metadataのSHA-256一致、照合CLI終了0、正規化処理が成功。、A1は今回新たに測定する基準。Sprint 1の件数23を一般的な正解件数とせず、CLI 0を脆弱性なしと判断しない。、正常系A1と異常系5ケースを各々独立に確認する。期待するエラーを確認した負のテストは合格になり得るが、終了コード0や別工程の拒否を期待達成にしない。、trivy.db欠落：Trivyエラー。Trivy CLIを起動し、欠落DBに対する非ゼロ終了とエラーを保存する。、metadata.json欠落：Trivyエラー。Trivy CLIを起動し、metadata欠落に対する非ゼロ終了とエラーを保存する。、metadata.json不正JSON：Trivyエラー。Trivy CLIを起動し、JSON読取りに対する非ゼロ終了とエラーを保存する。、DBスキーマ不一致：Trivyエラー。Trivy CLIを起動し、対象Schemaと異なるVersionに対する非ゼロ終了とエラーを保存する。、trivy.db破損：SHA-256検査で拒否。正常資材AのDB本体SHA-256と比較し、不一致をSHA-256検査で非ゼロ拒否する。Trivy CLIは起動しない。 |
| 開始条件 | 正常系3・異常系5の計8ケースの条件は登録済み。資材表・専用コピー・比較器の実装版を実行前に固定し、所有者の明示実行指示後に開始する。今回、DB再取得・資材変更・照合は行わない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 限定合格（同一WSL2専用キャッシュ・所有者承認済み（限定達成）） |
| result | 正常系A1の搬入ハッシュ一致・照合CLI 0／23件と、専用コピーによる異常系5件を確認。欠落2・不正JSON・Schema不一致はTrivyが各終了1で拒否。DB破損はSHA-256ゲート終了1で拒否しTrivy未起動。 |

### DB更新：新旧照合差分（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-04-03-002 |
| 公式資料ID | REF-TRIVY、REF-CLI、REF-AIR、REF-T077-AIR、REF-T077-SBOM |
| 必要ツール | Trivy 0.77.0、既存Python標準ライブラリの補助処理（未実装）。固定SBOM、DB本体／metadata／マニフェスト、実行ログ。 |
| 入力ID | S3-SBOM、S3-OLD、S3-NEW |
| 実機手順 | A1の生JSON・正規化結果と、基準資材Aを保全する。、Bの存在・両ファイルのハッシュ・metadata Versionを検査してから、停止中の同じactive-cache/dbだけをB一式に置き換える。旧DBを混在させない。、同一Trivy・同一SBOM・同一オプションで照合し、A1→Bの追加・削除・属性変更・件数とDB世代差を保存する。、この項目の採点対象は正常系工程。異常系5ケースはTP-A-04-03-001へ関連付け、重複集計しない。 |
| 受入条件（現行改訂へ適用） | BのDB本体・metadata SHA-256一致、照合CLI終了0。DB世代と本体ハッシュがAと異なることを確認する。、新旧の照合差分0も有効な観測。差分が必ず発生することは合格条件にしない。差分理由の不明点は未確定とする。 |
| 開始条件 | 正常系3・異常系5の計8ケースの条件は登録済み。資材表・専用コピー・比較器の実装版を実行前に固定し、所有者の明示実行指示後に開始する。今回、DB再取得・資材変更・照合は行わない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 限定合格（同一WSL2専用キャッシュ・所有者承認済み（限定達成）） |
| result | A1とBは各CLI 0／23件。異なるDB本体ハッシュ・更新世代で追加0・削除0・属性変更1を保存。CVE-2026-44431／urllib3 1.24.1のVendorSeverity.almaが3→2、総合SeverityはHIGHのまま。 比較対象外References変更15 CVE、URL延べ追加41・削除20。 |

### 旧DB復元：ハッシュ・更新前照合一致（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-04-03-003 |
| 公式資料ID | REF-TRIVY、REF-CLI、REF-AIR、REF-T077-AIR、REF-T077-SBOM |
| 必要ツール | Trivy 0.77.0、既存Python標準ライブラリの補助処理（未実装）。固定SBOM、DB本体／metadata／マニフェスト、実行ログ。 |
| 入力ID | S3-SBOM、S3-OLD、S3-NEW |
| 実機手順 | Bの生JSON・正規化結果と基準資材Aを保全する。、停止中の同じactive-cache/dbからB一式を除去し、基準資材AのDB本体とmetadataを再配置する。新旧を混在させない。、A2のDB本体・metadataと固定SBOMのハッシュを確認し、同一条件で照合する。、A1とA2の正規化結果ハッシュ・全比較対象を照合し、差分0を確認する。、この項目の採点対象は正常系工程。異常系5ケースはTP-A-04-03-001へ関連付け、重複集計しない。 |
| 受入条件（現行改訂へ適用） | 旧DB本体・metadata・SBOMのハッシュがA1と一致し、照合CLI終了0。、A1=A2の正規化結果完全一致。生JSONの実行固有値によるバイト差と検出内容の一致は分けて保存する。 |
| 開始条件 | 正常系3・異常系5の計8ケースの条件は登録済み。資材表・専用コピー・比較器の実装版を実行前に固定し、所有者の明示実行指示後に開始する。今回、DB再取得・資材変更・照合は行わない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 限定合格（同一WSL2専用キャッシュ・所有者承認済み（限定達成）） |
| result | A2の旧DB本体・metadata・SBOMのハッシュと、照合結果の正規化ハッシュがA1と一致。CLI 0／23件。生JSONの実行日時・ReportID差は別記し、未定義の対象外差分0。 |

### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）

```text
以下は実行前に固定した照合条件。実行済みコマンドは各ケースのcommand.jsonから取得して報告書へ掲載する。基準資材A/Bは保全し、実行用コピーだけを操作した。
```

```text
照合コマンド（実行前テンプレート・実行済みargvは原記録参照）：trivy --config '' --cache-dir "$SPRINT3_CACHE" --timeout 5m sbom --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --scanners vuln --ignorefile '' --exit-code 0 --format json --output "$RUN_DIR/scan.json" "$FIXED_SBOM"
```

```text
新DBの取得は準備段階で完了。保存引数：trivy --config '' --cache-dir "$DOWNLOAD_CACHE" --timeout 15m image --disable-telemetry --skip-version-check --db-repository mirror.gcr.io/aquasec/trivy-db:2 --download-db-only。これは照合の実績ではない。今回は再取得しない。
```

```text
比較キーはTarget・Class・Typeと、各脆弱性のVulnerabilityID・PkgName・InstalledVersion・FixedVersion・Status・Severity・SeveritySource・CVSS・VendorSeverity。キーの欠落と空値を区別し、部品／脆弱性を安定ソートする。実行日時・出力先等の実行固有値だけを比較除外一覧へ明示し、生JSONは省略せず保存する。正規化規則と版を実行前に固定する。
```

```text
比較規則の固定：対象ResultsをTarget・Class・Typeで区分し、VulnerabilityID・PkgName・InstalledVersionで安定ソートする。前項の比較対象フィールドは全て保持し、欠落／null／空文字／空配列を区別する。実行固有のレポート生成日時・metadataのTimestampだけを比較対象外にし、除外値一覧と生JSONは保存する。対象外フィールドは別一覧に残し、未定義の差異を自動的に無視しない。DB情報は照合結果とは別に全フィールドを比較する。検証用比較器・規則の実装版とハッシュを実行前に固定する。
```

```text
DB自動更新は禁止。Trivyを呼ぶ4ケースは固定SBOMと既存照合テンプレートを使い、--offline-scan --skip-db-update --skip-java-db-update --disable-telemetry --skip-version-checkを維持する。DB取得・フォールバック取得・自動修復・再試行は行わない。この条件は物理的通信遮断の証明ではない。
```

```text
異常系5ケースは全てTP-A-04-03-001のシナリオ。正常系3ケースと合わせて計8であり、8件の新規テストIDは発行しない。
```

### 開始条件とSprint完了条件

| 区分 | 条件 |
| --- | --- |
| 実行開始 | 資材A/Bと固定SBOMは保存記録から計画に登録済み。実行直前に実体・全ハッシュ・Trivy 0.77.0を確認し、差があれば停止する。、正常系A1→B→A2の固定コマンド・同一作業キャッシュ・比較規則・段階別証跡保存と、異常系5ケースの入力・拒否層を確定済み条件に照らしてレビューする。、正常／異常の資材作成・比較器の実装版を固定し、所有者の明示的な照合実行指示を得る。既存参照に版固定本文未確認があれば公式適合は未判定とする。今回の追加調査は行わない。、基準資材・既存キャッシュの不変、専用作業域の境界、失敗時停止と安全な復元手順を確認する。追加導入・設定変更・公開は別途指示が必要。 |
| 実機検証後の完了条件 | 対象3テストIDに属する正常系3ケースと、TP-A-04-03-001の異常系5ケース（計8）を個別に記録・評価する。シナリオ件数と既存50テストの項目数を混同せず、未達・証拠不足は保持する。、搬入先DBの完全一致と照合成功、新旧DBと照合差分、旧DB復元後のDBハッシュと更新前の正規化照合結果の一致を確認する。、異常系の前4ケースはTrivy CLIの非ゼロエラー、DB本体破損はSHA-256検査の非ゼロ拒否とTrivy未起動を証跡化する。全ケースで専用コピーを使用し、DB自動更新・取得禁止と元資材の不変を確認する。補助検査とCLI拒否を相互に読み替えない。、results/sprint3/<RUN_ID>/へ版・資材一覧・入出力ハッシュ・実行コマンド／cwd／子プロセス環境・開始／終了日時・工程／全体終了コード・stdout／stderr・DB metadata・生JSON・比較規則・差分・原因分析を保存する。、正本・Wiki・既存3シートExcelへ同じIDで結果と履歴を反映する。個別合否とSprint Goal／G4の所有者判断を分離し、未検証のG5・真正性・任意入力へ一般化しない。 |

### DRIVEと9評価軸

| 力 | 適用 |
| --- | --- |
| D | G4・ISS-03、既存3 IDと正常系3・異常系5の計8ケース、固定SBOM・DB A/B・停止条件を実行前に確定した。 |
| I | 固定した実行時コードで専用コピー・コマンド・時刻・終了コード・SHA-256・正規化比較を記録した。 |
| V | 正常系の搬入／更新／復元、4件のTrivy拒否と1件のSHA-256拒否、保護対象の前後ハッシュ一致を実測した。 |
| E | 新旧DBの属性変更1件と、正規化の対象／対象外、生JSONの実行固有値、拒否層と業務適用の限界を分けて分析した。採点元の変更理由は未調査。 |
| R | 第三者レビュー指摘を文書・生成物へ反映し、所有者が限定達成・正式Doneを承認。残課題をProduct Backlogへ引継ぎ、追加調査・実機再検証・次Sprint着手は行わない。 |

| 評価軸 | 対象・対象外の理由と見直し条件 |
| --- | --- |
| 機能性 | 搬入001、更新002、復元003と各異常系を評価する計画。 |
| 精度 | 固定SBOMに対する新旧差分と復元一致を評価。一般的な偽陽性／偽陰性率は対象外。 |
| 性能 | 対象外：性能閾値・ベンチマークを定めない。日時は来歴として保存し、必要になった段階で別計画とする。 |
| リソース | 対象外：CPU／メモリ／GPUの負荷測定は含めない。開始前の空き容量は運用条件として確認する。 |
| セキュリティ | 欠落・破損資材の拒否、原本保全、秘密情報非混入を対象とする。SHA-256は完全性確認で、電子署名による真正性は対象外。 |
| 閉域網適合性 | 専用キャッシュと更新抑止条件を評価。物理的通信遮断・別端末は対象外でG5達成に流用しない。 |
| 拡張性 | DB世代の互換条件を記録。異なるTrivy版・DB Schema・全入力への一般化は対象外。 |
| 運用性 | 資材の固定・安全な切替・失敗時停止・ロールバックを対象とする。 |
| 再現性 | 001／003のDBと固定SBOMのハッシュ、更新前後と復元後の生JSON／正規化結果・比較器の版を保存する。 |

### 公式資料・対象版・確認日

| 参照ID | 公式資料 | 対象版・確認日 | 確認した範囲 | 本文SHA-256 |
| --- | --- | --- | --- | --- |
| REF-TRIVY | [公式資料](https://trivy.dev/docs/latest/supply-chain/sbom/) | 当時latest。実機0.77.0の固定本文未確認／2026-12-26 | 生成・SBOMスキャン（既存調査R3） | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-AIR | [公式資料](https://trivy.dev/docs/latest/advanced/air-gap/) | 当時latest、DB Schema2／2026-12-26 | DB・資材と通信要件（R10） | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-CLI | [保存参照](../../results/trivy-sbom-help.txt) | Trivy 0.77.0／2026-12-26 | fs/sbomの保存CLIヘルプ | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-T077-SBOM | [公式資料](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/supply-chain/sbom.md) | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d／2026-12-28（公式GitHub版固定本文を確認） | CycloneDX/SPDXの生成形式・CLI指定。文書内の出力例を現版の実機結果と混同しない | 9f729a8f1af3786a0ad79325ec84314803f1bed1b0eb4d57ac99be0c92e3ba28 |
| REF-T077-AIR | [公式資料](https://trivy.dev/docs/v0.77/guide/advanced/air-gap/) | Trivy v0.77公式参照先／実機0.77.0。本文未再確認。／2026-12-29（参照先登録のみ。今回の再取得・本文調査なし） | 閉域向けDB資材・更新抑止の参照先。実測の根拠は保存CLIヘルプとSprint 3証跡。 | 文書URL参照。本文ハッシュの固定対象は別記 |

保存済み正常系3・異常系5の限定合格と第三者レビュー6項目の反映に基づき、所有者がSprint 3正式Done・G4限定達成・ISS-03限定解決を承認。期待値改訂1・原本証跡・過去履歴は不変。未検証事項はISS-04・05・06・09・11・12へProduct Backlogとして引継ぐ。追加調査・実機再検証・次Sprint着手は行わない。

