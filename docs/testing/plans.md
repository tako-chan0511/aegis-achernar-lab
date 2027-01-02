# 個別テスト計画一覧

> 過去判定は履歴です。現在の機能評価は[総合評価](./index.md)・各計画ページを参照してください。DB初回取得の現在の判定は合格です。再試験を含め同一目的の1項目として集計します。

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

## 業務目的とSprint見通し

<ManagementOutlook />

## TP-A：SBOM・サプライチェーン管理

| 項目 | 内容 |
| --- | --- |
| 開発世代 | Achernar |
| Product Goal（業務目的） | SBOMを活用したソフトウェア構成管理・脆弱性管理・ライセンス管理の業務適用可能性と利用条件を明確にする |
| 研究課題 | 台帳と脆弱性評価を分離し、入力・DBを固定して比較と優先度整理を再現できるか。 |
| 検証目的 | 台帳と脆弱性評価を分離し、入力・DBを固定して比較と優先度整理を再現できるか。 |
| 対象技術 | CycloneDX、SPDX、Trivy、CVE・CVSS・EPSS・KEV・VEX、AIBOM |
| 検証範囲 | SBOM自動生成・形式比較・依存関係・脆弱性・DB搬入更新復元。モデル由来の台帳もAで主管。 |
| 評価基準 | 部品・版・purl・依存辺を正解と照合し欠落を記録。脆弱性は独立正解と採点元を示す。DB復元・更新差分をハッシュで追跡。 |
| 完了条件 | v0.1必須条件G1〜G4の対応項目に証跡・差異・利用制約・未達理由をそろえ、所有者が達成判断。VEX/AIBOMは探索項目で別判断。 |
| 位置付け | v0.1中心 |
| 主管と境界 | DB搬入はA、物理遮断条件・証跡規約はD。LLM品質・エージェント制御はB/Cに委譲。 |
| 9評価軸 | 機能性：台帳・形式・DB照合を正解と確認 Sprint 8の全8項目限定合格。 完全自動取得、正式モデル識別、パラメータ数取得、不明情報・データセット情報の明示的管理が不十分であるため、AIBOM総合試験は不合格。<br>精度：固定入力・独立正解の範囲で部品/辺の欠落・余分0、版/purl・取得対象license/OR式保持を確認。任意入力・規模の一般的精度、FP/FN、OS別完全性は未検証。 Sprint 5では固定3版・指定2 CVEの6判定一致、TP=3/TN=3/FP=0/FN=0。一般的な検出精度は未評価。 Sprint 8の保存外部データ照合25/25一致は情報照合の整合性評価であり、一般的な検出精度・予測精度ではない。 Sprint 9の6指標を維持。比較可能項目の正確性10/10は全情報の正確性を保証しない。<br>性能：Sprint 7正式測定各5回。平均生成195.84ms、照合182.36ms。平均21.20、23.73部品/秒。性能閾値・大規模入力は未評価。<br>リソース：平均CPU使用率130.6%、129.0%。最大RSS平均106.1MiB、110.4MiB。論理CPU1個を100%とする。GPU・プロセスツリー全体の同時ピークメモリは未評価。<br>セキュリティ：採点元・影響根拠・優先度。認可はD主管 Sprint 8でCVSS採点元・EPSS・KEV・VEXの抑制理由と修正根拠検査を限定確認。VEX発行元の真正性・本番影響分析は未検証。 AI品質・セキュリティ評価情報の管理は確認範囲に限定。実際の攻撃耐性は未評価。<br>閉域網適合性：同一WSL2専用キャッシュのDB搬入・更新・復元と拒否層を限定確認。別端末・完全閉域は未検証。物理遮断はDを参照。 Sprint 9は論理隔離・オフライン処理の検証条件に限定。物理遮断は未検証。<br>拡張性：形式相互運用はA、API方式はCを参照 AIBOM形式変換完全保持率60/101。SBOMとAIBOMの統合はSirius引継ぎ。<br>運用性：DB切替・監査証跡・保守条件。費用比較はD 脆弱性対応判断支援の8管理条件を採用。最終判断は業務責任者による承認を必要とする。 cdxgen 13.12.1・CycloneDX 1.7・SPDX 3.0.1・固定2モデル・固定revision・固定検証環境に限定。モデル識別・Revision・ハッシュ・内部情報を独立資料と照合し、ライセンス・由来・不明情報を明示して人が補完する。Schema・参照整合性・業務ルールの検証を区別する。物理遮断、本番適用、推論品質、攻撃耐性、法的適合性は未検証。<br>再現性：Sprint 1の旧5フィールド同一DB比較と、Sprint 3の実行時コード・固定SBOM／DB・比較規則・ハッシュによるA→B→Aを区別して記録。 Sprint 4は14生成物・実行記録・固定入力の対応を確認したが、Schema検証の実行時プロファイル一式の保存には制約がある。ISS-07/16へ継続。 Sprint 8の固定条件2回の正規化結果完全一致、保護対象変更なしを確認。 Sprint 9の正規化後の再現性488/488一致。任意入力への一般化は未検証。 |
| 状態 | 研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。 |

## TP-B：ローカルLLM・SLM

| 項目 | 内容 |
| --- | --- |
| 開発世代 | Sirius |
| Product Goal（業務目的） | AIモデルと推論基盤の業務適用可能性・品質・性能・運用条件を明確にする |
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
| 開発世代 | Vega |
| Product Goal（業務目的） | API・MCP・エージェントによる業務連携と自動化の適用条件を明確にする |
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
| 開発世代 | Altair |
| Product Goal（業務目的） | 閉域環境で安全・信頼性を確保して運用するための条件を明確にする |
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

## Sprint 4：検証計画と実行状況 {#sprint-4-preparation}

| 項目 | 計画案 |
| --- | --- |
| テーマ | ISS-11：入力多様性に対する部品・依存辺・ライセンスの完全性 |
| 計画作成日 | 2026-12-30 |
| 状態 | Done（所有者承認済み・限定達成） |
| Sprint Goal | 固定した必須5ケースで部品・辺・版・purl・licenseの保持／欠落と入力方式の制約をCDX/SPDXへ各々照合し、探索2ケースの循環・条件付き依存の観察結果を必須合否と分離して説明できる状態にする。 |
| 対象ID | TP-A-02-02-002、TP-A-06-03-001 |
| 補助証拠（重複集計しない） |  |
| 対象版 | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d（保存済み版情報。今回CLI起動なし）、CycloneDX 1.7、SPDX 2.3、Draft-07、Python 3.12.3・jsonschema 4.10.3とSprint 2の既存専用Schema環境を計画対象とする。Schemaはsamples/sprint2/schemasの固定閉包を再利用し、版変更・取得・導入を行わない。 |
| 範囲 | 必須5ケース×CDX/SPDX=10実行、探索2ケース×CDX/SPDX=4実行、合計14実行を保存証跡で確認（必須10/10合格・探索4/4完了）。対象IDは2件、入力ケースは7件で別集計。CDXはCycloneDX 1.7、SPDXはSPDX JSON 2.3をネイティブ生成し、相互変換は行わない。探索2ケースは必須合否・必須合格率から除外し、結果を省略せず個別に記録する。循環は両形式5部品5辺一致。条件markerは両形式で未保持、OS別完全性は未確認。 |
| 期待値の扱い | 所有者承認済みの改訂3本文・受入条件は変更せず、保存済み実機結果を対象2 IDへ新規観察として追記した。改訂1/2の期待値・限定合格・全過去履歴は保持。必須10回の限定合格と探索4回の完了・条件表現の制約を分離する。正式Doneや一般的完全性の達成へ拡張しない。 |

### Sprint Goalの評価（個別合否と別）

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 固定条件の技術的結果を反映した段階で、第三者レビュー指摘反映済み・所有者承認待ち。 所有者が固定範囲の達成と正式Doneを承認。 |
| owner_decision | Sprint 4正式Done・ISS-11限定解決・既存限定条件/残課題を保持した公開を所有者が明示承認。 |

[実機検証の事実・差異分析・利用条件・実行証跡](../verification/sprint4-report.md)

### 現在のWSL2環境

| 確認項目 | 事実・制約 |
| --- | --- |
| 確認日 | 2026-12-30T06:24:40.713008+00:00 |
| 確認範囲 | 保存済み4実行群・14生成物・各チェックサムと改訂3/固定入力の対応を照合。必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 今回は保存記録と生成物の整合性検査のみ。 |
| 環境 | 既存研究環境。OS・Trivyの再計測は今回行わず、Sprint 2保存環境記録を参照する。 |
| 既存ツール | 保存されたtrivy-version.txtは各群とも0.77.0。保存Schema記録は全14件エラー0。今回の版取得・Schema再実行・依存導入はない。 |
| 制約 | 今回CodexはTrivy実行・依存導入・DB取得・公開を行わない。METADATAは自作情報のみ。物理遮断、任意規模、一般的依存解決精度・法的利用権は評価しない。 |
| 実施可否 | 固定必須10回は限定合格、探索4回は別枠で完了。第三者レビュー指摘反映済み・所有者承認待ち。OS別依存管理・一般的完全性は未確認。 |
| 必要な承認 | 期待値改訂3・14実行は既承認で結果登録済み。今回の第三者レビュー反映は依頼済み。正式Done・G2判断・限定解決確定・公開は所有者承認待ち。追加調査・再検証・次Sprint着手は行わない。 |

### 入力と独立正解の設計

| 入力ID | 入力 | 作成・利用方法 | 正解と制約 | 準備状況 |
| --- | --- | --- | --- | --- |
| I-S4-POETRY | 必須：Poetryの5部品4辺 | samples/sprint4/poetry/inputだけを対象とする。 既存fixture・freezeを変更しない。 | samples/sprint4/poetry/expected.json：5部品／4辺。domain_oracleとexpected_detectionを分離。root/fileは部品・library間辺の件数から分離。 | fixture_revision=1、expected.json SHA-256=6a542b07b6342f9979d1b89f8b495c71b22a96977b1e94b9c9d09c1f8b207491。全入力SHA-256はケース別expected.jsonとsamples/sprint4/freeze.jsonに保持。CDX/SPDXの2実行を保存証跡で確認。両方とも固定必須条件に合格。 |
| I-S4-NPM-PROD | 必須：npm開発依存Fを除外 | samples/sprint4/npm-prod/inputだけを対象とする。 npmの2ケースは入力バイト列同一。--include-dev-depsはnpm-devだけに指定。Fは1.0.0／MIT、root開発依存のみ。 既存fixture・freezeを変更しない。 | samples/sprint4/npm-prod/expected.json：5部品／4辺。domain_oracleとexpected_detectionを分離。root/fileは部品・library間辺の件数から分離。 | fixture_revision=1、expected.json SHA-256=663c37ec9efaf455d01df5edf1707338bb12e146e7700465db739e62e0e13d5a。全入力SHA-256はケース別expected.jsonとsamples/sprint4/freeze.jsonに保持。CDX/SPDXの2実行を保存証跡で確認。両方とも固定必須条件に合格。 |
| I-S4-NPM-DEV | 必須：npm開発依存Fを追加 | samples/sprint4/npm-dev/inputだけを対象とする。 npmの2ケースは入力バイト列同一。--include-dev-depsはnpm-devだけに指定。Fは1.0.0／MIT、root開発依存のみ。 既存fixture・freezeを変更しない。 | samples/sprint4/npm-dev/expected.json：6部品／4辺。domain_oracleとexpected_detectionを分離。root/fileは部品・library間辺の件数から分離。 | fixture_revision=1、expected.json SHA-256=7a568d05457ffa2d569c5b7f289b0ab834edd76c9682e4f0245a6089c44e955e。全入力SHA-256はケース別expected.jsonとsamples/sprint4/freeze.jsonに保持。CDX/SPDXの2実行を保存証跡で確認。両方とも固定必須条件に合格。 |
| I-S4-REQUIREMENTS-DIRECT | 必須：requirements直接依存A・Bのみ | samples/sprint4/requirements-direct/inputだけを対象とする。 VIRTUAL_ENVは子プロセス内だけsamples/sprint4/requirements-direct/metadata-emptyへ指定。 既存fixture・freezeを変更しない。 | samples/sprint4/requirements-direct/expected.json：2部品／0辺。domain_oracleとexpected_detectionを分離。root/fileは部品・library間辺の件数から分離。 | fixture_revision=1、expected.json SHA-256=3834f78f3b19a7b012a2b66bfc9bad1a94212468ceab23acd1f47951f8ba3fa6。全入力SHA-256はケース別expected.jsonとsamples/sprint4/freeze.jsonに保持。CDX/SPDXの2実行を保存証跡で確認。両方とも固定必須条件に合格。 |
| I-S4-REQUIREMENTS-METADATA | 必須：requirements全5部品＋隔離METADATA | samples/sprint4/requirements-metadata/inputだけを対象とする。 VIRTUAL_ENVは子プロセス内だけsamples/sprint4/requirements-metadata/metadataへ指定。 既存fixture・freezeを変更しない。 | samples/sprint4/requirements-metadata/expected.json：5部品／0辺。domain_oracleとexpected_detectionを分離。root/fileは部品・library間辺の件数から分離。 | fixture_revision=1、expected.json SHA-256=383c8f8c7075d2cd5ceee75acb099ae8a015caf3c179b2b2832cd5f5be9167d5。全入力SHA-256はケース別expected.jsonとsamples/sprint4/freeze.jsonに保持。CDX/SPDXの2実行を保存証跡で確認。両方とも固定必須条件に合格。 |
| I-S4-CYCLE | 探索：循環依存D→Aを追加 | samples/sprint4/cycle/inputだけを対象とする。 既存fixture・freezeを変更しない。 | samples/sprint4/cycle/expected.json：5部品／5辺。domain_oracleとexpected_detectionを分離。root/fileは部品・library間辺の件数から分離。 | fixture_revision=1、expected.json SHA-256=aaf7712ce7291084d6bf10b86e5a2af773902806e143d8bd14adb4282dd8a75d。全入力SHA-256はケース別expected.jsonとsamples/sprint4/freeze.jsonに保持。CDX/SPDXの2実行を保存証跡で確認。探索として完了し必須合否へ加算しない。 |
| I-S4-CONDITIONAL | 探索：B→Eの条件付き依存 | samples/sprint4/conditional/inputだけを対象とする。 既存fixture・freezeを変更しない。 | samples/sprint4/conditional/expected.json：5部品／4辺はraw lock。linuxの意味上4部品3辺／win32は5部品4辺を別表で照合し、Trivyのmarker評価は未検証。。domain_oracleとexpected_detectionを分離。root/fileは部品・library間辺の件数から分離。 | fixture_revision=1、expected.json SHA-256=c5ff987bf2ad850e2d8328baa3b5e8642fade7a9de2d16441cead9099afeb843。全入力SHA-256はケース別expected.jsonとsamples/sprint4/freeze.jsonに保持。CDX/SPDXの2実行を保存証跡で確認。探索として完了し必須合否へ加算しない。 |

### 必須5ケース：部品・依存辺・版・purlの完全性（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-02-02-002 |
| 公式資料ID | REF-S4-T077-PY、REF-S4-T077-NPM |
| 必要ツール | 既存Trivy 0.77.0。固定入力と独立正解。Poetry/npm/pipの実行・依存導入は不要。 |
| 入力ID | I-S4-POETRY、I-S4-NPM-PROD、I-S4-NPM-DEV、I-S4-REQUIREMENTS-DIRECT、I-S4-REQUIREMENTS-METADATA |
| 実機手順 | 実行前にsamples/sprint4/verify.pyとfreeze SHA-256を確認し、input/だけをscan rootとする。出力先・キャッシュは新規専用領域を用い、原本を上書きしない。、必須5ケースを両形式で生成し、全libraryのname/version/purlとlibrary間の辺を各expected_detectionへ照合。予期しない部品・重複・未解決参照も残す。、domain_oracleとの差分を別集計し、requirementsの入力不足・グラフ非対応を検出漏れや網羅性達成と混同しない。root・file・CONTAINS・DESCRIBESの根拠を別記する。 |
| 受入条件（現行改訂へ適用） | 必須10実行で対象部品・library間の辺の欠落0／余分0、name・版・purl一致。Poetry=5部品4辺、npm-prod=5部品4辺（F除外）、npm-dev=6部品4辺（F追加）、requirements-direct=2部品0辺、requirements-metadata=5部品0辺。、直接依存はPoetry/npmでA・B、npm-devではA・B・F。requirementsの全pinやroot辺から直接／推移を推定しない。、requirements-directのC/D/Eと4辺、全5pinの4辺はモデルに対する説明すべき未取得情報として記録し、input不足・公式非対応と実装欠落を分離する。 |
| 開始条件 | 所有者が新期待値採用と必須10／探索4の計14実行を承認し、事前確認全件成功を報告済み。対象2 IDは改訂3を採用。実機検証は研究オーナーとChatGPTが担当し、今回Codexは起動しない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 確認済み（固定必須条件） |
| result | 必須10件の部品/辺の欠落・余分0、版/purl一致。Poetry5/4、npm-prod5/4、npm-dev6/4、requirements-direct2/0、全5pin＋METADATA5/0。root/file関係は別記録。 |

### 必須5ケース：licenseの複合OR式・欠落・公式非対応の区別（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-02-02-002 |
| 公式資料ID | REF-S4-T077-PY、REF-S4-T077-NPM、REF-CDX17-LICENSES、REF-SPDX23-PKG |
| 必要ツール | 既存licenseスキャナーと固定自作METADATAのみ。--license-full、外部license補完、依存導入は計画に含めない。 |
| 入力ID | I-S4-POETRY、I-S4-NPM-PROD、I-S4-NPM-DEV、I-S4-REQUIREMENTS-DIRECT、I-S4-REQUIREMENTS-METADATA |
| 実機手順 | domain_oracleのlicenseとexpected_detection.licensesのavailabilityを別軸で照合し、抽出元・生値・正規化値・警告を保存。、CDXのlicense.id/expression、SPDXのlicenseDeclared/licenseConcludedを別々に保存し、Dの選択式の意味が両形式に保持されるか確認。、Eの元情報欠落、Poetryのlicense公式非対応、requirements-directの一致METADATAなしを別々に記録。隔離METADATAを子プロセスのVIRTUAL_ENVにだけ指定し、外部環境混入を禁止。 |
| 受入条件（現行改訂へ適用） | 取得対象のA=MIT、B=Apache-2.0、C=BSD-3-Clause、D=MIT OR Apache-2.0が独立正解と一致。npm-devのF=MITも一致。、DのORをAND・単独licenseへ変更しない。単純なID配列への分解や空欄はOR保持の成功とせず、意味保持を証明できなければ未達として差異を記録。、Eの欠落はCDXの空状態／SPDXのNOASSERTION等を取得成功に数えない。Poetryの公式非対応・requirementsの入力不足も取得成功に数えず、理由を分離。空欄・NONE・NOASSERTIONの生値は保持。 |
| 開始条件 | 所有者が新期待値採用と必須10／探索4の計14実行を承認し、事前確認全件成功を報告済み。対象2 IDは改訂3を採用。実機検証は研究オーナーとChatGPTが担当し、今回Codexは起動しない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 確認済み（固定入力・取得対応範囲） |
| result | npmとrequirements＋隔離METADATAでDのMIT OR Apache-2.0をCDX expression／SPDX declared・concludedへ保持。Eの欠落、Poetry公式非対応、requirements直接のみの入力不足を区別。 |

### 必須5＋探索2ケース：正式Schema・参照整合・CDX/SPDXの独立比較（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-06-03-001 |
| 公式資料ID | REF-T077-SBOM、REF-CDX17-FIXED、REF-CDX17-DEFS、REF-CDX17-JSF、REF-CDX17-LICENSES、REF-SPDX23-FIXED、REF-JSONSCHEMA410 |
| 必要ツール | Sprint 2の既存専用Schema環境と正式Schema閉包・正負対照。Draft7Validator/FormatChecker、ローカル参照のみ。追加導入しない。 |
| 入力ID | I-S4-POETRY、I-S4-NPM-PROD、I-S4-NPM-DEV、I-S4-REQUIREMENTS-DIRECT、I-S4-REQUIREMENTS-METADATA、I-S4-CYCLE、I-S4-CONDITIONAL |
| 実機手順 | 既存環境の版・閉包ハッシュ・date-time/uri/iri-reference/date/idn-emailの必須format登録と正常／異常対照を開始条件として確認。不足時は停止し、未検証とする。、全14生成物へ各形式の版・SPDX dataLicense=CC0-1.0、正式SchemaとID参照整合を適用。必須10／探索4を分けて記録。、必須10生成物は各々expected.jsonへ照合し、両形式間で識別・辺・licenseの保持／欠落を比較。CLI終了コードと期待達成、Schemaと網羅性は別判定。 |
| 受入条件（現行改訂へ適用） | 必須10生成物で正式Schemaエラー0、未解決参照・重複ID等の参照不整合0。CDX=1.7／SPDX=SPDX-2.3、SPDX dataLicense=CC0-1.0。必要なformatとローカル参照を実際に検査し、JSON解析だけを適合としない。、必須部品・辺の欠落／余分0、版・purl一致、取得対象licenseのOR意味保持を、各形式から独立正解へ照合。両出力同士の一致だけを合格根拠にしない。、探索4生成物にも同じSchema・参照整合基準（エラー0）を観測するが、探索での未達・失敗は必須合否へ加算せず別記する。 |
| 開始条件 | 所有者が新期待値採用と必須10／探索4の計14実行を承認し、事前確認全件成功を報告済み。対象2 IDは改訂3を採用。実機検証は研究オーナーとChatGPTが担当し、今回Codexは起動しない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 保存記録で確認（実行時証跡に制約） |
| result | 保存Schemaエラー0・参照不整合0、CDX1.7/SPDX2.3。必須10件を独立正解へ個別照合。今回Schema再検証なし。 実行時validator/format/参照閉包・補助コード版の一式保存は不足し、全面的な厳密適合の保証とはしない。SPDX専用異常系対照も未検証。 |

### 探索：循環依存の停止・部品重複・辺保持（P2）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-02-02-002 |
| 公式資料ID | REF-S4-T077-PY、REF-S4-T077-NPM |
| 必要ツール | 固定Poetry fixtureと既存Trivy。5分のタイムアウト・新規出力先。 |
| 入力ID | I-S4-CYCLE |
| 実機手順 | D→A追加でA→C→D→Aとなるlockを両形式で観察し、停止・エラー・重複・生の関係を記録。、正式Schema・参照整合と5部品5辺を比較し、未生成時も終了コード・stderrと未生成理由を保存。 |
| 受入条件（現行改訂へ適用） | 探索2実行を必須10実行の合否・合格率から分離。期待構造は重複なし5部品5辺。無限展開・タイムアウト・未達も探索結果として保存。、Schemaエラー0・参照不整合0を探索の比較基準とし、期待挙動を公式保証・検証済み仕様と記載しない。 |
| 開始条件 | 所有者が新期待値採用と必須10／探索4の計14実行を承認し、事前確認全件成功を報告済み。対象2 IDは改訂3を採用。実機検証は研究オーナーとChatGPTが担当し、今回Codexは起動しない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 探索完了・固定循環構造一致 |
| result | 両形式5部品5辺、A→C→D→Aの循環辺保持。CLI0、重複/無限展開なし。必須合否とは別集計。 |

### 探索：条件付き依存と対象環境別の意味（P2）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-02-02-002 |
| 公式資料ID | REF-S4-T077-PY、REF-S4-T077-NPM |
| 必要ツール | 固定Poetry fixtureのB→E marker。実行ホスト変更・OS導入はしない。 |
| 入力ID | I-S4-CONDITIONAL |
| 実機手順 | 同一lockを両形式で観察し、raw lockの5部品4辺と条件式保持を記録。、sys_platform=linuxで4部品3辺、win32で5部品4辺という独立した意味上の正解へ別々に照合。Trivyが対象環境を評価するか・条件を表現するかは未検証として結果を保存。 |
| 受入条件（現行改訂へ適用） | 探索2実行を必須10実行の合否から分離し、raw lockと環境別の正解を混同しない。実行ホストを対象環境と自動同一視しない。、条件を落とした無条件グラフを、linux/win32の両方に対する完全性合格とはしない。Schemaエラー0・参照不整合0も探索内で記録する。 |
| 開始条件 | 所有者が新期待値採用と必須10／探索4の計14実行を承認し、事前確認全件成功を報告済み。対象2 IDは改訂3を採用。実機検証は研究オーナーとChatGPTが担当し、今回Codexは起動しない。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 探索完了・OS別完全性未確認 |
| result | 両形式5部品4辺はraw lockと一致するがsys_platform条件式未保持。linux/win32別の依存完全性は未確認。必須合否とは別集計。 |

### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output "$RUN_DIR/poetry.cdx.json" "samples/sprint4/poetry/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output "$RUN_DIR/poetry.spdx.json" "samples/sprint4/poetry/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output "$RUN_DIR/npm-prod.cdx.json" "samples/sprint4/npm-prod/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output "$RUN_DIR/npm-prod.spdx.json" "samples/sprint4/npm-prod/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --include-dev-deps --format cyclonedx --output "$RUN_DIR/npm-dev.cdx.json" "samples/sprint4/npm-dev/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --include-dev-deps --format spdx-json --output "$RUN_DIR/npm-dev.spdx.json" "samples/sprint4/npm-dev/input"
```

```text
VIRTUAL_ENV="$PWD/samples/sprint4/requirements-direct/metadata-empty" trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output "$RUN_DIR/requirements-direct.cdx.json" "samples/sprint4/requirements-direct/input"
```

```text
VIRTUAL_ENV="$PWD/samples/sprint4/requirements-direct/metadata-empty" trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output "$RUN_DIR/requirements-direct.spdx.json" "samples/sprint4/requirements-direct/input"
```

```text
VIRTUAL_ENV="$PWD/samples/sprint4/requirements-metadata/metadata" trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output "$RUN_DIR/requirements-metadata.cdx.json" "samples/sprint4/requirements-metadata/input"
```

```text
VIRTUAL_ENV="$PWD/samples/sprint4/requirements-metadata/metadata" trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output "$RUN_DIR/requirements-metadata.spdx.json" "samples/sprint4/requirements-metadata/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output "$RUN_DIR/cycle.cdx.json" "samples/sprint4/cycle/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output "$RUN_DIR/cycle.spdx.json" "samples/sprint4/cycle/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format cyclonedx --output "$RUN_DIR/conditional.cdx.json" "samples/sprint4/conditional/input"
```

```text
trivy --config '' --cache-dir "$RUN_CACHE" --timeout 5m fs --disable-telemetry --skip-version-check --offline-scan --skip-db-update --skip-java-db-update --pkg-types library --scanners license --format spdx-json --output "$RUN_DIR/conditional.spdx.json" "samples/sprint4/conditional/input"
```

### 開始条件とSprint完了条件

| 区分 | 条件 |
| --- | --- |
| 実行開始 | 所有者が新期待値採用と必須10／探索4の計14実行を承認し、事前確認全件成功を報告済み。対象2 IDは改訂3を採用。実機検証は研究オーナーとChatGPTが担当し、今回Codexは起動しない。、改訂2の期待値・限定合格・選択履歴・利用条件を保持した上で、改訂3本文・適用条件を実機結果登録前に採用済み。新改訂の合格は過去履歴から継承しない。、固定fixture/freeze・公式本文・正式Schema閉包・厳密format環境等の事前確認は全件成功との所有者報告。Codexは今回その技術確認を再実行せず、登録内容・固定ファイル・生成物の整合だけを検査する。、新規RUN_DIR/RUN_CACHEを研究オーナーとChatGPTが実行時に用意。子プロセスだけにVIRTUAL_ENVを設定。DB取得・更新・外部参照取得は抑止し、物理遮断の成功とは扱わない。 |
| 実機検証後の完了条件 | 必須10実行のCLI・正式Schema・参照整合・独立正解差分・OR保持・欠落／非対応の判定を保存し、受入条件の未達を隠さない。、探索4実行の停止・条件評価・未生成・制約を必須と別集計。ケース7件・実行14件・テストID2件・履歴回数を重複集計しない。、将来の各実行について実行ID・開始終了日時・argv・終了コード・ツール版・入力/コード/Schema/出力SHA-256・環境上書き・生JSON/警告/比較差分をresultsの新規領域へ保存。再試行・失敗を上書きしない。、適用期待値改訂と独立正解を根拠に現行評価更新を判断。Wiki・既存3シートExcel・HTMLを正本から生成し突合。Sprint完了・公開は所有者の別判断。 |

### DRIVEと9評価軸

| 力 | 適用 |
| --- | --- |
| D | 承認済みの固定必須5＋探索2ケース・期待値改訂3・計14実行を維持。探索を必須合否へ加算しない。 |
| I | 今回、保存JSON・argv・日時・SHA-256・独立正解の照合と正本からWiki/既存3シートExcelへの生成を実施。対象CLIは起動しない。 |
| V | 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 生JSON・実行記録・Schema記録をJSONポインター・ハッシュへ結び付けた。 |
| E | 入力不足・公式非対応・元情報欠落・OR式保持・条件式未保持を区別。条件式欠落の内部原因は未調査で、出力構造一致をOS別完全性と解釈しない。 |
| R | 第三者レビューで限定解決候補・利用条件と残課題を確認する段階。今回、再実行・改善実装・追加調査・正式Done・公開には進まない。 |

| 評価軸 | 対象・対象外の理由と見直し条件 |
| --- | --- |
| 機能性 | 対象2 ID・改訂3の固定必須10回は限定合格。探索4回は別評価で完了。 |
| 精度 | 固定正解に対し部品/辺の欠落・余分0、版/purl一致、取得対象のOR式保持を確認。一般的完全性・OS別条件付き依存は未確認。 |
| 性能 | 対象外：性能ベンチマークを含めない。5分timeoutは停止条件で性能合格基準ではない。入力規模・SLAの選定時に見直す。 |
| リソース | 対象外：CPU/メモリ/GPU測定を含めない。負荷要件が定まった場合に別計画で見直す。 |
| セキュリティ | 自作入力のみ、依存の導入・実行なし。完全性はSHA-256で確認し、真正性・法的利用権の認定は対象外。 |
| 閉域網適合性 | offline/更新抑止を条件にするが物理遮断・通信観測は対象外。ISS-04/G5の達成へ流用せず、別途承認時に見直す。 |
| 拡張性 | CDX/SPDXの保持／欠落と探索循環・条件依存を比較。相互変換、API/MCP、他版は対象外。 |
| 運用性 | 保存済み終了コード・生JSON・警告・ハッシュと必須/探索区分を記録。条件式欠落を制約として明示し、実用範囲を限定。 |
| 再現性 | 固定fixture/freeze/expected・4実行群のplan-snapshot/実行記録/生成物/チェックサムへ結び付けた。Poetry単独runのrunner本体とSchema補助モジュールの厳密な実行時コード版は保存証跡だけでは完全に追跡できない。 |

### 公式資料・対象版・確認日

| 参照ID | 公式資料 | 対象版・確認日 | 確認した範囲 | 本文SHA-256 |
| --- | --- | --- | --- | --- |
| REF-T077-SBOM | [公式資料](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/supply-chain/sbom.md) | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d／2026-12-28（公式GitHub版固定本文を確認） | CycloneDX/SPDXの生成形式・CLI指定。文書内の出力例を現版の実機結果と混同しない | 9f729a8f1af3786a0ad79325ec84314803f1bed1b0eb4d57ac99be0c92e3ba28 |
| REF-CDX17-FIXED | [公式資料](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/bom-1.7.schema.json) | CycloneDX 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e／2026-12-28（公式Schema本文を確認。SBOM検証は未実施） | 正式JSON Schema、JSON Schema Draft-07。参照閉包・format検査は別途明示 | df472ef4aaf593904c479293723a1a5c191d6672715c93b3c0b5c318f3914221 |
| REF-SPDX23-FIXED | [公式資料](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/schemas/spdx-schema.json) | SPDX 2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7／2026-12-28（公式Schema本文を確認。SBOM検証は未実施） | SPDX 2.3の正式JSON Schema。Schema適合と意味上の完全性を区別 | 239208b7ac287b3cf5d9a9af23f9d69863971102a5e1587a27a398b43490b89b |
| REF-CDX17-DEFS | [公式資料](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/cryptography-defs.schema.json) | CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e／2026-12-28（公式本文・参照閉包を確認） | CycloneDX 1.7の参照Schema：cryptography-defs.schema.json | 018ea7f78b5208ec647cfd10f669cc9c26aba6aceb79c4da7f9c0ef4c99b60de |
| REF-CDX17-JSF | [公式資料](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/jsf-0.82.schema.json) | CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e／2026-12-28（公式本文・参照閉包を確認） | CycloneDX 1.7の参照Schema：jsf-0.82.schema.json | 8bae002c25e723db7ee1f26afde680ae1a2b1a8f6b4b4b0fd65dc3becb090aae |
| REF-CDX17-LICENSES | [公式資料](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/spdx.schema.json) | CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e／2026-12-28（公式本文・参照閉包を確認） | CycloneDX 1.7の参照Schema：spdx.schema.json | 54a6288292bc6c90b0d3952f5f939f17436fa76704ffe68a46e5b78539c7cc1b |
| REF-JSONSCHEMA410 | [公式資料](https://python-jsonschema.readthedocs.io/en/v4.10.3/validate/) | jsonschema 4.10.3（現在の導入版）／2026-12-28（版固定公式文書を確認） | Draft7Validator、RefResolver、FormatChecker。未登録formatは厳密検査の成功根拠にしない | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-SPDX23-PKG | [公式資料](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/chapters/package-information.md) | SPDX v2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7／2026-12-28（公式版固定本文を確認） | SPDX 2.3：パッケージ識別・purl・宣言ライセンスと結論ライセンス | 100080d1bd421b014e49dc2e6bfea7d56bc8d112065f2586b54b7f4b373ebe08 |
| REF-S4-T077-PY | [公式資料](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/coverage/language/python.md) | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d／2026-12-30（提供本文・保存公式treeと照合。今回のネットワーク再取得なし） | L7–13：Poetryのlicense非対応、L26–33：pipのグラフ非対応／Poetry対応、L85–89：requirements列挙範囲、L112–121：METADATA/VIRTUAL_ENV、L130–136：Poetry入力・license非対応。 保存本文：results/sprint4/official/trivy-0.77.0/python.md。提供元バイト列を保持し、該当行抜粋・blob照合・出典は保存参照JSONに記録。 | 2dc1127da48c028c614509b9d5f86ea242e7d77c2bbacd575fa606959c68b968 |
| REF-S4-T077-NPM | [公式資料](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/coverage/language/nodejs.md) | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d／2026-12-30（提供本文・保存公式treeと照合。今回のネットワーク再取得なし） | L6–12：npm license対応、L15–21：推移依存・グラフ対応、L38–46：開発依存既定除外／--include-dev-deps、v2以降lockのlicenseと欠落時の補完条件。 保存本文：results/sprint4/official/trivy-0.77.0/nodejs.md。提供元バイト列を保持し、該当行抜粋・blob照合・出典は保存参照JSONに記録。 | 717fd0a27480617de04a8033a0b989c43c1107dd1c54ed1cb835765a30caa70a |

必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 対象2 IDは改訂3の必須条件に限定合格。過去期待値・判定・履歴・原本は保持。第三者レビュー指摘反映済み、状態は所有者承認待ち、ISS-11は限定解決候補。[全14件の結果・直接証跡・制約](../verification/sprint4-report.md)。今回Trivy再実行・追加調査・環境変更・公開なし。 対象2 IDの現行実機結果登録フラグはtrue。Tipsと4件のProduct Backlog、Schema実行時証跡の制約、G2との関係を反映。 Sprint 4正式Done・ISS-11限定解決・既存限定条件/残課題を保持した公開を所有者が明示承認。

## Sprint 5：検証計画と実行状況 {#sprint-5-preparation}

| 項目 | 計画案 |
| --- | --- |
| テーマ | ISS-05：脆弱性検出の精度・対応優先度・修正版比較 |
| 計画作成日 | 2026-12-31 |
| 状態 | Done（所有者承認済み・限定達成） |
| Sprint Goal | SBOMから検出した脆弱性の精度、対応優先度、修正版への更新効果と互換性の確認範囲を、証跡で説明できるようにする。 |
| 対象ID | TP-A-03-02-002、TP-A-03-02-003 |
| 補助証拠（重複集計しない） |  |
| 対象版 | Trivy 0.77.0・Python標準ライブラリのみ。仕様提供値であり版・フラグ・実DBの今回の実機確認はしていない。DB B保存元：.cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/download-cache/db/；trivy.db SHA-256=36ea95714a583027decfa3a83e43a4e93aee17b8940f11acd0973f6490466431；metadata.json SHA-256=54d709b1773c002d5ad803dbf38e3cf04e04c5f88a4fd76056ec474cc56a0f0d。保存元を変更せず専用キャッシュへコピーし、新規取得・自動更新・物理遮断試験を行わない。 追加互換性：Python 3.12.3、urllib3指定3版。 |
| 範囲 | 当初の照合試験と別承認の基本互換性試験。固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| 期待値の扱い | 既存002/003の期待値の大枠と整合。対象2 IDへ合意済み限定条件を実行前改訂2として登録し、改訂1・全観察履歴・選択履歴・現在判定を保持する。期待値採用と実行許可は別。互換性は未確認・別承認で、003を無条件合格にしない。正式判定・Sprint Goal達成・ISS-05解決は所有者レビュー後。不一致があれば実行前に報告して承認を待つ。 |

### Sprint Goalの評価（個別合否と別）

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| owner_decision | 2026-12-31 所有者が実機・追加互換性試験の結果レビューと限定合格・ISS-05限定解決・正式Doneを承認。公開は別途確認。 |

[実機検証の事実・差異分析・利用条件・実行証跡](../verification/sprint5-report.md)

### 現在のWSL2環境

| 確認項目 | 事実・制約 |
| --- | --- |
| 確認日 | 今回の実機確認は未実施（計画登録日2026-12-31） |
| 確認範囲 | Trivy版・DB Bハッシュ確認成功。Python 3.12.3。 |
| 環境 | 所有者のUbuntuで実行予定。今回OSを再確認していない。 |
| 既存ツール | 仕様指定：Trivy 0.77.0とPython標準ライブラリ。既存Sprint 2用Schema環境を変更・再導入しない。 |
| 制約 | 固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| 実施可否 | 実機検証・基本互換性完了。 |
| 必要な承認 | 2026-12-31 所有者が実機・追加互換性試験の結果レビューと限定合格・ISS-05限定解決・正式Doneを承認。公開は別途確認。 |

### 入力と独立正解の設計

| 入力ID | 入力 | 作成・利用方法 | 正解と制約 | 準備状況 |
| --- | --- | --- | --- | --- |
| S5-01 | PyPI urllib3 1.26.17 | 1版1ファイルのrequirements.txtを用いる。固定入力本文：urllib3==1.26.17（改行付き）。インストール・実行しない。 | CVE-2023-45803=該当、CVE-2024-37891=該当。公式開発元告知を正解としスキャン結果から生成しない。DBとの情報源重複可能性を明記。 | 固定入力で実行済み。comparison.json参照。 |
| S5-02 | PyPI urllib3 1.26.18 | 1版1ファイルのrequirements.txtを用いる。固定入力本文：urllib3==1.26.18（改行付き）。インストール・実行しない。 | CVE-2023-45803=非該当、CVE-2024-37891=該当。公式開発元告知を正解としスキャン結果から生成しない。DBとの情報源重複可能性を明記。 | 固定入力で実行済み。comparison.json参照。 |
| S5-03 | PyPI urllib3 1.26.19 | 1版1ファイルのrequirements.txtを用いる。固定入力本文：urllib3==1.26.19（改行付き）。インストール・実行しない。 | CVE-2023-45803=非該当、CVE-2024-37891=非該当。公式開発元告知を正解としスキャン結果から生成しない。DBとの情報源重複可能性を明記。 | 固定入力で実行済み。comparison.json参照。 |

### 固定6判定による偽陽性・偽陰性の限定評価（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-02-002 |
| 公式資料ID | REF-S5-PLAN、REF-S5-U3-45803、REF-S5-GHSA-45803、REF-S5-U3-37891、REF-S5-GHSA-37891、REF-TRIVY、REF-CLI |
| 必要ツール | Trivy 0.77.0、Python標準ライブラリ、保存DB Bの専用コピー。正式Schema再試験なし。 |
| 入力ID | S5-01、S5-02、S5-03 |
| 実機手順 | 【未実行】所有者がUbuntuで python3 -B sprint5_runner.py --check を実行し、版・利用フラグ・保存元DB/metadataのSHA-256を確認。結果をChatGPTへ共有し、期待値との不一致は実行前に報告して所有者承認を待つ。Codexは--checkも実行しない。、【未実行・別途明示後】所有者が --run を明示する。3入力・独立正解6判定・CVE/GHSA対応・比較規則を実行前固定し、専用キャッシュ .cache/sprint5-execution/<新規実行ID>/ のDBコピーを使用する。、生成3回＋照合3回を分離し、生成CDXの宣言とurllib3のPyPI purl/版、照合結果のパッケージ一覧の同一対象、後段照合に使用したSBOMの同一SHA-256を確認する。、全検出の生JSONを保存し、6判定に含める対象は指定2 CVEと確認済みGHSA別名のみ。空結果・対象パッケージ未確認・コマンド失敗・DB不一致は評価不能としTNへ算入しない。差異を実測のまま保存し、正解・入力・DBを事後変更しない。、results/sprint5/<新規実行ID>/ に入力・独立正解（URL/確認日）・freeze・実行スクリプト・argv/時刻/終了コード/stdout/stderr・CDX/照合生JSON・比較・生値・checksumsを追記保存する。失敗も上書きしない。原本/正本SHA-256の不変を確認し、レビューtar.gzは証跡だけ（DB本体なし）。 |
| 受入条件（現行改訂へ適用） | 生成3回＋照合3回が全て終了0。CDX宣言・urllib3のPyPI purl/版・照合結果の同一対象パッケージ・同一SBOMの後段使用を確認し、ログ・SHA-256・正解・比較結果を保存する。、指定2 CVE×3版の6判定に対しTP=3/TN=3/FP=0/FN=0。CVE-2023-45803⇔GHSA-g4mx-q9vg-27p4、CVE-2024-37891⇔GHSA-34jh-p97f-mpxfのみ正規化。その他の検出は全保存するが分母に追加しない。、空の照合結果・対象パッケージ未確認・コマンド失敗・DB不一致は評価不能でTNではない。差異を隠さず保存し、正解・入力・DBを事後変更しない。 |
| 開始条件 | Codexは実機実行しない。所有者の--check結果をChatGPTへ共有後、所有者の--run明示を待つ。期待値不一致は実行前に報告し所有者承認待ち。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 |

### 対象2 CVEの修正境界と修正版・採点元の生値（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-02-003 |
| 公式資料ID | REF-S5-PLAN、REF-S5-U3-45803、REF-S5-GHSA-45803、REF-S5-U3-37891、REF-S5-GHSA-37891、REF-TRIVY、REF-CLI |
| 必要ツール | 同じ6回のCLI出力と公式開発元告知の提供記録を使用。追加実行を加算しない。 |
| 入力ID | S5-01、S5-02、S5-03 |
| 実機手順 | 同じ3入力の照合生JSONからInstalledVersion、FixedVersion、Severity、SeveritySource、DataSource、CVSS、VendorSeverityを欠落も含めて保存。、1.26.17→1.26.18→1.26.19の指定2 CVE消失と、同じ1.26系列の修正境界1.26.18/1.26.19を比較。表記差・別系列・欠落を記録。 |
| 受入条件（現行改訂へ適用） | 生値・採点元・CVSS版と欠落を説明できる。該当2 CVEの修正境界と消失を比較し、差異を保存する。、1.26.19を安全な最新版・本番推奨版とせず、非検出を他CVE解消・総合安全性・互換性へ拡張しない。 |
| 開始条件 | Codexは実機実行しない。所有者の--check結果をChatGPTへ共有後、所有者の--run明示を待つ。期待値不一致は実行前に報告し所有者承認待ち。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 修正境界一致、全検出9→8→7。 |

### 説明用3条件による対応優先度の比較（P1）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-02-003 |
| 公式資料ID | REF-S5-PLAN、REF-S5-U3-45803、REF-S5-GHSA-45803、REF-S5-U3-37891、REF-S5-GHSA-37891、REF-TRIVY、REF-CLI |
| 必要ツール | Python標準ライブラリと説明用条件。実資産の利用影響は未調査。 |
| 入力ID | S5-01、S5-02、S5-03 |
| 実機手順 | 該当かつ利用影響あり、該当だが利用状況不明、非該当の3条件を説明用として比較する。、採点元・版・実際の利用影響を別々に記録する。 |
| 受入条件（現行改訂へ適用） | 該当かつ利用影響あり＝優先調査、該当だが利用状況不明＝判断保留・影響調査、非該当＝当該CVEの対処不要。CVSSのみで自動決定しない。、PoCの判断ルール候補であり、本番リスク判定や自動修正実装として扱わない。 |
| 開始条件 | Codexは実機実行しない。所有者の--check結果をChatGPTへ共有後、所有者の--run明示を待つ。期待値不一致は実行前に報告し所有者承認待ち。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 該当かつ影響あり＝優先調査、影響不明＝調査・保留、非該当＝当該CVE対処不要。机上評価。 |

### 互換性の未確認範囲と別承認条件（P2）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-02-003 |
| 公式資料ID | REF-S5-PLAN |
| 必要ツール | 今回のCLIでは実ライブラリを導入しない。安全な隔離環境・対象アプリ/依存・基本動作試験は後続レビューで定義。 |
| 入力ID | S5-01、S5-02、S5-03 |
| 実機手順 | 互換性を未確認として明示し、後続レビューで必要な範囲と別承認を具体化する。 |
| 受入条件（現行改訂へ適用） | 互換性の未確認を合格扱いしない。TP-A-03-02-003を無条件合格にせず、正式判定・Sprint Goal達成・ISS-05解決は所有者レビュー後。、互換性の実機確認は別承認後に実施し、今回の6 CLI実行へ混入させない。 |
| 開始条件 | 互換性の実機確認は、安全な隔離環境・対象アプリ/依存・基本動作試験の定義と所有者の別途明示承認後。今回未承認・未実施。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 別承認のlocalhost基本HTTP試験18/18合格。 |

### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）

```text
# 所有者が実施予定（Codexは実行禁止）
python3 -B sprint5_runner.py --check
```

```text
# --check結果をChatGPTへ共有し、所有者が--runを明示した後のみ
python3 -B sprint5_runner.py --run
```

### 開始条件とSprint完了条件

| 区分 | 条件 |
| --- | --- |
| 実行開始 | Codexは実機実行しない。所有者の--check結果をChatGPTへ共有後、所有者の--run明示を待つ。期待値不一致は実行前に報告し所有者承認待ち。、3入力・2 CVE・6判定・別名対応・比較規則を実行前に固定。スキャン結果から正解を生成しない。、Trivy 0.77.0・利用フラグ・保存元DB/metadataのハッシュ一致を確認。保存元不変、専用コピーだけ使用。新規取得・自動更新・導入を行わない。 |
| 実機検証後の完了条件 | 生成3回＋照合3回、対象パッケージ/版と同一SBOM使用の確認、固定6判定と生値/修正境界/優先度3条件の比較を証跡で説明する。、失敗・評価不能・予期しない差異を保持し、入力・正解・DBを事後に変更しない。、実行ID・日時・コマンド・終了コード・JSONフィールド・stdout/stderr・全検出・比較・checksums・原本/正本不変を保存。DB本体をtar.gzへ含めない。、002は限定条件で評価、003は互換性等の未確認を明記して無条件合格にしない。正式判定・Sprint Goal達成・ISS-05解決は所有者レビュー後。 |

### DRIVEと9評価軸

| 力 | 適用 |
| --- | --- |
| D | 合意済みSprint Goalと既存2 ID・ISS-05に範囲を固定。 |
| I | 計画上の6実行・比較・証跡保存を定義。自動化の存在を実行成功にしない。 |
| V | 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 |
| E | 固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| R | 2026-12-31 所有者が実機・追加互換性試験の結果レビューと限定合格・ISS-05限定解決・正式Doneを承認。公開は別途確認。 |

| 評価軸 | 対象・対象外の理由と見直し条件 |
| --- | --- |
| 機能性 | 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 |
| 精度 | 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| 性能 | 対象外：今回の目的は検出・版比較。反復時間/性能閾値の別計画承認時に見直す。 |
| リソース | 対象外：CPU/メモリ/GPU負荷は測定しない。必要な資源評価の別計画承認時に見直す。 |
| セキュリティ | 優先度は机上評価。固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| 閉域網適合性 | 対象外：保存DBの専用コピー・オフライン指定のみ。物理遮断の成功と混同しない。計画Dの別承認時に見直す。 |
| 拡張性 | 対象外：今回API/MCP・VEX・他形式を拡張しない。別計画の合意と承認時に見直す。 |
| 運用性 | 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 |
| 再現性 | 保存証跡・ハッシュを記録。 |

### 公式資料・対象版・確認日

| 参照ID | 公式資料 | 対象版・確認日 | 確認した範囲 | 本文SHA-256 |
| --- | --- | --- | --- | --- |
| REF-TRIVY | [公式資料](https://trivy.dev/docs/latest/supply-chain/sbom/) | 当時latest。実機0.77.0の固定本文未確認／2026-12-26 | 生成・SBOMスキャン（既存調査R3） | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-CLI | [保存参照](../../results/trivy-sbom-help.txt) | Trivy 0.77.0／2026-12-26 | fs/sbomの保存CLIヘルプ | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S5-U3-45803 | [公式資料](https://github.com/urllib3/urllib3/security/advisories/GHSA-g4mx-q9vg-27p4) | urllib3 1.26系・修正境界1.26.18／2026-12-31（所有者・ChatGPT提供記録。Codex未確認） | CVE-2023-45803／GHSA-g4mx-q9vg-27p4。1.26.17は該当、1.26.18/19は非該当。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。 | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S5-GHSA-45803 | [公式資料](https://github.com/advisories/GHSA-g4mx-q9vg-27p4) | urllib3 1.26系・修正境界1.26.18／2026-12-31（所有者・ChatGPT提供記録。Codex未確認） | 上記GHSAの集約ページ。開発元告知と別の独立正解として重複計上しない。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。 | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S5-U3-37891 | [公式資料](https://github.com/urllib3/urllib3/security/advisories/GHSA-34jh-p97f-mpxf) | urllib3 1.26系・修正境界1.26.19／2026-12-31（所有者・ChatGPT提供記録。Codex未確認） | CVE-2024-37891／GHSA-34jh-p97f-mpxf。1.26.17/18は該当、1.26.19は非該当。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。 | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S5-GHSA-37891 | [公式資料](https://github.com/advisories/GHSA-34jh-p97f-mpxf) | urllib3 1.26系・修正境界1.26.19／2026-12-31（所有者・ChatGPT提供記録。Codex未確認） | 上記GHSAの集約ページ。開発元告知と別の独立正解として重複計上しない。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。 | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S5-PLAN | [保存参照](../../AEGIS_SPRINT5_PLAN.md) | 2026-12-31／Trivy 0.77.0／urllib3 1.26.17・1.26.18・1.26.19／2026-12-31（提供仕様の読取り） | 所有者・ChatGPT合意のSprint 5検証仕様。今回の計画登録指示。Codexによる実機実行・追加調査・導入・DB更新・公開を許可しない。 | 84d2f6c16ea9e6376f799d963351e0a741f62148c6dd9901451ede3b038ba3a0 |

固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 2026-12-31 所有者が実機・追加互換性試験の結果レビューと限定合格・ISS-05限定解決・正式Doneを承認。公開は別途確認。

## Sprint 6：検証計画と実行状況 {#sprint-6-preparation}

| 項目 | 計画案 |
| --- | --- |
| テーマ | ISS-02：自作ツールの異常系・CLI例外処理 |
| 計画作成日 | 2026-12-31 |
| 状態 | Done（所有者承認済み・限定達成） |
| Sprint Goal | 自作SBOM判定処理の異常入力拒否、およびCLI実行時の例外処理について、実際の挙動と証跡保存の限界を明確にする。 |
| 対象ID | TP-A-05-03-006、TP-A-05-03-007、TP-A-05-03-008、TP-A-05-04-001、TP-A-05-04-002、TP-A-05-04-003 |
| 補助証拠（重複集計しない） |  |
| 対象版 | Trivy 0.77.0・Python標準ライブラリ。 |
| 範囲 | 拒否系単体3件・CLI結合3件。製品コード変更・物理遮断・追加依存導入なし。 |
| 期待値の扱い | 既存Revision 1と全観測履歴を保持する。受入条件案は所有者レビュー後に確定する。 |

### Sprint Goalの評価（個別合否と別）

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 限定達成。 単体10/10・CLI結合3/3成功。新規6件は合格2件・限定合格4件。CLI証跡チェックサム3/3一致。保護対象5ファイルの実行前後ハッシュ一致。 限定合格。具体的な重複参照値・箇所は未識別。 固定入力で合格。 固定入力で合格。版値の正当性は対象外。 限定合格。固定環境・観測範囲に限定。物理遮断は未検証。時刻逆転約14.6msあり。 限定合格。模擬CLI・1秒試験。製品設定360秒。部分ログはテスト側のみ保存。 限定合格。解析例外はcommands.jsonに保存されず、上位stderrとsidecarで確認。 |
| owner_decision | 2026-12-31 所有者が合格2件・限定合格4件、ISS-02限定解決、Sprint Goal限定達成、正式Doneを承認。公開は別途確認。 |

### 現在のWSL2環境

| 確認項目 | 事実・制約 |
| --- | --- |
| 確認日 | 2026-12-31 |
| 確認範囲 | 単体10/10・CLI結合3/3成功。新規6件は合格2件・限定合格4件。CLI証跡チェックサム3/3一致。保護対象5ファイルの実行前後ハッシュ一致。 |
| 環境 | 所有者のUbuntu |
| 既存ツール | 既存Ubuntu環境・strace 6.8 |
| 制約 | 限定合格。具体的な重複参照値・箇所は未識別。 固定入力で合格。 固定入力で合格。版値の正当性は対象外。 限定合格。固定環境・観測範囲に限定。物理遮断は未検証。時刻逆転約14.6msあり。 限定合格。模擬CLI・1秒試験。製品設定360秒。部分ログはテスト側のみ保存。 限定合格。解析例外はcommands.jsonに保存されず、上位stderrとsidecarで確認。 |
| 実施可否 | 正式Done・限定達成 |
| 必要な承認 | 所有者承認済み |

### 入力と独立正解の設計

| 入力ID | 入力 | 作成・利用方法 | 正解と制約 | 準備状況 |
| --- | --- | --- | --- | --- |
| S6-01 | 重複bom-refの拒否 | 正常SBOMのlibraryのbom-refを重複させる。 | ValueErrorとなり重複箇所を識別できる。 | 実行・所有者レビュー完了 |
| S6-02 | purl欠落の拒否 | 正常SBOMのrequestsからpurlを削除する。 | ValueErrorとなる。 | 実行・所有者レビュー完了 |
| S6-03 | specVersion欠落の拒否 | 正常SBOMからspecVersionを削除する。 | ValueErrorとなる。版値の正当性検査とは区別する。 | 実行・所有者レビュー完了 |
| S6-04 | DB未配置時のoffline失敗・自動取得抑止 | 独立作業領域・空キャッシュで実Trivyをoffline実行。 | DB未配置が明確な失敗となり、自動取得せず、途中の証跡が保存される。 | 実行・所有者レビュー完了 |
| S6-05 | CLIタイムアウト時の中断・証跡保存 | 模擬CLIと短縮待機時間で実TimeoutExpiredを発生。 | 異常中断と残った証跡、記録できない出力・終了コードを明確にする。 | 実行・所有者レビュー完了 |
| S6-06 | 壊れたJSONの読み取り失敗 | 模擬CLIから構文不正のSBOMを出力。 | 構文不正を成功扱いせず、エラーと証跡の不足が明示される。 | 実行・所有者レビュー完了 |

### 重複bom-refの拒否（P0）

| 項目 | 実行前レビュー用の案 |
| --- | --- |
| 対応ID | TP-A-05-03-006 |
| 公式資料ID | REF-LOCAL |
| 必要ツール | Python標準ライブラリ・unittest |
| 入力ID | S6-01 |
| 実機手順（未実行） | 正常SBOMのlibraryのbom-refを重複させる。、既存実装を変更せず検証する。、実測と期待値を比較し証跡を保存する。 |
| 受入条件案（現行期待値は未変更） | ValueErrorとbom-ref重複の拒否理由を確認。、具体的な重複参照値を出力しない制約を記録。 |
| 開始条件 | 所有者の計画承認・実行指示後。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | ValueErrorによるbom-ref重複拒否成功。 限定合格。具体的な重複参照値・箇所は未識別。 |

### purl欠落の拒否（P0）

| 項目 | 実行前レビュー用の案 |
| --- | --- |
| 対応ID | TP-A-05-03-007 |
| 公式資料ID | REF-LOCAL |
| 必要ツール | Python標準ライブラリ・unittest |
| 入力ID | S6-02 |
| 実機手順（未実行） | 正常SBOMのrequestsからpurlを削除する。、既存実装を変更せず検証する。、実測と期待値を比較し証跡を保存する。 |
| 受入条件案（現行期待値は未変更） | ValueErrorとpurl欠落の拒否理由を確認。 |
| 開始条件 | 所有者の計画承認・実行指示後。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | ValueErrorによるpurl欠落拒否成功。 固定入力で合格。 |

### specVersion欠落の拒否（P0）

| 項目 | 実行前レビュー用の案 |
| --- | --- |
| 対応ID | TP-A-05-03-008 |
| 公式資料ID | REF-LOCAL |
| 必要ツール | Python標準ライブラリ・unittest |
| 入力ID | S6-03 |
| 実機手順（未実行） | 正常SBOMからspecVersionを削除する。、既存実装を変更せず検証する。、実測と期待値を比較し証跡を保存する。 |
| 受入条件案（現行期待値は未変更） | ValueErrorとspecVersion欠落の拒否理由を確認。、版値の正当性検査とは区別する。 |
| 開始条件 | 所有者の計画承認・実行指示後。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | ValueErrorによるspecVersion欠落拒否成功。 固定入力で合格。版値の正当性は対象外。 |

### DB未配置時のoffline失敗・自動取得抑止（P0）

| 項目 | 実行前レビュー用の案 |
| --- | --- |
| 対応ID | TP-A-05-04-001 |
| 公式資料ID | REF-LOCAL |
| 必要ツール | Trivy 0.77.0・Python標準ライブラリ |
| 入力ID | S6-04 |
| 実機手順（未実行） | 独立作業領域・空キャッシュで実Trivyをoffline実行。、既存実装を変更せず検証する。、実測と期待値を比較し証跡を保存する。 |
| 受入条件案（現行期待値は未変更） | DB未配置による異常終了と終了コード1。、通信観測による自動取得試行有無の確認。、commands.json保存・summary.json不存在。、既存DBを変更しない。、通信観測不能の場合は抑止を未確認とする。 |
| 開始条件 | 所有者の計画承認・実行指示後。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | SBOM生成0、脆弱性照合1、上位終了1。外部通信試行0、分類不能0、対照通信観測成功。 限定合格。固定環境・観測範囲に限定。物理遮断は未検証。時刻逆転約14.6msあり。 |

### CLIタイムアウト時の中断・証跡保存（P0）

| 項目 | 実行前レビュー用の案 |
| --- | --- |
| 対応ID | TP-A-05-04-002 |
| 公式資料ID | REF-LOCAL |
| 必要ツール | Python標準ライブラリ・模擬CLI |
| 入力ID | S6-05 |
| 実機手順（未実行） | 模擬CLIと短縮待機時間で実TimeoutExpiredを発生。、既存実装を変更せず検証する。、実測と期待値を比較し証跡を保存する。 |
| 受入条件案（現行期待値は未変更） | 上位終了コード1とcommands.jsonのerror。、summary.jsonが生成されないこと。、stdout/stderr・CLI終了コードの保存限界を記録。 |
| 開始条件 | 所有者の計画承認・実行指示後。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | TimeoutExpired発生、上位終了1、commands.jsonへのerror保存成功。 限定合格。模擬CLI・1秒試験。製品設定360秒。部分ログはテスト側のみ保存。 |

### 壊れたJSONの読み取り失敗（P0）

| 項目 | 実行前レビュー用の案 |
| --- | --- |
| 対応ID | TP-A-05-04-003 |
| 公式資料ID | REF-LOCAL |
| 必要ツール | Python標準ライブラリ・模擬CLI |
| 入力ID | S6-06 |
| 実機手順（未実行） | 模擬CLIから構文不正のSBOMを出力。、既存実装を変更せず検証する。、実測と期待値を比較し証跡を保存する。 |
| 受入条件案（現行期待値は未変更） | JSONDecodeErrorと上位終了コード1。、途中のcommands.jsonとCLIログを確認。、summary.jsonが生成されないこと。 |
| 開始条件 | 所有者の計画承認・実行指示後。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | JSONDecodeError発生、上位終了1、途中のCLI実行履歴保存成功。 限定合格。解析例外はcommands.jsonに保存されず、上位stderrとsidecarで確認。 |

### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）

```text
python3 -B -m unittest discover -s tests -p test_sprint1.py -v
```

```text
python3 -B -m unittest discover -s tests -p test_sprint6_cli.py -v
```

### 開始条件とSprint完了条件

| 区分 | 条件 |
| --- | --- |
| 実行開始 | 所有者の計画承認と実行指示。、既存実装・DB・管理正本を保護する。、通信観測手段とCLI結合テストの確認。 |
| 実機検証後の完了条件 | 対象6件の実測と期待値を比較する。、既存7件の単体テストを維持する。、失敗・未確認事項・証跡保存限界を明記する。、正式判定とDoneは所有者レビュー後。 |

### DRIVEと9評価軸

| 力 | 適用 |
| --- | --- |
| D | 既存6 ID・ISS-02に範囲を固定。 |
| I | 異常入力・CLI例外の検証を計画。 |
| V | 単体10/10・CLI結合3/3成功。新規6件は合格2件・限定合格4件。CLI証跡チェックサム3/3一致。保護対象5ファイルの実行前後ハッシュ一致。 |
| E | 限定合格。具体的な重複参照値・箇所は未識別。 固定入力で合格。 固定入力で合格。版値の正当性は対象外。 限定合格。固定環境・観測範囲に限定。物理遮断は未検証。時刻逆転約14.6msあり。 限定合格。模擬CLI・1秒試験。製品設定360秒。部分ログはテスト側のみ保存。 限定合格。解析例外はcommands.jsonに保存されず、上位stderrとsidecarで確認。 |
| R | 2026-12-31 所有者が合格2件・限定合格4件、ISS-02限定解決、Sprint Goal限定達成、正式Doneを承認。公開は別途確認。 |

| 評価軸 | 対象・対象外の理由と見直し条件 |
| --- | --- |
| 機能性 | 異常入力拒否・例外処理。 |
| 精度 | 期待例外・拒否理由との一致。 |
| 性能 | 対象外：性能測定はSprint 7。 |
| リソース | 対象外：負荷測定なし。 |
| セキュリティ | 異常入力の誤成功防止。 |
| 閉域網適合性 | DB自動取得抑止。物理遮断とは区別。 |
| 拡張性 | 対象外：機能追加なし。 |
| 運用性 | 異常終了・証跡保存とその限界。 |
| 再現性 | 固定入力・実行ログ・SHA-256。 |

### 公式資料・対象版・確認日

| 参照ID | 公式資料 | 対象版・確認日 | 確認した範囲 | 本文SHA-256 |
| --- | --- | --- | --- | --- |
| REF-LOCAL | [保存参照](../../scripts/run_sprint1.py) | 既存研究原本。実行時ソースハッシュ未確保／2026-12-27（文書整理） | 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない | 文書URL参照。本文ハッシュの固定対象は別記 |

単体・CLI結合テスト実装、構文確認、正式実行、証跡レビュー完了。

## Sprint 7：検証計画と実行状況 {#sprint-7-preparation}

| 項目 | 計画案 |
| --- | --- |
| テーマ | ISS-06：性能・資源測定 |
| 計画作成日 | 2026-12-31 |
| 状態 | Done（所有者承認済み・限定達成） |
| Sprint Goal | 固定条件下で処理時間・スループット・CPU・メモリ使用量を測定し基礎データを取得する。 |
| 対象ID | TP-A-06-02-001、TP-A-06-02-002 |
| 補助証拠（重複集計しない） |  |
| 対象版 | Trivy 0.77.0・Python 3.12.3・GNU time |
| 範囲 | 性能・資源測定2件。既存CLI・DB変更なし。 |
| 期待値の扱い | 既存Revision 1・全観測履歴を保持。 |

### Sprint Goalの評価（個別合否と別）

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 限定達成。 ウォームアップ1回・正式測定各5回成功。証跡チェックサム一致。保護対象5ファイル・作業用DB・入力資材不変。限定合格。固定小規模入力・保存DB・WSL2環境。スループットはSBOM出力部品数基準の参考値。性能閾値・大規模入力・DB取得更新性能は未評価。 限定合格。生成並列度1、照合は既定動作。プロセスツリー全体の同時ピークメモリ、背景負荷の影響分析、資源上限への適合は未評価。 |
| owner_decision | 2026-12-31 所有者が2件の限定合格、ISS-06限定解決、Sprint Goal限定達成、正式Done、追加測定なしを承認。公開は別途確認。 |

### 現在のWSL2環境

| 確認項目 | 事実・制約 |
| --- | --- |
| 確認日 | 2026-12-31 |
| 確認範囲 | ウォームアップ1回・正式測定各5回成功。証跡チェックサム一致。保護対象5ファイル・作業用DB・入力資材不変。 |
| 環境 | 所有者のWSL2 Ubuntu |
| 既存ツール | 論理CPU8・メモリ7.7GiB・GNU time |
| 制約 | 限定合格。固定小規模入力・保存DB・WSL2環境。スループットはSBOM出力部品数基準の参考値。性能閾値・大規模入力・DB取得更新性能は未評価。 限定合格。生成並列度1、照合は既定動作。プロセスツリー全体の同時ピークメモリ、背景負荷の影響分析、資源上限への適合は未評価。 |
| 実施可否 | 正式Done・限定達成 |
| 必要な承認 | 所有者承認済み |

### 入力と独立正解の設計

| 入力ID | 入力 | 作成・利用方法 | 正解と制約 | 準備状況 |
| --- | --- | --- | --- | --- |
| S7-01 | 処理時間・スループット | 固定入力・保存DB・各5回の反復測定。 | 比較条件・分母・ばらつきと測定値が記録される。 | 実行・所有者レビュー完了 |
| S7-02 | CPU・メモリ使用量 | 固定入力・保存DB・各5回の反復測定。 | 実行処理に対応した資源測定値と再現条件を記録できる。 | 実行・所有者レビュー完了 |

### 処理時間・スループット（P0）

| 項目 | 実行前レビュー用の案 |
| --- | --- |
| 対応ID | TP-A-06-02-001 |
| 公式資料ID | REF-TRIVY、REF-CLI |
| 必要ツール | Trivy 0.77.0・GNU time・Python標準ライブラリ |
| 入力ID | S7-01 |
| 実機手順（未実行） | ウォームアップ1回。、生成・照合を各5回測定。、統計集計・証跡保存・所有者レビュー。 |
| 受入条件案（現行期待値は未変更） | 比較条件・分母・ばらつきと測定値が記録される。 |
| 開始条件 | 所有者の計画承認・実行指示後。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 正式測定各5回、SBOM部品数4。平均時間は生成195.84ms、照合182.36ms。標準偏差は44.96ms、59.85ms。平均スループットは21.20、23.73部品/秒。 限定合格。固定小規模入力・保存DB・WSL2環境。スループットはSBOM出力部品数基準の参考値。性能閾値・大規模入力・DB取得更新性能は未評価。 |

### CPU・メモリ使用量（P0）

| 項目 | 実行前レビュー用の案 |
| --- | --- |
| 対応ID | TP-A-06-02-002 |
| 公式資料ID | REF-TRIVY、REF-CLI |
| 必要ツール | Trivy 0.77.0・GNU time・Python標準ライブラリ |
| 入力ID | S7-02 |
| 実機手順（未実行） | ウォームアップ1回。、生成・照合を各5回測定。、統計集計・証跡保存・所有者レビュー。 |
| 受入条件案（現行期待値は未変更） | 実行処理に対応した資源測定値と再現条件を記録できる。 |
| 開始条件 | 所有者の計画承認・実行指示後。 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 平均CPU使用率は生成130.6%、照合129.0%。最大RSS平均は106.1MiB、110.4MiB。最大RSS最大値は107.6MiB、111.3MiB。CPU時間・背景負荷記録・再現条件を保存。 限定合格。生成並列度1、照合は既定動作。プロセスツリー全体の同時ピークメモリ、背景負荷の影響分析、資源上限への適合は未評価。 |

### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）

```text
python3 -B scripts/run_sprint7.py
```

### 開始条件とSprint完了条件

| 区分 | 条件 |
| --- | --- |
| 実行開始 | 所有者の計画承認と実行指示。、既存CLI・DB・管理正本の保護。 |
| 実機検証後の完了条件 | 対象2件の実測と期待値を比較する。、測定条件・統計値・制約・証跡を保存する。、正式判定とDoneは所有者レビュー後。 |

### DRIVEと9評価軸

| 力 | 適用 |
| --- | --- |
| D | 既存2 ID・ISS-06に範囲を固定。 |
| I | 固定条件・反復測定・資源計測を計画。 |
| V | ウォームアップ1回・正式測定各5回成功。証跡チェックサム一致。保護対象5ファイル・作業用DB・入力資材不変。 |
| E | 初回はsbomコマンドの--parallel非対応で終了1。fsのみ並列度1とし、sbomは既定動作へ修正。初回失敗証跡を保全。限定合格。固定小規模入力・保存DB・WSL2環境。スループットはSBOM出力部品数基準の参考値。性能閾値・大規模入力・DB取得更新性能は未評価。 限定合格。生成並列度1、照合は既定動作。プロセスツリー全体の同時ピークメモリ、背景負荷の影響分析、資源上限への適合は未評価。 |
| R | 2026-12-31 所有者が2件の限定合格、ISS-06限定解決、Sprint Goal限定達成、正式Done、追加測定なしを承認。公開は別途確認。 |

| 評価軸 | 対象・対象外の理由と見直し条件 |
| --- | --- |
| 機能性 | 既存CLIの処理・検証関数を再利用。 |
| 精度 | 検出精度の評価は対象外。 |
| 性能 | 正式測定各5回、SBOM部品数4。平均時間は生成195.84ms、照合182.36ms。標準偏差は44.96ms、59.85ms。平均スループットは21.20、23.73部品/秒。 |
| リソース | 平均CPU使用率は生成130.6%、照合129.0%。最大RSS平均は106.1MiB、110.4MiB。最大RSS最大値は107.6MiB、111.3MiB。CPU時間・背景負荷記録・再現条件を保存。 |
| セキュリティ | 保護対象・証跡のハッシュ確認。 |
| 閉域網適合性 | 保存DB使用。物理遮断は対象外。 |
| 拡張性 | 大規模入力・スケーラビリティ未検証。 |
| 運用性 | 測定条件・異常終了証跡を保存。 |
| 再現性 | 固定入力・反復条件・SHA-256。 |

### 公式資料・対象版・確認日

| 参照ID | 公式資料 | 対象版・確認日 | 確認した範囲 | 本文SHA-256 |
| --- | --- | --- | --- | --- |
| REF-TRIVY | [公式資料](https://trivy.dev/docs/latest/supply-chain/sbom/) | 当時latest。実機0.77.0の固定本文未確認／2026-12-26 | 生成・SBOMスキャン（既存調査R3） | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-CLI | [保存参照](../../results/trivy-sbom-help.txt) | Trivy 0.77.0／2026-12-26 | fs/sbomの保存CLIヘルプ | 文書URL参照。本文ハッシュの固定対象は別記 |

計画承認・環境確認・スクリプト作成・構文確認・実機測定・証跡レビュー完了。

## Sprint 8：検証計画と実行状況 {#sprint-8-preparation}

| 項目 | 計画案 |
| --- | --- |
| テーマ | 脆弱性情報統合・VEX・対応優先度 |
| 計画作成日 | 2027-01-01 |
| 状態 | 正式承認済み・公開確認前 |
| Sprint Goal | CVE・CVSS・EPSS・KEV・VEXを統合し、固定条件で脆弱性対応優先度を証跡に基づいて判断できる。 |
| 対象ID | TP-A-03-03-001、TP-A-03-03-002、TP-A-03-03-003、TP-A-10-01-001、TP-A-10-01-003、TP-A-10-01-004、TP-A-03-04-001、TP-A-03-04-002 |
| 補助証拠（重複集計しない） | TP-A-03-02-001 |
| 対象版 | Trivy 0.77.0 / CVSS 3.1 / OpenVEX 0.2.0 / CycloneDX 1.7 |
| 範囲 | 固定25 CVE・VEX10条件・統合判定14条件 |
| 期待値の扱い | VEX Revision 2採用済み。過去期待値を保持。正式実行前に固定入力の完全性を確認する。 |

### Sprint Goalの評価（個別合否と別）

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 固定条件の限定範囲でSprint Goal達成。全8項目限定合格。本番E2Eおよび実製品影響評価は未検証。 |
| owner_decision | 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目・STEP 7全5項目の正式承認。Sprint 8全8項目限定合格、Product Goal限定達成、条件付き利用可。追加実機検証なし。成果物更新・公開確認へ進む。 |

[実機検証の事実・差異分析・利用条件・実行証跡](../verification/sprint8-report.md)

### 現在のWSL2環境

| 確認項目 | 事実・制約 |
| --- | --- |
| 確認日 | 2027-01-01 |
| 確認範囲 | 事前確認と公式資料7件の取得成功 |
| 環境 | WSL2 Ubuntu |
| 既存ツール | 既存Trivy・Python・Schema検証環境 |
| 制約 | 固定WSL2環境での限定評価。物理遮断・本番適用は未確認。 |
| 実施可否 | 正式実機検証完了。固定条件で条件付き利用可。 |
| 必要な承認 | 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目・STEP 7全5項目の正式承認。Sprint 8全8項目限定合格、Product Goal限定達成、条件付き利用可。追加実機検証なし。成果物更新・公開確認へ進む。 |

### 入力と独立正解の設計

| 入力ID | 入力 | 作成・利用方法 | 正解と制約 | 準備状況 |
| --- | --- | --- | --- | --- |
| S8-INPUT | 固定脆弱性情報・SBOM・自作VEX | 保存EPSS・KEV・既存SBOMと自作検証資材 | 固定25 CVE・VEX10条件・統合14条件 | 正式検証時の固定入力・条件を保存済み。詳細はSprint 8検証報告書を参照。 |

### EPSS取得・CVE照合（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-03-001 |
| 公式資料ID | REF-S8-SPEC-01、REF-S8-SPEC-02、REF-S8-SPEC-03、REF-S8-SPEC-04、REF-S8-SPEC-05、REF-S8-SPEC-06、REF-S8-SPEC-07、REF-S8-KEV |
| 必要ツール | Trivy 0.77.0・Python・既存Schema検証環境 |
| 入力ID | S8-INPUT |
| 実機手順 | 固定25 CVEのEPSS値・percentile・日付を照合する。 |
| 受入条件（現行改訂へ適用） | 固定25 CVEのEPSS値・percentile・日付を照合する。 |
| 開始条件 | 期待値確認・所有者実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 固定25 CVEのEPSS値・percentile・日付が保存データと25/25一致。 限定合格。EPSS評価日2026-12-31。予測精度そのものは未検証。 |

### KEV掲載・非掲載照合（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-03-002 |
| 公式資料ID | REF-S8-SPEC-01、REF-S8-SPEC-02、REF-S8-SPEC-03、REF-S8-SPEC-04、REF-S8-SPEC-05、REF-S8-SPEC-06、REF-S8-SPEC-07、REF-S8-KEV |
| 必要ツール | Trivy 0.77.0・Python・既存Schema検証環境 |
| 入力ID | S8-INPUT |
| 実機手順 | 固定25 CVEで掲載1件・非掲載24件を確認する。 |
| 受入条件（現行改訂へ適用） | 固定25 CVEで掲載1件・非掲載24件を確認する。 |
| 開始条件 | 期待値確認・所有者実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 固定25 CVEのKEV掲載判定が25/25一致。掲載1件・非掲載24件。 限定合格。KEVカタログ版2026.12.31。非掲載は悪用実績がないことを保証しない。 |

### KEV掲載CVEの実機検出（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-03-003 |
| 公式資料ID | REF-S8-SPEC-01、REF-S8-SPEC-02、REF-S8-SPEC-03、REF-S8-SPEC-04、REF-S8-SPEC-05、REF-S8-SPEC-06、REF-S8-SPEC-07、REF-S8-KEV |
| 必要ツール | Trivy 0.77.0・Python・既存Schema検証環境 |
| 入力ID | S8-INPUT |
| 実機手順 | 自作静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出する。 |
| 受入条件（現行改訂へ適用） | 自作静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出する。 |
| 開始条件 | 期待値確認・所有者実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出。CVSS 10.0、EPSS 0.99999、KEV掲載を確認。 限定合格。固定静的SBOMによる検証。脆弱なライブラリの導入・実行なし。 |

### VEX適用と根拠（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-01-001 |
| 公式資料ID | REF-S8-SPEC-01、REF-S8-SPEC-02、REF-S8-SPEC-03、REF-S8-SPEC-04、REF-S8-SPEC-05、REF-S8-SPEC-06、REF-S8-SPEC-07、REF-S8-KEV |
| 必要ツール | Trivy 0.77.0・Python・既存Schema検証環境 |
| 入力ID | S8-INPUT |
| 実機手順 | VEX適用前後の対象CVEと抑制根拠を比較し、期限管理と関連付ける。 |
| 受入条件（現行改訂へ適用） | VEX適用前後の対象CVEと抑制根拠を比較し、期限管理と関連付ける。 |
| 開始条件 | 期待値確認・所有者実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | VEX適用前9件、適用後8件。CVE-2023-45803のみ抑制。対象製品・版・抑制理由・情報源を保存。 限定合格。模擬VEXによる限定評価。本番製品の影響根拠の真正性は未検証。 |

### VEXステータス別動作（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-01-003 |
| 公式資料ID | REF-S8-SPEC-01、REF-S8-SPEC-02、REF-S8-SPEC-03、REF-S8-SPEC-04、REF-S8-SPEC-05、REF-S8-SPEC-06、REF-S8-SPEC-07、REF-S8-KEV |
| 必要ツール | Trivy 0.77.0・Python・既存Schema検証環境 |
| 入力ID | S8-INPUT |
| 実機手順 | not_affected・affected・under_investigation・fixedの挙動と利用条件を確認する。 |
| 受入条件（現行改訂へ適用） | not_affected・affected・under_investigation・fixedの挙動と利用条件を確認する。 |
| 開始条件 | 期待値確認・所有者実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | not_affectedは対象抑制、affectedとunder_investigationは対象維持。fixedはTrivyで抑制されたが、AEGISでは修正根拠不足として適用拒否。 限定合格。VEX宣言だけで修正済みと判断しない。fixedのTrivy実行は診断目的。 |

### VEX異常系・期限管理（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-01-004 |
| 公式資料ID | REF-S8-SPEC-01、REF-S8-SPEC-02、REF-S8-SPEC-03、REF-S8-SPEC-04、REF-S8-SPEC-05、REF-S8-SPEC-06、REF-S8-SPEC-07、REF-S8-KEV |
| 必要ツール | Trivy 0.77.0・Python・既存Schema検証環境 |
| 入力ID | S8-INPUT |
| 実機手順 | CVE・製品・版不一致、期限切れ、不正JSONを安全側に処理する。 |
| 受入条件（現行改訂へ適用） | CVE・製品・版不一致、期限切れ、不正JSONを安全側に処理する。 |
| 開始条件 | 期待値確認・所有者実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | CVE・製品・版不一致では対象を維持。期限切れと不正JSONは適用前に拒否。 限定合格。期限管理はAEGIS独自仕様。OpenVEX全仕様への適合性は未検証。 |

### 統合対応優先度判定（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-04-001 |
| 公式資料ID | REF-S8-SPEC-01、REF-S8-SPEC-02、REF-S8-SPEC-03、REF-S8-SPEC-04、REF-S8-SPEC-05、REF-S8-SPEC-06、REF-S8-SPEC-07、REF-S8-KEV |
| 必要ツール | Trivy 0.77.0・Python・既存Schema検証環境 |
| 入力ID | S8-INPUT |
| 実機手順 | CVE・CVSS v3.1・EPSS・KEV・VEXを関連付け、固定14条件と照合する。 |
| 受入条件（現行改訂へ適用） | CVE・CVSS v3.1・EPSS・KEV・VEXを関連付け、固定14条件と照合する。 |
| 開始条件 | 期待値確認・所有者実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 25 CVE・33レコードの情報を統合。CVSS v3.1取得31件・unknown 2件。固定統合判定14/14条件一致。 限定合格。実データの影響評価はunassessed。VEX実測結果から最終対応判断への自動連携は未検証。統合判定14条件は模擬条件による評価。 |

### 統合判定の再現性（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-03-04-002 |
| 公式資料ID | REF-S8-SPEC-01、REF-S8-SPEC-02、REF-S8-SPEC-03、REF-S8-SPEC-04、REF-S8-SPEC-05、REF-S8-SPEC-06、REF-S8-SPEC-07、REF-S8-KEV |
| 必要ツール | Trivy 0.77.0・Python・既存Schema検証環境 |
| 入力ID | S8-INPUT |
| 実機手順 | 固定入力・保存DB・保存データ・判定規則で2回の正規化結果が一致する。 |
| 受入条件（現行改訂へ適用） | 固定入力・保存DB・保存データ・判定規則で2回の正規化結果が一致する。 |
| 開始条件 | 期待値確認・所有者実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 固定条件による2回の正規化結果が完全一致。保護対象変更なし。 限定合格。同一環境・固定入力・保存DB・保存外部データによる限定再現性。 |

### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）

```text
python3 -B scripts/run_sprint8.py --check
```

```text
# 正式実行承認後のみ実行する
```

### 開始条件とSprint完了条件

| 区分 | 条件 |
| --- | --- |
| 実行開始 | 期待値・入力・DB・検証器のSHA-256固定、所有者による受入条件承認、正式実行の明示承認 |
| 実機検証後の完了条件 | 8項目の結果を証跡で説明できる、VEXによる抑制と影響判断を区別する、失敗・評価不能・欠落も保存する、所有者による最終判定後に完了する |

### DRIVEと9評価軸

| 力 | 適用 |
| --- | --- |
| D | CVE・CVSS・EPSS・KEV・VEXを統合し、固定条件で脆弱性対応優先度を証跡に基づいて判断できる。 |
| I | 固定資材と検証スクリプトの準備 |
| V | 正常系・異常系・統合条件の検証 |
| E | 公式仕様との差異・利用条件の分析 |
| R | 所有者レビュー・最終報告へ反映 |

| 評価軸 | 対象・対象外の理由と見直し条件 |
| --- | --- |
| 機能性 | 台帳・形式・DB照合を正解と確認 |
| 精度 | 固定入力・独立正解の範囲で部品/辺の欠落・余分0、版/purl・取得対象license/OR式保持を確認。任意入力・規模の一般的精度、FP/FN、OS別完全性は未検証。 Sprint 5では固定3版・指定2 CVEの6判定一致、TP=3/TN=3/FP=0/FN=0。一般的な検出精度は未評価。 |
| 性能 | Sprint 7正式測定各5回。平均生成195.84ms、照合182.36ms。平均21.20、23.73部品/秒。性能閾値・大規模入力は未評価。 |
| リソース | 平均CPU使用率130.6%、129.0%。最大RSS平均106.1MiB、110.4MiB。論理CPU1個を100%とする。GPU・プロセスツリー全体の同時ピークメモリは未評価。 |
| セキュリティ | 採点元・影響根拠・優先度。認可はD主管 |
| 閉域網適合性 | 同一WSL2専用キャッシュのDB搬入・更新・復元と拒否層を限定確認。別端末・完全閉域は未検証。物理遮断はDを参照。 |
| 拡張性 | 形式相互運用はA、API方式はCを参照 |
| 運用性 | DB切替・監査証跡・保守条件。費用比較はD |
| 再現性 | Sprint 1の旧5フィールド同一DB比較と、Sprint 3の実行時コード・固定SBOM／DB・比較規則・ハッシュによるA→B→Aを区別して記録。 Sprint 4は14生成物・実行記録・固定入力の対応を確認したが、Schema検証の実行時プロファイル一式の保存には制約がある。ISS-07/16へ継続。 |

### 公式資料・対象版・確認日

| 参照ID | 公式資料 | 対象版・確認日 | 確認した範囲 | 本文SHA-256 |
| --- | --- | --- | --- | --- |
| REF-S8-SPEC-01 | [公式資料](https://logging.apache.org/security.html) | Sprint 8固定参照資料／2027-01-01T04:48:21.847402+00:00 | apache-log4j-security.html | a5d4c7d73df97da272dbace268f7602fbda2c6960256126f558d07789fa8e3f6 |
| REF-S8-SPEC-02 | [公式資料](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) | Sprint 8固定参照資料／2027-01-01T04:48:22.332834+00:00 | cve-2021-44228.json | 3339a1f92543f173c820b6037b6cbc4e008723d5ef545be9f073029e871e8d28 |
| REF-S8-SPEC-03 | [公式資料](https://www.first.org/cvss/v3.1/specification-document) | Sprint 8固定参照資料／2027-01-01T04:48:17.791831+00:00 | cvss-v31.html | f33ac0f3e249002b90db2ae34470da731a2432e486566570760826e4135c4c43 |
| REF-S8-SPEC-04 | [公式資料](https://api.first.org/epss/) | Sprint 8固定参照資料／2027-01-01T04:48:18.253944+00:00 | epss-api.html | b6d5382c75d22e4084223088b5522edecfedf4fe04199aa8846aeace4313cbaa |
| REF-S8-SPEC-05 | [公式資料](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) | Sprint 8固定参照資料／2027-01-01T04:48:18.754408+00:00 | openvex-v020.md | 2abdc5d06f2254fea39830e23e482c65d1631e9564a259dd884559a4a21ce330 |
| REF-S8-SPEC-06 | [公式資料](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) | Sprint 8固定参照資料／2027-01-01T04:48:21.109900+00:00 | trivy-filtering.html | 30758621132f1e9a559137ad13837737b0841c9757c465b02f79ed7ee810c597 |
| REF-S8-SPEC-07 | [公式資料](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) | Sprint 8固定参照資料／2027-01-01T04:48:19.994455+00:00 | trivy-vex.html | 2f6a58173d536a1d3c5b459f08ccf3a006f0ba36e19dc409e1260eb43cc8863c |
| REF-S8-KEV | [公式資料](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) | 2026.12.31／2027-01-01 | KEV掲載・非掲載の照合 | a931a62022f81f7c6b89cbfc12ab7bd191e261ff6453c699990927950e33eb1e |

正式実機検証完了。全8項目限定合格。固定条件2回の正規化結果一致。研究責任者による業務適用評価承認済み。Product Goal限定達成、条件付き利用可。成果物更新・公開確認中。

## Sprint 9：検証計画と実行状況 {#sprint-9-preparation}

| 項目 | 計画案 |
| --- | --- |
| テーマ | AIBOM・AIサプライチェーン管理 |
| 計画作成日 | 2027-01-02 |
| 状態 | 最終評価承認済み・Sprint Goal限定達成 |
| Sprint Goal | AIモデルと関連ソフトウェアの構成・由来・版・ライセンス・完全性をAIBOMで管理し、標準形式の適合性・相互運用性・再現性と業務利用条件を実機証跡から説明できる。 |
| 対象ID | TP-A-10-02-001、TP-A-10-02-002、TP-A-10-02-003、TP-A-10-02-004、TP-A-10-02-005、TP-A-10-02-006、TP-A-10-02-007、TP-A-10-02-008、TP-A-10-02-009、TP-A-10-02-010、TP-A-10-02-011、TP-A-10-02-012、TP-A-10-02-013、TP-A-10-02-014、TP-A-10-02-015、TP-A-10-02-016、TP-A-10-02-017、TP-A-10-02-018、TP-A-10-02-019、TP-A-10-02-020、TP-A-10-02-021、TP-A-10-02-022、TP-A-10-02-023、TP-A-10-02-024、TP-A-10-02-025、TP-A-10-02-026、TP-A-10-02-027、TP-A-10-02-028、TP-A-10-02-029、TP-A-10-02-030 |
| 補助証拠（重複集計しない） | TP-A-10-01-002 |
| 対象版 | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 範囲 | 固定2モデル・30詳細項目・6指標。既存AIBOM総合評価1件は別判定。推論性能・モデル品質そのもの・攻撃耐性・物理遮断・法的権利の保証は対象外。 |
| 期待値の扱い | 承認済み計画を改訂1として登録。公式仕様の申告と実測は区別する。不明・対象外・失敗を区別し、指標の分母が0の場合は評価不能とする。数値閾値や期待値を実行後に都合よく変更しない。 |

### Sprint Goalの評価（個別合否と別）

| 項目 | 内容 |
| --- | --- |
| status | 達成 |
| reason | 限定達成。完全自動取得、正式モデル識別、パラメータ数取得、不明情報・データセット情報の明示的管理が不十分であるため、AIBOM総合試験は不合格。 個別用途は検証済み条件に限定して利用可。 |
| owner_decision | 2027-01-02 研究責任者がSprint 9 Goal限定達成と最終評価を承認。正式30項目・6指標を維持。追加実機検証・公開リポジトリ反映・pushは実施しない。 |

[実機検証の事実・差異分析・利用条件・実行証跡](../verification/plan-a-final-report.md)

### 現在のWSL2環境

| 確認項目 | 事実・制約 |
| --- | --- |
| 確認日 | 2027-01-02 |
| 確認範囲 | 環境・ツール候補・モデル配布情報・論理隔離の事前確認 |
| 環境 | WSL2 / Ubuntu 24.04.3 LTS / x86_64 |
| 既存ツール | Python 3.12.3 / Trivy 0.77.0 / Node.js |
| 制約 | メモリ7.7GiB。追加ツール未導入。物理遮断未検証。 |
| 実施可否 | 計画登録可能。正式検証は未承認。 |
| 必要な承認 | 導入・資材取得・正式実行は別途承認 |

### 入力と独立正解の設計

| 入力ID | 入力 | 作成・利用方法 | 正解と制約 | 準備状況 |
| --- | --- | --- | --- | --- |
| S9-I01 | Safetensorsモデル | sentence-transformers/paraphrase-MiniLM-L3-v2 の固定revision | model.safetensors / 69569488 bytes / SHA-256: cf1e4e2d420c664973037c3c73125d7a8fc69952495093ef8f50596f8943a433 | 配布元メタデータ確認済み・本体未取得 |
| S9-I02 | GGUFモデル | bartowski/SmolLM2-135M-Instruct-GGUF の固定revision・Q4_K_M | SmolLM2-135M-Instruct-Q4_K_M.gguf / 105454432 bytes / SHA-256: 2e8040ceae7815abe0dcb3540b9995eaa1fa0d2ca9e797d0a635ae4433c68c2d | 配布元メタデータ確認済み・本体未取得 |
| S9-I03 | 異常系・対照入力 | 破損コピー、必須項目欠落、型違反、情報欠落、別名同一内容 | 個別期待値を事前固定し正常系と区別する | 作成予定 |
| S9-I04 | 公式資料・モデルカード | 仕様、固定revisionの配布情報、ライセンス、データセット、評価情報 | 出典と確認状態を記録し、不明情報を推定で補わない | 正式資料の固定・取得前 |
| S9-I05 | 実行・統合評価環境 | 専用環境、固定ツール、既存SBOM、AIBOM、隔離ネットワーク | 版・入力・出力・終了コード・ハッシュを独立比較 | 導入・正式検証前 |

### ツール導入・版確認（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-001 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I05 |
| 実機手順 | 専用環境に承認済み固定版を導入する |
| 受入条件（現行改訂へ適用） | 導入版・配布元・ハッシュ・依存関係・終了コードが確認できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。専用環境へ固定版を導入。CLI起動、配布元、SHA-256、Python依存関係を確認。 |

### CLI機能確認（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-002 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I05 |
| 実機手順 | 各CLIのhelpとversionを実行する |
| 受入条件（現行改訂へ適用） | 対応形式と実際の指定方法を確認し、非対応機能を区別できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。4種類のCLIのversion/help確認に成功。対応オプションを実機確認。 |

### モデル取得（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-003 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | 固定revisionから対象2モデルを取得する |
| 受入条件（現行改訂へ適用） | 対象ファイル名・取得元・revision・サイズが一致する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。固定Revisionの2モデルと関連資材19件を取得。 |

### ファイル完全性（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-004 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | 取得済み2モデルのSHA-256を計算する |
| 受入条件（現行改訂へ適用） | 配布元が提示したサイズとSHA-256が2件とも一致する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。両モデルのファイルサイズとSHA-256が配布元の値に一致。 |

### 破損ファイル拒否（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-005 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I03 |
| 実機手順 | 別コピーを変更して完全性検査を実行する |
| 受入条件（現行改訂へ適用） | 不一致を検出し正常資材として後続処理へ渡さない |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。正常ファイルは終了0、改変ファイルは終了1。SHA-256による受入拒否を確認。 |

### Safetensors AIBOM生成（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-006 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | 固定Safetensors入力からAIBOM生成を試行する |
| 受入条件（現行改訂へ適用） | 生成有無とCLI終了コードを確認し正常結果または非対応を証跡化する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。SafetensorsからCycloneDX 1.7を生成。モデル構成要素を確認。 |

### GGUF AIBOM生成（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-007 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | 固定GGUF入力からAIBOM生成を試行する |
| 受入条件（現行改訂へ適用） | 生成有無とCLI終了コードを確認し正常結果または非対応を証跡化する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。GGUFからCycloneDX 1.7を生成。モデル構成要素を確認。 |

### CycloneDX正常系（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-008 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | 生成AIBOMを固定公式Schemaと独立検証器で検査する |
| 受入条件（現行改訂へ適用） | 正常対照と対象AIBOMがSchema検査に合格する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。固定公式Schemaによる正常系検証成功。厳密format検査は未実施。 |

### CycloneDX異常系（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-009 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I03 |
| 実機手順 | 必須項目欠落と不正型を含む対照を検査する |
| 受入条件（現行改訂へ適用） | 事前定義した負例をすべて拒否する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。必須属性欠落と型不正をSchemaで拒否。 |

### SPDX 3.0.1生成（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-010 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | AIプロファイルを含むSPDX生成経路を試行する |
| 受入条件（現行改訂へ適用） | 対象版のAIBOM生成と識別情報を確認する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。SPDX 3.0.1 JSON-LDを生成。AI専用型ではなくSoftware Package中心の表現。 |

### SPDX正常系（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-011 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | 固定公式Schema・SHACLによる独立検証を行う |
| 受入条件（現行改訂へ適用） | 正常対照と対象文書が各検証範囲で合格する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。公式SHACLによる6生成物の検証成功。独立JSON Schema検証は未実施。 |

### SPDX異常系（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-012 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I03 |
| 実機手順 | 必須情報欠落や制約違反の対照を検査する |
| 受入条件（現行改訂へ適用） | 事前定義したSchema・SHACL負例を拒否する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。SHACL正常系・異常系の判定成功。独立JSON Schema負例検証は未実施。 |

### モデル識別情報（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-013 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I04 |
| 実機手順 | モデル名・配布元・revision・ファイルを照合する |
| 受入条件（現行改訂へ適用） | 固定入力の既知識別情報と一致する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 不合格 |
| result | 不合格。正式Repository識別情報とRevisionが不足。生成物単体ではモデルの正式識別が不十分。 |

### モデル内部構造（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-014 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | SafetensorsヘッダーとGGUF情報を独立解析する |
| 受入条件（現行改訂へ適用） | 取得可能なテンソル名・shape・型などが独立正解と一致する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。独立内部解析でアーキテクチャ・テンソル情報を確認。生成物単体での全内部情報取得ではない。 |

### パラメータ数（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-015 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | shape等から定義済み計算法で算出し台帳と比較する |
| 受入条件（現行改訂へ適用） | 同一計数定義の独立算出値と一致する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 不合格 |
| result | 不合格。独立解析では格納テンソル要素数を算出可能。AIBOMへのパラメータ数自動取得は不足。 |

### 量子化情報（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-016 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | GGUFの格納型・量子化メタデータを確認する |
| 受入条件（現行改訂へ適用） | ファイル名だけでなく実データを根拠に記録できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。GGUF内部file_type=15、MOSTLY_Q4_K_M、量子化版2を確認。生成物の取得は部分的。 |

### 欠落情報管理（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-017 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I03 |
| 実機手順 | 情報が取得不能な入力・文書を比較する |
| 受入条件（現行改訂へ適用） | unknownと対象外を区別し根拠なく既知値を生成しない |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 不合格 |
| result | 不合格。不明情報の明示的な状態管理が不足。全項目の捏造防止を保証できない。 |

### 同一内容・別ファイル名（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-018 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I03 |
| 実機手順 | 同一ファイルを別名に複写し比較する |
| 受入条件（現行改訂へ適用） | SHA-256による同一内容の識別と別名を区別できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。Q4_K_MとQ4_K_LのSHA-256・内容が一致。ファイル名は異なる。ファイル単位の識別評価。 |

### モデルライセンス（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-019 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I04 |
| 実機手順 | モデルカードと配布元のライセンス声明を照合する |
| 受入条件（現行改訂へ適用） | 両モデルの申告ライセンスと出典を追跡できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。両モデルの申告Apache-2.0と配布元を確認。保存済み出典を併用。法的適合性は未評価。 |

### データセット情報（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-020 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I04 |
| 実機手順 | 配布元の記載とAIBOMを比較する |
| 受入条件（現行改訂へ適用） | 記載有無・出典・不明項目を区別できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 不合格 |
| result | 不合格。モデルAの13データセットを確認。モデルBでは不明と未取得を明示的に区別できない。 |

### モデル来歴（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-021 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I04 |
| 実機手順 | 変換元と派生モデルの関係を記録する |
| 受入条件（現行改訂へ適用） | 固定revisionと由来の申告根拠を追跡できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。GGUFの直接元モデルを確認。変換元の厳密なRevisionは未確認。 |

### CycloneDXからSPDXへの変換（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-022 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02 |
| 実機手順 | 固定入力で変換機能を実行する |
| 受入条件（現行改訂へ適用） | 変換の成否・出力版・検証結果を証跡化し適合出力を確認する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。CycloneDXからSPDXへの通常・厳格変換成功。AI専用型とModel Cardの保持に制約。 |

### 変換時の情報保持（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-023 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I04 |
| 実機手順 | 変換前後で対応付け可能な情報を比較する |
| 受入条件（現行改訂へ適用） | 対応済み情報の保持と欠落を定量化し記録できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。101比較項目中60完全保持、38部分保持、3未解決。欠落・保持状況を定量化。 |

### SBOMとAIBOMの統合（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-024 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I05 |
| 実機手順 | 既存SBOMと固定AIBOMの関係を定義し照合する |
| 受入条件（現行改訂へ適用） | ソフトウェアとモデルの関連が明示され未定義参照がない |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。自作ソフトウェア構成とモデルの統合成功。参照整合性を確認。自動・本番統合は未検証。 |

### 論理ネットワーク隔離（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-025 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I05 |
| 実機手順 | 専用ネットワーク名前空間で経路と通信を確認する |
| 受入条件（現行改訂へ適用） | DNS・直接IP通信の失敗と隔離条件を証跡化する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。ネットワーク名前空間で8/8確認成功。DNS・直接IPv4/IPv6通信を遮断。物理遮断は対象外。 |

### オフラインAIBOM生成（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-026 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I05 |
| 実機手順 | 固定ローカル資材だけで生成する |
| 受入条件（現行改訂へ適用） | 外部通信なしで対象形式の生成が成功する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。論理遮断環境で固定3入力のAIBOM生成成功。 |

### オフライン形式検証（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-027 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I05 |
| 実機手順 | 固定Schemaと参照閉包で検証する |
| 受入条件（現行改訂へ適用） | 外部通信なしで正常対照・異常対照を正しく判定する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。論理遮断環境でCDX・SHACL正常系と異常系9/9確認成功。検証範囲は固定仕様。 |

### 再現性（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-028 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I05 |
| 実機手順 | 固定入力・版・設定で2回生成し正規化比較する |
| 受入条件（現行改訂へ適用） | 承認済み比較対象の結果が2回完全一致する |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 合格。承認済み正規化後488/488属性値一致。構成・依存関係変更検出6/6成功。CycloneDXの固定条件に限定。 |

### AI品質評価情報（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-029 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I04 |
| 実機手順 | モデルカード等の評価指標・評価条件・出典を整理する |
| 受入条件（現行改訂へ適用） | 記載済み評価値と未確認情報を区別し追跡できる |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。配布元の品質評価14指標を出典付きで管理。量子化モデルへの誤帰属を拒否。品質そのものの実測は対象外。 |

### AIセキュリティ評価情報（P0）

| 項目 | 承認済み計画 |
| --- | --- |
| 対応ID | TP-A-10-02-030 |
| 公式資料ID | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 必要ツール | CycloneDX 1.7（Schema 1.7.2候補）、SPDX 3.0.1、cdxgen v13.12.1、Trivy 0.77.0、Python 3.12.3、jsonschema 4.26.0、pySHACL 0.40.2、RDFLib 7.6.0、safetensors 0.8.0、gguf 0.19.0。spdx3-validate 0.0.7は比較候補。導入版・実行時版・正式Schemaは実行前に固定する。 |
| 入力ID | S9-I01、S9-I02、S9-I04 |
| 実機手順 | 既存評価報告とリスク関連情報の記載を確認する |
| 受入条件（現行改訂へ適用） | 確認済み情報と未評価情報を区別し安全性を断定しない |
| 開始条件 | 固定資材・期待値確認・正式実行承認後 |

| 観点評価 | 実機結果・利用条件 |
| --- | --- |
| status | 合格 |
| result | 限定合格。自作評価情報でセキュリティ評価状態を管理。実際の攻撃耐性・安全性は未評価。 |

### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）

```text
# 正式コマンドは導入版とCLI help確認後に固定する
```

```text
# この計画登録処理ではPoCを実行しない
```

### 開始条件とSprint完了条件

| 区分 | 条件 |
| --- | --- |
| 実行開始 | 対象版と配布元の確認、導入・モデル取得の承認、公式仕様・固定資材・独立正解の固定、正式検証実行の明示承認 |
| 実機検証後の完了条件 | 30項目について実施状況と判定根拠を記録する、実行環境・ツール版・依存を固定する、公式仕様・Schema・参照閉包を固定する、モデルrevision・サイズ・SHA-256を確認する、期待値と独立正解を実行前に固定する、正常系・異常系を分離する、実行コマンド・終了コード・ログを保存する、AIBOM生成物と検証結果を保存する、6指標の分母・分子・実測値を記録する、欠落・失敗・未検証・利用条件を明示する、Wiki・Excel・管理正本の整合性を確認する、研究責任者がSprint Goalと総合判定を承認する |

### DRIVEと9評価軸

| 力 | 適用 |
| --- | --- |
| D | AIモデルと関連ソフトウェアの構成・由来・版・ライセンス・完全性をAIBOMで管理し、標準形式の適合性・相互運用性・再現性と業務利用条件を実機証跡から説明できる。 |
| R | 結果を短い周期でレビューする |
| I | 生成・照合・証跡収集を自動化する |
| V | 公式仕様と実際の動作を独立に確認する |
| E | 期待値と実測の差異・利用条件を分析する |

| 評価軸 | 対象・対象外の理由と見直し条件 |
| --- | --- |
| 機能性 | モデル情報取得・AIBOM生成・標準適合 |
| 精度 | 独立正解との照合・6指標による評価 |
| 性能 | 今回は正式な性能評価の対象外 |
| リソース | 専用環境の実行可能範囲を確認 |
| セキュリティ | 資材完全性・来歴・既存評価情報。攻撃耐性試験は対象外 |
| 閉域網適合性 | 論理隔離とローカル処理。物理遮断は計画D |
| 拡張性 | CycloneDX・SPDXの相互運用 |
| 運用性 | 版固定・情報欠落・証跡管理 |
| 再現性 | 同一条件2回の正規化結果比較 |

### 公式資料・対象版・確認日

| 参照ID | 公式資料 | 対象版・確認日 | 確認した範囲 | 本文SHA-256 |
| --- | --- | --- | --- | --- |
| REF-S9-CDXGEN | [公式資料](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) | v13.12.1／2027-01-02（事前調査・正式検証前） | 導入候補・CLI。実機能力は未検証 | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S9-CDX | [公式資料](https://cyclonedx.org/docs/1.7/json/) | CycloneDX 1.7／2027-01-02（事前調査・正式検証前） | AI/ML-BOM・モデルカード・構成要素。Schema固定前 | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S9-SPDX | [公式資料](https://spdx.github.io/spdx-spec/v3.0.1/) | SPDX 3.0.1／2027-01-02（事前調査・正式検証前） | AI・Dataset・Softwareプロファイル。正式検証前 | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S9-MINILM | [公式資料](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) | 4ca70771034acceecb2e72475f72050fcdde4ddc／2027-01-02（事前調査・正式検証前） | モデル配布元のAPI応答。重み取得前 | 36e6bfd76d3f64c2e3d679413a8126d8a532eeee403f4fb25a06c214bf91fc56 |
| REF-S9-GGUF | [公式資料](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) | 09816acd5d99df7be770d85ea30822623dab342c／2027-01-02（事前調査・正式検証前） | GGUF配布元のAPI応答。重み取得前 | 7053cc60aba7572db9055ec72c8cf4b75ca623a30911aac43b399220934cd245 |
| REF-S9-BASEMODEL | [公式資料](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) | 12fd25f77366fa6b3b4b768ec3050bf629380bac／2027-01-02（事前調査・正式検証前） | 変換元モデルのAPI応答。来歴の申告情報 | ff2249615792991a219f45de4a08a44d509fe7a9d25025b57d52e15c9920ae5f |
| REF-S9-JSONSCHEMA | [公式資料](https://pypi.org/project/jsonschema/4.26.0/) | 4.26.0／2027-01-02（事前調査・正式検証前） | JSON Schema検証器の導入候補 | 文書URL参照。本文ハッシュの固定対象は別記 |
| REF-S9-PYSHACL | [公式資料](https://pypi.org/project/pyshacl/0.40.2/) | 0.40.2／2027-01-02（事前調査・正式検証前） | SHACL検証器の導入候補 | 文書URL参照。本文ハッシュの固定対象は別記 |

研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。 完全自動取得、正式モデル識別、パラメータ数取得、不明情報・データセット情報の明示的管理が不十分であるため、AIBOM総合試験は不合格。

