# 大中小分類・テスト項目と実行履歴

> 過去判定は履歴です。現在の機能評価は[総合評価](./index.md)・各計画ページを参照してください。DB初回取得の現在の判定は合格です。再試験を含め同一目的の1項目として集計します。

> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `ae765ce6c255d58ee6c76d25b674b62a90b0b28619ae031194c8a0b1168e6cd8`。研究責任者による最終評価承認済み。Product Goal限定達成、Sprint 9 Goal限定達成。SBOMは条件付き利用可。AIBOM総合評価は利用判断保留、個別用途は検証済み条件に限定して利用可。計画Aは74件中、合格・限定合格69件、不合格5件、未検証0件。Sprint 9正式30項目は合格17件・限定合格9件・不合格4件を維持。全研究87件中、合格・限定合格69件、不合格5件、未検証13件。観測結果99件。。生成処理はPoCを実行しません。

| 計画 | 機能大分類 | 機能中分類 | 機能小分類 | 既存テストID | 最終判定 |
| --- | --- | --- | --- | --- | --- |
| TP-A | A-01 環境・入力管理 | 環境 | 対象環境・ツール版 | [TP-A-01-01-001](#tp-a-01-01-001) | 合格 |
| TP-A | A-01 環境・入力管理 | 入力 | 固定入力管理 | [TP-A-01-02-001](#tp-a-01-02-001) | 合格 |
| TP-A | A-02 SBOM管理 | 生成・部品情報 | CycloneDX生成・JSON読取 | [TP-A-02-01-001](#tp-a-02-01-001) | 合格 |
| TP-A | A-02 SBOM管理 | 生成・部品情報 | 部品名・版・purl | [TP-A-02-01-002](#tp-a-02-01-002) | 合格 |
| TP-A | A-02 SBOM管理 | 依存・ライセンス | 基本依存関係 | [TP-A-02-02-001](#tp-a-02-02-001) | 合格 |
| TP-A | A-02 SBOM管理 | 依存・ライセンス | 推移依存・ライセンス網羅性 | [TP-A-02-02-002](#tp-a-02-02-002) | 合格 |
| TP-A | A-02 SBOM管理 | 形式・相互運用 | 正式JSON Schema | [TP-A-02-03-001](#tp-a-02-03-001) | 合格 |
| TP-A | A-03 脆弱性管理 | 脆弱性照合 | 保存DBによる検出 | [TP-A-03-01-001](#tp-a-03-01-001) | 合格 |
| TP-A | A-03 脆弱性管理 | 脆弱性照合 | SBOM生成と照合の分離 | [TP-A-03-01-002](#tp-a-03-01-002) | 合格 |
| TP-A | A-03 脆弱性管理 | 精度・対応判断 | 採点元・CVSS・修正版情報 | [TP-A-03-02-001](#tp-a-03-02-001) | 合格 |
| TP-A | A-03 脆弱性管理 | 精度・対応判断 | 偽陽性・偽陰性 | [TP-A-03-02-002](#tp-a-03-02-002) | 合格 |
| TP-A | A-03 脆弱性管理 | 精度・対応判断 | 対応優先度・修正版の解消と互換性 | [TP-A-03-02-003](#tp-a-03-02-003) | 合格 |
| TP-A | A-04 脆弱性DB管理 | DB取得 | 初回取得・版記録 | [TP-A-04-01-001](#tp-a-04-01-001) | 合格 |
| TP-A | A-04 脆弱性DB管理 | 再現性 | 同一DB・入力による再評価 | [TP-A-04-02-001](#tp-a-04-02-001) | 合格 |
| TP-A | A-04 脆弱性DB管理 | DB運用 | 搬入・照合 | [TP-A-04-03-001](#tp-a-04-03-001) | 合格 |
| TP-A | A-04 脆弱性DB管理 | DB運用 | 更新差分 | [TP-A-04-03-002](#tp-a-04-03-002) | 合格 |
| TP-A | A-04 脆弱性DB管理 | DB運用 | 旧版復元 | [TP-A-04-03-003](#tp-a-04-03-003) | 合格 |
| TP-D | D-01 閉域網管理 | 物理遮断 | 通信遮断・観測 | [TP-D-04-04-001](#tp-d-04-04-001) | 未検証 |
| TP-A | A-05 検証ツール管理 | 実行・集計 | 生成モードの実機経路 | [TP-A-05-01-001](#tp-a-05-01-001) | 合格 |
| TP-A | A-05 検証ツール管理 | 実行・集計 | 件数・ID・深刻度集計 | [TP-A-05-02-001](#tp-a-05-02-001) | 合格 |
| TP-A | A-05 検証ツール管理 | 実行・集計 | 生成専用として照合を省略 | [TP-A-05-02-002](#tp-a-05-02-002) | 合格 |
| TP-A | A-05 検証ツール管理 | 入出力の拒否 | 空の照合結果 | [TP-A-05-03-001](#tp-a-05-03-001) | 合格 |
| TP-A | A-05 検証ツール管理 | 入出力の拒否 | 無関係な版だけの検出 | [TP-A-05-03-002](#tp-a-05-03-002) | 合格 |
| TP-A | A-05 検証ツール管理 | 入出力の拒否 | 入力ライブラリ欠落 | [TP-A-05-03-003](#tp-a-05-03-003) | 合格 |
| TP-A | A-05 検証ツール管理 | 入出力の拒否 | 未定義依存参照 | [TP-A-05-03-004](#tp-a-05-03-004) | 合格 |
| TP-A | A-05 検証ツール管理 | 入出力の拒否 | 非CycloneDX | [TP-A-05-03-005](#tp-a-05-03-005) | 合格 |
| TP-A | A-05 検証ツール管理 | 入出力の拒否 | bom-ref重複 | [TP-A-05-03-006](#tp-a-05-03-006) | 合格 |
| TP-A | A-05 検証ツール管理 | 入出力の拒否 | purl欠落 | [TP-A-05-03-007](#tp-a-05-03-007) | 合格 |
| TP-A | A-05 検証ツール管理 | 入出力の拒否 | specVersion欠落 | [TP-A-05-03-008](#tp-a-05-03-008) | 合格 |
| TP-A | A-05 検証ツール管理 | CLI例外処理 | DB欠落・自動取得抑止 | [TP-A-05-04-001](#tp-a-05-04-001) | 合格 |
| TP-A | A-05 検証ツール管理 | CLI例外処理 | タイムアウト・中断・保存 | [TP-A-05-04-002](#tp-a-05-04-002) | 合格 |
| TP-A | A-05 検証ツール管理 | CLI例外処理 | 不正JSONの読取失敗 | [TP-A-05-04-003](#tp-a-05-04-003) | 合格 |
| TP-A | A-06 非機能・運用品質 | 証跡 | 成功時証跡・チェックサム | [TP-A-06-01-001](#tp-a-06-01-001) | 合格 |
| TP-A | A-06 非機能・運用品質 | 性能・資源 | 処理時間・スループット | [TP-A-06-02-001](#tp-a-06-02-001) | 合格 |
| TP-A | A-06 非機能・運用品質 | 性能・資源 | CPU・メモリ | [TP-A-06-02-002](#tp-a-06-02-002) | 合格 |
| TP-A | A-02 SBOM管理 | 形式・相互運用 | SPDX形式比較 | [TP-A-06-03-001](#tp-a-06-03-001) | 合格 |
| TP-C | C-02 MCP連携 | ツール連携 | API・MCP・エージェント連携 | [TP-C-06-03-002](#tp-c-06-03-002) | 未検証 |
| TP-B | B-04 推論性能・資源 | GPU資源 | GPU負荷評価 | [TP-B-06-03-003](#tp-b-06-03-003) | 未検証 |
| TP-D | D-02 セキュリティ | 認証・認可 | アクセス・情報保護 | [TP-D-06-03-004](#tp-d-06-03-004) | 未検証 |
| TP-D | D-05 運用管理 | 継続運用 | 保守・費用 | [TP-D-06-03-005](#tp-d-06-03-005) | 未検証 |
| TP-A | A-07 拡張機能 | 脆弱性情報拡張 | VEXの用途・根拠 | [TP-A-10-01-001](#tp-a-10-01-001) | 合格 |
| TP-A | A-07 拡張機能 | AI資産台帳 | AIBOM・モデル由来台帳 | [TP-A-10-01-002](#tp-a-10-01-002) | 不合格 |
| TP-B | B-03 AI回答品質 | 用途適合・品質 | モデル品質と用途適合 | [TP-B-10-01-003](#tp-b-10-01-003) | 未検証 |
| TP-B | B-02 推論基盤 | 推論方式 | エンジン方式・CPU資源・性能比較 | [TP-B-10-01-004](#tp-b-10-01-004) | 未検証 |
| TP-B | B-05 モデル運用 | 資材管理 | モデル資材の閉域搬入 | [TP-B-10-01-005](#tp-b-10-01-005) | 未検証 |
| TP-C | C-01 API連携基盤 | API設計 | API化方式比較・設計 | [TP-C-10-01-006](#tp-c-10-01-006) | 未検証 |
| TP-C | C-03 エージェント制御 | タスク処理 | MCPによるエージェントタスク実行 | [TP-C-10-01-007](#tp-c-10-01-007) | 未検証 |
| TP-D | D-03 ガバナンス | ポリシー | 承認・監査 | [TP-D-10-01-008](#tp-d-10-01-008) | 未検証 |
| TP-D | D-04 信頼性 | 再現性・証跡 | 共通再現性・真正性 | [TP-D-10-01-009](#tp-d-10-01-009) | 未検証 |
| TP-D | D-06 共通技術評価 | 評価基準 | 共通比較・判断 | [TP-D-10-01-010](#tp-d-10-01-010) | 未検証 |
| TP-A | A-03 脆弱性管理 | 脆弱性情報拡張 | EPSS取得・CVE照合 | [TP-A-03-03-001](#tp-a-03-03-001) | 合格 |
| TP-A | A-03 脆弱性管理 | 脆弱性情報拡張 | KEV掲載・非掲載照合 | [TP-A-03-03-002](#tp-a-03-03-002) | 合格 |
| TP-A | A-03 脆弱性管理 | 脆弱性情報拡張 | KEV掲載CVEの実機検出 | [TP-A-03-03-003](#tp-a-03-03-003) | 合格 |
| TP-A | A-07 拡張機能 | VEX拡張 | VEXステータス別動作 | [TP-A-10-01-003](#tp-a-10-01-003) | 合格 |
| TP-A | A-07 拡張機能 | VEX拡張 | VEX異常系・期限管理 | [TP-A-10-01-004](#tp-a-10-01-004) | 合格 |
| TP-A | A-03 脆弱性管理 | 脆弱性情報拡張 | 統合対応優先度判定 | [TP-A-03-04-001](#tp-a-03-04-001) | 合格 |
| TP-A | A-03 脆弱性管理 | 脆弱性情報拡張 | 統合判定の再現性 | [TP-A-03-04-002](#tp-a-03-04-002) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 環境・資材管理 | ツール導入・版確認 | [TP-A-10-02-001](#tp-a-10-02-001) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 環境・資材管理 | CLI機能確認 | [TP-A-10-02-002](#tp-a-10-02-002) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 環境・資材管理 | モデル取得 | [TP-A-10-02-003](#tp-a-10-02-003) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 環境・資材管理 | ファイル完全性 | [TP-A-10-02-004](#tp-a-10-02-004) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 環境・資材管理 | 破損ファイル拒否 | [TP-A-10-02-005](#tp-a-10-02-005) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | AIBOM生成・標準適合 | Safetensors AIBOM生成 | [TP-A-10-02-006](#tp-a-10-02-006) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | AIBOM生成・標準適合 | GGUF AIBOM生成 | [TP-A-10-02-007](#tp-a-10-02-007) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | AIBOM生成・標準適合 | CycloneDX正常系 | [TP-A-10-02-008](#tp-a-10-02-008) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | AIBOM生成・標準適合 | CycloneDX異常系 | [TP-A-10-02-009](#tp-a-10-02-009) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | AIBOM生成・標準適合 | SPDX 3.0.1生成 | [TP-A-10-02-010](#tp-a-10-02-010) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | AIBOM生成・標準適合 | SPDX正常系 | [TP-A-10-02-011](#tp-a-10-02-011) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | AIBOM生成・標準適合 | SPDX異常系 | [TP-A-10-02-012](#tp-a-10-02-012) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | モデル情報・識別 | モデル識別情報 | [TP-A-10-02-013](#tp-a-10-02-013) | 不合格 |
| TP-A | A-08 AIBOM・AI資産管理 | モデル情報・識別 | モデル内部構造 | [TP-A-10-02-014](#tp-a-10-02-014) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | モデル情報・識別 | パラメータ数 | [TP-A-10-02-015](#tp-a-10-02-015) | 不合格 |
| TP-A | A-08 AIBOM・AI資産管理 | モデル情報・識別 | 量子化情報 | [TP-A-10-02-016](#tp-a-10-02-016) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | モデル情報・識別 | 欠落情報管理 | [TP-A-10-02-017](#tp-a-10-02-017) | 不合格 |
| TP-A | A-08 AIBOM・AI資産管理 | モデル情報・識別 | 同一内容・別ファイル名 | [TP-A-10-02-018](#tp-a-10-02-018) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 来歴・相互運用 | モデルライセンス | [TP-A-10-02-019](#tp-a-10-02-019) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 来歴・相互運用 | データセット情報 | [TP-A-10-02-020](#tp-a-10-02-020) | 不合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 来歴・相互運用 | モデル来歴 | [TP-A-10-02-021](#tp-a-10-02-021) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 来歴・相互運用 | CycloneDXからSPDXへの変換 | [TP-A-10-02-022](#tp-a-10-02-022) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 来歴・相互運用 | 変換時の情報保持 | [TP-A-10-02-023](#tp-a-10-02-023) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 来歴・相互運用 | SBOMとAIBOMの統合 | [TP-A-10-02-024](#tp-a-10-02-024) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 運用・再現性 | 論理ネットワーク隔離 | [TP-A-10-02-025](#tp-a-10-02-025) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 運用・再現性 | オフラインAIBOM生成 | [TP-A-10-02-026](#tp-a-10-02-026) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 運用・再現性 | オフライン形式検証 | [TP-A-10-02-027](#tp-a-10-02-027) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 運用・再現性 | 再現性 | [TP-A-10-02-028](#tp-a-10-02-028) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 運用・再現性 | AI品質評価情報 | [TP-A-10-02-029](#tp-a-10-02-029) | 合格 |
| TP-A | A-08 AIBOM・AI資産管理 | 運用・再現性 | AIセキュリティ評価情報 | [TP-A-10-02-030](#tp-a-10-02-030) | 合格 |

| 計画 | 大項目 | 中項目 | 小項目ID・名称 | 最終判定 |
| --- | --- | --- | --- | --- |
| TP-A | 01 環境・入力 | 01 正常・記録 | [TP-A-01-01-001：環境・対象版の記録](#tp-a-01-01-001) | 合格 |
| TP-A | 01 環境・入力 | 02 品質・比較 | [TP-A-01-02-001：固定入力の保存](#tp-a-01-02-001) | 合格 |
| TP-A | 02 SBOM生成・構造 | 01 出力・部品 | [TP-A-02-01-001：CycloneDX生成とJSON読取](#tp-a-02-01-001) | 合格 |
| TP-A | 02 SBOM生成・構造 | 01 出力・部品 | [TP-A-02-01-002：ライブラリ名・版・purlの保持](#tp-a-02-01-002) | 合格 |
| TP-A | 02 SBOM生成・構造 | 02 依存・網羅性 | [TP-A-02-02-001：依存参照の基本整合](#tp-a-02-02-001) | 合格 |
| TP-A | 02 SBOM生成・構造 | 02 依存・網羅性 | [TP-A-02-02-002：推移的依存・ライセンスの網羅性](#tp-a-02-02-002) | 合格 |
| TP-A | 02 SBOM生成・構造 | 03 正式Schema | [TP-A-02-03-001：正式JSON Schema適合](#tp-a-02-03-001) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 01 検出機能 | [TP-A-03-01-001：SBOMからの脆弱性検出](#tp-a-03-01-001) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 01 検出機能 | [TP-A-03-01-002：SBOM内の脆弱性項目と別スキャンの区別](#tp-a-03-01-002) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 02 精度・影響判断 | [TP-A-03-02-001：採点元・CVSS版・修正版情報の記録](#tp-a-03-02-001) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 02 精度・影響判断 | [TP-A-03-02-002：検出精度（偽陽性・偽陰性）](#tp-a-03-02-002) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 02 精度・影響判断 | [TP-A-03-02-003：対応優先度と修正版の解消・互換性](#tp-a-03-02-003) | 合格 |
| TP-A | 04 DB・閉域網 | 01 DB取得 | [TP-A-04-01-001：初回DB取得・版情報の記録（失敗と再試行）](#tp-a-04-01-001) | 合格 |
| TP-A | 04 DB・閉域網 | 02 更新抑止再現 | [TP-A-04-02-001：同一DB・入力での更新抑止再実行](#tp-a-04-02-001) | 合格 |
| TP-A | 04 DB・閉域網 | 03 搬入・更新・復帰 | [TP-A-04-03-001：別環境へのDB搬入・復元](#tp-a-04-03-001) | 合格 |
| TP-A | 04 DB・閉域網 | 03 搬入・更新・復帰 | [TP-A-04-03-002：DB更新による差分管理](#tp-a-04-03-002) | 合格 |
| TP-A | 04 DB・閉域網 | 03 搬入・更新・復帰 | [TP-A-04-03-003：DB旧版へのロールバック](#tp-a-04-03-003) | 合格 |
| TP-D | 04 DB・閉域網 | 04 物理遮断 | [TP-D-04-04-001：物理的な通信遮断での実行](#tp-d-04-04-001) | 未検証 |
| TP-A | 05 自作判定処理 | 01 実機モード | [TP-A-05-01-001：generateモードの実機実行](#tp-a-05-01-001) | 合格 |
| TP-A | 05 自作判定処理 | 02 正常系単体 | [TP-A-05-02-001：レコード件数・一意ID・深刻度の集計](#tp-a-05-02-001) | 合格 |
| TP-A | 05 自作判定処理 | 02 正常系単体 | [TP-A-05-02-002：scan省略時の生成のみ検査](#tp-a-05-02-002) | 合格 |
| TP-A | 05 自作判定処理 | 03 拒否系単体 | [TP-A-05-03-001：空のscanの拒否](#tp-a-05-03-001) | 合格 |
| TP-A | 05 自作判定処理 | 03 拒否系単体 | [TP-A-05-03-002：無関係な版の検出だけのscanを拒否](#tp-a-05-03-002) | 合格 |
| TP-A | 05 自作判定処理 | 03 拒否系単体 | [TP-A-05-03-003：入力ライブラリ欠落の拒否](#tp-a-05-03-003) | 合格 |
| TP-A | 05 自作判定処理 | 03 拒否系単体 | [TP-A-05-03-004：未定義の依存参照の拒否](#tp-a-05-03-004) | 合格 |
| TP-A | 05 自作判定処理 | 03 拒否系単体 | [TP-A-05-03-005：非CycloneDX形式の拒否](#tp-a-05-03-005) | 合格 |
| TP-A | 05 自作判定処理 | 03 拒否系単体 | [TP-A-05-03-006：重複bom-refの拒否](#tp-a-05-03-006) | 合格 |
| TP-A | 05 自作判定処理 | 03 拒否系単体 | [TP-A-05-03-007：purl欠落の拒否](#tp-a-05-03-007) | 合格 |
| TP-A | 05 自作判定処理 | 03 拒否系単体 | [TP-A-05-03-008：specVersion欠落の拒否](#tp-a-05-03-008) | 合格 |
| TP-A | 05 自作判定処理 | 04 CLI例外経路 | [TP-A-05-04-001：DB未配置時のoffline失敗・自動取得抑止](#tp-a-05-04-001) | 合格 |
| TP-A | 05 自作判定処理 | 04 CLI例外経路 | [TP-A-05-04-002：CLIタイムアウト時の中断・証跡保存](#tp-a-05-04-002) | 合格 |
| TP-A | 05 自作判定処理 | 04 CLI例外経路 | [TP-A-05-04-003：壊れたJSONの読み取り失敗](#tp-a-05-04-003) | 合格 |
| TP-A | 06 証跡・非機能・連携 | 01 証跡 | [TP-A-06-01-001：成功runの証跡・チェックサム](#tp-a-06-01-001) | 合格 |
| TP-A | 06 証跡・非機能・連携 | 02 性能・資源 | [TP-A-06-02-001：処理時間・スループット](#tp-a-06-02-001) | 合格 |
| TP-A | 06 証跡・非機能・連携 | 02 性能・資源 | [TP-A-06-02-002：CPU・メモリ使用量](#tp-a-06-02-002) | 合格 |
| TP-A | 06 証跡・非機能・連携 | 03 将来の評価領域 | [TP-A-06-03-001：SPDX比較](#tp-a-06-03-001) | 合格 |
| TP-C | 06 証跡・非機能・連携 | 03 将来の評価領域 | [TP-C-06-03-002：API・MCP・エージェント連携](#tp-c-06-03-002) | 未検証 |
| TP-B | 06 証跡・非機能・連携 | 03 将来の評価領域 | [TP-B-06-03-003：GPU負荷の評価](#tp-b-06-03-003) | 未検証 |
| TP-D | 06 証跡・非機能・連携 | 03 将来の評価領域 | [TP-D-06-03-004：認証認可・情報保護](#tp-d-06-03-004) | 未検証 |
| TP-D | 06 証跡・非機能・連携 | 03 将来の評価領域 | [TP-D-06-03-005：保守・費用の比較](#tp-d-06-03-005) | 未検証 |
| TP-A | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-A-10-01-001：VEX適用と根拠](#tp-a-10-01-001) | 合格 |
| TP-A | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-A-10-01-002：AIBOM・モデル由来台帳](#tp-a-10-01-002) | 不合格 |
| TP-B | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-B-10-01-003：モデル品質と用途適合](#tp-b-10-01-003) | 未検証 |
| TP-B | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-B-10-01-004：推論方式とCPU資源・性能比較](#tp-b-10-01-004) | 未検証 |
| TP-B | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-B-10-01-005：モデル資材の閉域搬入](#tp-b-10-01-005) | 未検証 |
| TP-C | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-C-10-01-006：API化方式の比較・設計](#tp-c-10-01-006) | 未検証 |
| TP-C | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-C-10-01-007：エージェント・MCPのタスク実行](#tp-c-10-01-007) | 未検証 |
| TP-D | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-D-10-01-008：ポリシー・承認・監査の評価](#tp-d-10-01-008) | 未検証 |
| TP-D | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-D-10-01-009：共通再現性・証跡と真正性](#tp-d-10-01-009) | 未検証 |
| TP-D | 10 新規設計の研究課題 | 01 方式・用途評価 | [TP-D-10-01-010：方式比較の共通条件・判断](#tp-d-10-01-010) | 未検証 |
| TP-A | 03 脆弱性照合・判断 | 03 脆弱性情報拡張 | [TP-A-03-03-001：EPSS取得・CVE照合](#tp-a-03-03-001) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 03 脆弱性情報拡張 | [TP-A-03-03-002：KEV掲載・非掲載照合](#tp-a-03-03-002) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 03 脆弱性情報拡張 | [TP-A-03-03-003：KEV掲載CVEの実機検出](#tp-a-03-03-003) | 合格 |
| TP-A | 10 新規設計の研究課題 | 01 VEX拡張 | [TP-A-10-01-003：VEXステータス別動作](#tp-a-10-01-003) | 合格 |
| TP-A | 10 新規設計の研究課題 | 01 VEX拡張 | [TP-A-10-01-004：VEX異常系・期限管理](#tp-a-10-01-004) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 04 脆弱性情報拡張 | [TP-A-03-04-001：統合対応優先度判定](#tp-a-03-04-001) | 合格 |
| TP-A | 03 脆弱性照合・判断 | 04 脆弱性情報拡張 | [TP-A-03-04-002：統合判定の再現性](#tp-a-03-04-002) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-001：ツール導入・版確認](#tp-a-10-02-001) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-002：CLI機能確認](#tp-a-10-02-002) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-003：モデル取得](#tp-a-10-02-003) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-004：ファイル完全性](#tp-a-10-02-004) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-005：破損ファイル拒否](#tp-a-10-02-005) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-006：Safetensors AIBOM生成](#tp-a-10-02-006) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-007：GGUF AIBOM生成](#tp-a-10-02-007) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-008：CycloneDX正常系](#tp-a-10-02-008) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-009：CycloneDX異常系](#tp-a-10-02-009) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-010：SPDX 3.0.1生成](#tp-a-10-02-010) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-011：SPDX正常系](#tp-a-10-02-011) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-012：SPDX異常系](#tp-a-10-02-012) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-013：モデル識別情報](#tp-a-10-02-013) | 不合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-014：モデル内部構造](#tp-a-10-02-014) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-015：パラメータ数](#tp-a-10-02-015) | 不合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-016：量子化情報](#tp-a-10-02-016) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-017：欠落情報管理](#tp-a-10-02-017) | 不合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-018：同一内容・別ファイル名](#tp-a-10-02-018) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-019：モデルライセンス](#tp-a-10-02-019) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-020：データセット情報](#tp-a-10-02-020) | 不合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-021：モデル来歴](#tp-a-10-02-021) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-022：CycloneDXからSPDXへの変換](#tp-a-10-02-022) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-023：変換時の情報保持](#tp-a-10-02-023) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-024：SBOMとAIBOMの統合](#tp-a-10-02-024) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-025：論理ネットワーク隔離](#tp-a-10-02-025) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-026：オフラインAIBOM生成](#tp-a-10-02-026) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-027：オフライン形式検証](#tp-a-10-02-027) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-028：再現性](#tp-a-10-02-028) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-029：AI品質評価情報](#tp-a-10-02-029) | 合格 |
| TP-A | 10 新規設計の研究課題 | 02 AIBOM詳細評価 | [TP-A-10-02-030：AIセキュリティ評価情報](#tp-a-10-02-030) | 合格 |

## TP-A-01-01-001：環境・対象版の記録 {#tp-a-01-01-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-01 環境・入力管理 / 環境 / 対象環境・ツール版 |
| 計画・分類（ID発行時の分類） | TP-A / 01 環境・入力 / 01 正常・記録 / 001 |
| 評価対象 | 検証基盤 |
| 検証方法（計画） | 保存証跡照合 |
| 期待値改訂 | 1 |
| 検証目的 | 結果を対象版に結び付ける。再現性。 |
| 公式文書・該当箇所・対象版 | T-CLI（Trivy 0.77.0、2026-12-26の保存済みヘルプ）；E-ENV |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 当時のUbuntu 24.04系WSL2、Python・Trivy導入済み。DB情報は専用キャッシュの記録を使う。 |
| 実行手順 | 当時の`python3 --version`・`trivy --version`と各runのversionログを参照する。 |
| 期待結果 | 使用したOS・ランタイム・ツール版を特定できる。 |
| 公式仕様との差異 | 保存CLIヘルプとの相違を示す記録なし。ただし版固定Web本文は未確認のため、公式仕様への完全適合は未判定。 |
| 利用可否・制約 | 当該環境に限り条件付き利用可。別OS・別版との互換性は未判断。 |
| 備考・技術Tips | [環境JSON](../../results/environment.json)；[オンラインversion出力](../../results/sprint1/20261226T080728.845966Z/version.stdout.log)。端末の識別子を機能要件にはしない。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0001 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0001 / S1-01-01-001 | Python 3.12.3、Trivy 0.77.0。環境確認と各version CLIは終了コード0。 | 合格 |  /  /  | [環境JSON](../../results/environment.json)；[オンラインversion出力](../../results/sprint1/20261226T080728.845966Z/version.stdout.log)。端末の識別子を機能要件にはしない。 |

## TP-A-01-02-001：固定入力の保存 {#tp-a-01-02-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-01 環境・入力管理 / 入力 / 固定入力管理 |
| 計画・分類（ID発行時の分類） | TP-A / 01 環境・入力 / 02 品質・比較 / 001 |
| 評価対象 | 検証基盤 |
| 検証方法（計画） | 保存証跡照合 |
| 期待値改訂 | 1 |
| 検証目的 | 解析入力と実行結果の対応を保つ。再現性。 |
| 公式文書・該当箇所・対象版 | L-CODE；T-PY（当時latest、2026-12-26、実機0.77.0） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | `requests==2.19.1`、`urllib3==1.24.1`、`Jinja2==2.10.1`を列挙した解析専用テキスト。実体をインストール・実行しない。 |
| 実行手順 | 当時の各モードは入力を`requirements.input.txt`へコピーして生成に使用した。元入力と保存コピー・ハッシュを参照する。 |
| 期待結果 | 入力3種の版と保存コピーが識別できる。入力は完全な依存環境と扱わない。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 固定テキストの解析に利用可。入力から未記載の依存を補完したとは言えない。 |
| 備考・技術Tips | [元入力](../../samples/python/requirements.txt)；[保存入力](../../results/sprint1/20261226T080728.845966Z/requirements.input.txt)；[チェックサム](../../results/sprint1/20261226T080728.845966Z/sha256sums.txt)。インストールを行う工程は保存コマンド・実装にないが、環境全体の操作監査を証明する項目ではない。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0002 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0002 / S1-01-02-001 | 成功3runに入力コピーとチェックサムが存在。初回失敗runにも入力コピーが残る。コピー操作単独の終了コードは記録なし。 | 合格 |  /  /  | [元入力](../../samples/python/requirements.txt)；[保存入力](../../results/sprint1/20261226T080728.845966Z/requirements.input.txt)；[チェックサム](../../results/sprint1/20261226T080728.845966Z/sha256sums.txt)。インストールを行う工程は保存コマンド・実装にないが、環境全体の操作監査を証明する項目ではない。 |

## TP-A-02-01-001：CycloneDX生成とJSON読取 {#tp-a-02-01-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-02 SBOM管理 / 生成・部品情報 / CycloneDX生成・JSON読取 |
| 計画・分類（ID発行時の分類） | TP-A / 02 SBOM生成・構造 / 01 出力・部品 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 依存テキストからSBOMを得る。機能性。 |
| 公式文書・該当箇所・対象版 | T-SBOM・T-PY（当時のlatest参照、2026-12-26）；実機Trivy 0.77.0／CycloneDX 1.7；T-CLI |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 固定入力3種。DBを更新せず、`--format cyclonedx`、脆弱性スキャナーを有効化しない。 |
| 実行手順 | 当時のonline runで`generate`を実行し、PythonのJSON読取・`inspect()`で確認した。全引数はBのcommands参照。 |
| 期待結果 | 生成CLIが0、生成JSONが読め、`bomFormat`がCycloneDX、`specVersion`を持つ。1.7は観測値であり事前固定の合格条件ではない。 |
| 公式仕様との差異 | 当時のWeb資料の概要に反する事象は記録されていない。0.77.0の版固定仕様・CycloneDX 1.7正式Schemaへの適合は未判定。 |
| 利用可否・制約 | 当該入力での生成は利用可。正式Schema適合を保証しない。 |
| 備考・技術Tips | [B commands](../../results/sprint1/20261226T080728.845966Z/commands.json)；[SBOM](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[summary](../../results/sprint1/20261226T080728.845966Z/summary.json)。`$schema`は宣言であり実際の検証記録ではない。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-CDX | [公式文書](http://cyclonedx.org/schema/bom-1.7.schema.json) $schema宣言。本文・参照一式・正式検証は未確認；CycloneDX 1.7；確認日 2026-12-26（出力観察のみ）；[保存参照](../verification/sprint1-test-plan.md#reference-sources) |
| 参照 REF-PY | [公式文書](https://trivy.dev/docs/latest/coverage/language/python/) requirements固定版と推移的依存（R9）；当時latest、実機0.77.0；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0003 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0003 / S1-02-01-001 | B・C・Dでgenerate CLIは0、`bomFormat=CycloneDX`、`specVersion=1.7`。 | 合格 |  /  /  | [B commands](../../results/sprint1/20261226T080728.845966Z/commands.json)；[SBOM](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[summary](../../results/sprint1/20261226T080728.845966Z/summary.json)。`$schema`は宣言であり実際の検証記録ではない。 |

## TP-A-02-01-002：ライブラリ名・版・purlの保持 {#tp-a-02-01-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-02 SBOM管理 / 生成・部品情報 / 部品名・版・purl |
| 計画・分類（ID発行時の分類） | TP-A / 02 SBOM生成・構造 / 01 出力・部品 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 入力部品の識別情報を確認する。機能性・再現性。 |
| 公式文書・該当箇所・対象版 | T-SBOM・T-PY（当時のlatest参照、2026-12-26）；実機Trivy 0.77.0／CycloneDX 1.7；L-CODE |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | BのSBOMと固定入力。`components`と`metadata.component`を区別する。 |
| 実行手順 | 当時の基本検査とSBOM観察に対応。`components[].name/version/purl`を入力と照合する。 |
| 期待結果 | 入力3ライブラリの名前・版・purlを確認できる。 |
| 公式仕様との差異 | 当時のWeb資料の概要に反する事象は記録されていない。0.77.0の版固定仕様・CycloneDX 1.7正式Schemaへの適合は未判定。 |
| 利用可否・制約 | 確認した3部品の識別に利用可。`inspect()`はpurlの存在のみ検査し、内容の正しさや一意性を一般に検証する実装ではない。 |
| 備考・技術Tips | [SBOM](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[部品集計](../../results/sprint1/20261226T080728.845966Z/summary.json)；[実装](../../scripts/run_sprint1.py)。JSON内の実値の保持と自動検査の保証範囲は別。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-CDX | [公式文書](http://cyclonedx.org/schema/bom-1.7.schema.json) $schema宣言。本文・参照一式・正式検証は未確認；CycloneDX 1.7；確認日 2026-12-26（出力観察のみ）；[保存参照](../verification/sprint1-test-plan.md#reference-sources) |
| 参照 REF-PY | [公式文書](https://trivy.dev/docs/latest/coverage/language/python/) requirements固定版と推移的依存（R9）；当時latest、実機0.77.0；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0004 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0004 / S1-02-01-002 | componentsは依存ファイル1＋library3の4件。purlは`pkg:pypi/jinja2@2.10.1`、`pkg:pypi/requests@2.19.1`、`pkg:pypi/urllib3@1.24.1`。summary生成済み。専用の観察コマンドの終了コードは記録なし。 | 合格 |  /  /  | [SBOM](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[部品集計](../../results/sprint1/20261226T080728.845966Z/summary.json)；[実装](../../scripts/run_sprint1.py)。JSON内の実値の保持と自動検査の保証範囲は別。 |

## TP-A-02-02-001：依存参照の基本整合 {#tp-a-02-02-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-02 SBOM管理 / 依存・ライセンス / 基本依存関係 |
| 計画・分類（ID発行時の分類） | TP-A / 02 SBOM生成・構造 / 02 依存・網羅性 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 未定義参照がないことと出力された辺を確認する。機能性。 |
| 公式文書・該当箇所・対象版 | T-SBOM・T-PY（当時のlatest参照、2026-12-26）；実機Trivy 0.77.0／CycloneDX 1.7；L-CODE |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | B・C・DのSBOM、rootの`bom-ref`とcomponents。 |
| 実行手順 | 当時の`inspect()`で重複・参照先存在を検査し、`dependencies`のroot→依存ファイル→3libraryを観察した。 |
| 期待結果 | 出力に未定義参照がなく、観察した入力への経路がある。 |
| 公式仕様との差異 | 当時のWeb資料の概要に反する事象は記録されていない。0.77.0の版固定仕様・CycloneDX 1.7正式Schemaへの適合は未判定。 |
| 利用可否・制約 | 出力済み辺の基本確認に利用可。完全な推移的依存グラフの正しさは保証しない。 |
| 備考・技術Tips | [dependencies](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[summary](../../results/sprint1/20261226T080728.845966Z/summary.json)；[inspect](../../scripts/run_sprint1.py)。参照検査の成功と依存網羅性を混同しない。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-CDX | [公式文書](http://cyclonedx.org/schema/bom-1.7.schema.json) $schema宣言。本文・参照一式・正式検証は未確認；CycloneDX 1.7；確認日 2026-12-26（出力観察のみ）；[保存参照](../verification/sprint1-test-plan.md#reference-sources) |
| 参照 REF-PY | [公式文書](https://trivy.dev/docs/latest/coverage/language/python/) requirements固定版と推移的依存（R9）；当時latest、実機0.77.0；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0005 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0005 / S1-02-02-001 | root→requirements.txt→3libraryの辺があり、libraryのdependsOnは空。成功runのsummaryあり。独立したSchema検査の終了コードはない。 | 合格 |  /  /  | [dependencies](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[summary](../../results/sprint1/20261226T080728.845966Z/summary.json)；[inspect](../../scripts/run_sprint1.py)。参照検査の成功と依存網羅性を混同しない。 |

## TP-A-02-02-002：推移的依存・ライセンスの網羅性 {#tp-a-02-02-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-02 SBOM管理 / 依存・ライセンス / 推移依存・ライセンス網羅性 |
| 計画・分類（ID発行時の分類） | TP-A / 02 SBOM生成・構造 / 02 依存・網羅性 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 3 |
| 検証目的 | 台帳の完全性を判断できるか確認する。精度。 |
| 公式文書・該当箇所・対象版 | Sprint 4改訂3：REF-S4-T077-PY、REF-S4-T077-NPM、REF-CDX17-LICENSES、REF-SPDX23-PKG。公式資料の本文該当行・コミット・SHA-256は各参照レコードとresults/sprint4/official/trivy-0.77.0/sources.jsonに記録。対象版はTrivy 0.77.0、CDX 1.7、SPDX 2.3。旧版の参照記述は改訂2アーカイブへ保持。 |
| 期待値の根拠 | 所有者の本依頼によるSprint 4新期待値採用・必須10／探索4実行の明示承認。採用前の改訂2と限定合格は履歴保持。事前確認全件成功は所有者報告。改訂3の実機結果は未登録。 |
| 前提条件・入力 | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d（保存済み版情報。今回CLI起動なし）、CycloneDX 1.7、SPDX 2.3、Draft-07、Python 3.12.3・jsonschema 4.10.3とSprint 2の既存専用Schema環境を計画対象とする。Schemaはsamples/sprint2/schemasの固定閉包を再利用し、版変更・取得・導入を行わない。 固定入力・ケース別独立正解はsamples/sprint4/、freeze SHA-256=85a15e012c1d0957d89c3f8fdb8142824c9a619868b830a20bb32aef40593da0。公式証跡はresults/sprint4/official/trivy-0.77.0/sources.json、SHA-256=94446044cf5dad8e0f39339b653b9f004b6b7d6b5dd57702cc696a1173a097d8。所有者が事前確認全件成功を報告。追加導入・DB取得は不要。 |
| 実行手順 | 研究オーナーとChatGPTが実施する承認済み手順（Codexは今回未実行）：必須5ケース：部品・依存辺・版・purlの完全性：実行前にsamples/sprint4/verify.pyとfreeze SHA-256を確認し、input/だけをscan rootとする。出力先・キャッシュは新規専用領域を用い、原本を上書きしない。 必須5ケースを両形式で生成し、全libraryのname/version/purlとlibrary間の辺を各expected_detectionへ照合。予期しない部品・重複・未解決参照も残す。 domain_oracleとの差分を別集計し、requirementsの入力不足・グラフ非対応を検出漏れや網羅性達成と混同しない。root・file・CONTAINS・DESCRIBESの根拠を別記する。 必須5ケース：licenseの複合OR式・欠落・公式非対応の区別：domain_oracleのlicenseとexpected_detection.licensesのavailabilityを別軸で照合し、抽出元・生値・正規化値・警告を保存。 CDXのlicense.id/expression、SPDXのlicenseDeclared/licenseConcludedを別々に保存し、Dの選択式の意味が両形式に保持されるか確認。 Eの元情報欠落、Poetryのlicense公式非対応、requirements-directの一致METADATAなしを別々に記録。隔離METADATAを子プロセスのVIRTUAL_ENVにだけ指定し、外部環境混入を禁止。 探索：循環依存の停止・部品重複・辺保持：D→A追加でA→C→D→Aとなるlockを両形式で観察し、停止・エラー・重複・生の関係を記録。 正式Schema・参照整合と5部品5辺を比較し、未生成時も終了コード・stderrと未生成理由を保存。 探索：条件付き依存と対象環境別の意味：同一lockを両形式で観察し、raw lockの5部品4辺と条件式保持を記録。 sys_platform=linuxで4部品3辺、win32で5部品4辺という独立した意味上の正解へ別々に照合。Trivyが対象環境を評価するか・条件を表現するかは未検証として結果を保存。 各実行の終了コード・日時・argv・生JSON・比較結果・SHA-256を新規証跡へ記録し、失敗・再試行を上書きしない。 |
| 期待結果 | Sprint 4改訂3。必須5ケース×CDX/SPDXの10実行を必須合否とし、探索2ケース×2形式の4実行は別評価。 必須5ケース：部品・依存辺・版・purlの完全性：必須10実行で対象部品・library間の辺の欠落0／余分0、name・版・purl一致。Poetry=5部品4辺、npm-prod=5部品4辺（F除外）、npm-dev=6部品4辺（F追加）、requirements-direct=2部品0辺、requirements-metadata=5部品0辺。 直接依存はPoetry/npmでA・B、npm-devではA・B・F。requirementsの全pinやroot辺から直接／推移を推定しない。 requirements-directのC/D/Eと4辺、全5pinの4辺はモデルに対する説明すべき未取得情報として記録し、input不足・公式非対応と実装欠落を分離する。 必須5ケース：licenseの複合OR式・欠落・公式非対応の区別：取得対象のA=MIT、B=Apache-2.0、C=BSD-3-Clause、D=MIT OR Apache-2.0が独立正解と一致。npm-devのF=MITも一致。 DのORをAND・単独licenseへ変更しない。単純なID配列への分解や空欄はOR保持の成功とせず、意味保持を証明できなければ未達として差異を記録。 Eの欠落はCDXの空状態／SPDXのNOASSERTION等を取得成功に数えない。Poetryの公式非対応・requirementsの入力不足も取得成功に数えず、理由を分離。空欄・NONE・NOASSERTIONの生値は保持。 探索：循環依存の停止・部品重複・辺保持：探索2実行を必須10実行の合否・合格率から分離。期待構造は重複なし5部品5辺。無限展開・タイムアウト・未達も探索結果として保存。 Schemaエラー0・参照不整合0を探索の比較基準とし、期待挙動を公式保証・検証済み仕様と記載しない。 探索：条件付き依存と対象環境別の意味：探索2実行を必須10実行の合否から分離し、raw lockと環境別の正解を混同しない。実行ホストを対象環境と自動同一視しない。 条件を落とした無条件グラフを、linux/win32の両方に対する完全性合格とはしない。Schemaエラー0・参照不整合0も探索内で記録する。 |
| 公式仕様との差異 | 保存済み14出力で固定入力・独立正解・版宣言・Schema/参照整合を照合。Poetry licenseの公式非対応、requirementsの入力不足、Eの欠落を分離。条件付き依存はraw lock構造一致だがsys_platform式未保持。OS別意味保持は未確認、内部原因は未調査。 Schemaエラー0は保存検証記録に基づく。実行時validator版・format正負対照・参照閉包/補助コード版の網羅的保存には制約があり、正式適合の全面保証とはしない。期待値・既存判定を変更せず所有者の承認判断へ提示する。 |
| 利用可否・制約 | 条件付き利用可（固定必須5ケース・改訂3）。部品/辺・版/purl・既知license/OR式の確認範囲に限定。条件式が保持されずOS別依存管理には利用未判断。一般的完全性も未確認。 |
| 備考・技術Tips | 改訂1/2の期待値・限定合格・過去履歴を保持。Sprint 4改訂3の必須10回は限定合格、探索4回は別評価。第三者レビュー指摘反映済み・所有者承認済み。[Sprint 4検証報告](../verification/sprint4-report.md)；[承認・期待値改訂の記録](../verification/sprint4-plan-registration.md#expectation-adoption)。 現行の改訂3実機結果は登録済み。[レビュー指摘の反映記録](../verification/sprint4-review-update.md)。 Sprint 4正式Done・ISS-11限定解決・公開は所有者承認済み。限定条件は維持。<br><br>2027/01/02 最新版調査：SPDX 3.0.1専用出力はTrivy 0.77.0で未対応（実機確認）。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-CDX | [公式文書](http://cyclonedx.org/schema/bom-1.7.schema.json) $schema宣言。本文・参照一式・正式検証は未確認；CycloneDX 1.7；確認日 2026-12-26（出力観察のみ）；[保存参照](../verification/sprint1-test-plan.md#reference-sources) |
| 参照 REF-PY | [公式文書](https://trivy.dev/docs/latest/coverage/language/python/) requirements固定版と推移的依存（R9）；当時latest、実機0.77.0；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-T077-PY | [公式文書](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/coverage/language/python.md) Python：入力別の推移的依存・依存グラフ・ライセンス対応とMETADATA条件；Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d；確認日 2026-12-28（公式GitHub版固定本文を確認） |
| 参照 REF-CDX17-FIXED | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/bom-1.7.schema.json) 正式JSON Schema、JSON Schema Draft-07。参照閉包・format検査は別途明示；CycloneDX 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式Schema本文を確認。SBOM検証は未実施） |
| 参照 REF-SPDX23-REL | [公式文書](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/chapters/relationships-between-SPDX-elements.md) SPDX 2.3：関係の型・方向；SPDX v2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7；確認日 2026-12-28（公式版固定本文を確認） |
| 参照 REF-T077-LIC | [公式文書](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/scanner/license.md) 標準のライセンス検出とfull検出の違い。今回はmetadata抽出を対象とする；Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d；確認日 2026-12-28（公式GitHub版固定本文を確認） |
| 参照 REF-SPDX23-PKG | [公式文書](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/chapters/package-information.md) SPDX 2.3：パッケージ識別・purl・宣言ライセンスと結論ライセンス；SPDX v2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7；確認日 2026-12-28（公式版固定本文を確認） |
| 参照 REF-CDX17-LICENSES | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/spdx.schema.json) CycloneDX 1.7の参照Schema：spdx.schema.json；CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式本文・参照閉包を確認） |
| 参照 REF-S4-T077-PY | [公式文書](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/coverage/language/python.md) L7–13：Poetryのlicense非対応、L26–33：pipのグラフ非対応／Poetry対応、L85–89：requirements列挙範囲、L112–121：METADATA/VIRTUAL_ENV、L130–136：Poetry入力・license非対応。 保存本文：results/sprint4/official/trivy-0.77.0/python.md。提供元バイト列を保持し、該当行抜粋・blob照合・出典は保存参照JSONに記録。；Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d；確認日 2026-12-30（提供本文・保存公式treeと照合。今回のネットワーク再取得なし）；[保存参照](../../results/sprint4/official/trivy-0.77.0/sources.json) |
| 参照 REF-S4-T077-NPM | [公式文書](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/coverage/language/nodejs.md) L6–12：npm license対応、L15–21：推移依存・グラフ対応、L38–46：開発依存既定除外／--include-dev-deps、v2以降lockのlicenseと欠落時の補完条件。 保存本文：results/sprint4/official/trivy-0.77.0/nodejs.md。提供元バイト列を保持し、該当行抜粋・blob照合・出典は保存参照JSONに記録。；Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d；確認日 2026-12-30（提供本文・保存公式treeと照合。今回のネットワーク再取得なし）；[保存参照](../../results/sprint4/official/trivy-0.77.0/sources.json) |
| 実施Sprint | Sprint 2、Sprint 4 |
| 候補Sprint | Sprint 2、Sprint 4 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 改訂3・OBS-0049：固定必須5ケースの部品・library間辺の欠落/余分0、版/purl一致。npm-prod=5/4、npm-dev=6/4、Poetry=5/4、requirements-direct=2/0、全5pin＋METADATA=5/0。npmと隔離METADATAではDのMIT OR Apache-2.0を保持し、Eの欠落、Poetry公式非対応、requirementsの入力不足を区別。 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 合格は固定した必須10回の条件に限り、探索の条件式欠落・OS別完全性は合格範囲外。 OBS-0049 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0006 / S1-02-02-002 | 既存SBOMにライセンス情報なし、library間の辺は空。Dのstderrにsite-packages未発見とlicense検出skip。網羅性の比較試験は未実行・終了コードなし。 | 未検証 |  /  /  | [既存SBOM](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[生成警告](../../results/sprint1/20261226T081049.248896Z/generate.stderr.log)。追加候補F-01。 |
| OBS-0043 / 新規実行 | 両形式のI-LOCKは3library・2辺が独立正解と一致、余分なlibrary間依存なし。I-LICENSEは4library、既知3件MIT/Apache-2.0/BSD-3-Clause一致。欠落対照はCDX空欄、SPDX licenseDeclared/Concluded=NOASSERTIONで取得成功に数えていない。 | 合格 | 旧入力には正解グラフとmetadataがなく、網羅性を判定できなかった。 / 承認済みの自作poetry.lock/pyproject.toml、requirementsと隔離METADATAを追加し、子プロセスのVIRTUAL_ENVだけ指定。 / 固定oracleの3部品2辺と、別入力の既知3license・欠落1件を両形式で確認。 | [実行・全工程終了コード](../../results/sprint2/S2-20261228-01/execution.json)；[Schema・対照](../../results/sprint2/S2-20261228-01/schema-validation.json)；[独立正解との差分](../../results/sprint2/S2-20261228-01/comparison.json)；[入力freeze](../../results/sprint2/S2-20261228-01/input-freeze.json) |
| OBS-0049 / 新規実行 | 固定必須5ケースの部品・library間辺の欠落/余分0、版/purl一致。npm-prod=5/4、npm-dev=6/4、Poetry=5/4、requirements-direct=2/0、全5pin＋METADATA=5/0。npmと隔離METADATAではDのMIT OR Apache-2.0を保持し、Eの欠落、Poetry公式非対応、requirementsの入力不足を区別。 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 | 合格 | Sprint 2の限定入力から7ケースへ拡張し必須条件を満たした。条件付き依存では出力にsys_platform式がないことを保存JSONで確認。内部原因・仕様上の理由は追加調査していない。 / 所有者承認済みの固定資材・改訂3に対する保存済み14実行だけを照合し、既存観察へ結果を追記。今回Trivy・Schemaの再実行、環境変更、DB取得はなし。 / 必須10実行の固定部品・辺・版/purl・取得対象licenseのOR式保持・欠落区分とSchema/参照エラー0を確認。探索4件は別枠で完了・制約を記録し、OS別完全性の合格へ流用しない。 | [全14件の独立正解照合・JSONポインター・SHA-256](../../results/sprint4/result-registration-20261230/comparison.json)；[S4-20261230T055013186242Z-poetry 実行記録](../../results/sprint4/S4-20261230T055013186242Z-poetry/execution.json)／[Schema記録](../../results/sprint4/S4-20261230T055013186242Z-poetry/schema-validation.json)；[S4-20261230T060448511987Z-npm-prod 実行記録](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/execution.json)／[Schema記録](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/schema-validation.json)；[S4-20261230T061127637407Z-requirements-direct 実行記録](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/execution.json)／[Schema記録](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/schema-validation.json)；[S4-20261230T061503666766Z-cycle 実行記録](../../results/sprint4/S4-20261230T061503666766Z-cycle/execution.json)／[Schema記録](../../results/sprint4/S4-20261230T061503666766Z-cycle/schema-validation.json) |

## TP-A-02-03-001：正式JSON Schema適合 {#tp-a-02-03-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-02 SBOM管理 / 形式・相互運用 / 正式JSON Schema |
| 計画・分類（ID発行時の分類） | TP-A / 02 SBOM生成・構造 / 03 正式Schema / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 2 |
| 検証目的 | 宣言された形式への適合を独立に検証する。機能性・精度。 |
| 公式文書・該当箇所・対象版 | REF-TRIVY；REF-CLI；REF-CDX；REF-PY；REF-CDX17-FIXED；REF-CDX17-DEFS；REF-CDX17-JSF；REF-CDX17-LICENSES；REF-JSONSCHEMA410（版固定資料・確認日・本文SHA-256は参照データ） |
| 期待値の根拠 | 所有者承認のSprint 2計画。初回実行前に対象3 IDの受入条件を改訂2として固定。 |
| 前提条件・入力 | Trivy 0.77.0、Python 3.12.3。固定自作入力・独立正解・Schema閉包はsamples/sprint2/freeze-v2.json。厳密format補助依存は所有者承認後に専用venvへ指定版で導入済み、pip check成功。 |
| 実行手順 | CycloneDXの正式Schema適合：公式Schemaと参照先の取得元・コミット・SHA-256を照合する。 レビュー済みプロファイルでローカル参照だけを許可し、Schema自体の検査と正負対照を先に実行する。 コピーした保存SBOMと、後続の同版生成SBOMへ適用し、コマンド・終了コード・JSONパス・エラー内容を保存する。 |
| 期待結果 | CycloneDXの正式Schema適合：正常対照が成功し、必須項目欠落・型違反・不正timestamp等の負例が予定どおり失敗する。 CycloneDX 1.7の生成物が版固定Schemaに適合することを独立検証する。失敗時は差異・位置・利用制約を記録して未達とする。 必須formatを実際に検査できることを確認する。未登録format・未解決参照・JSON読取だけでは合格としない。 |
| 公式仕様との差異 | 保存CDX3件の正式1.7 Schemaエラー0。初回の検証器不足は解消。検証器が実装するformat検査範囲に限定。 |
| 利用可否・制約 | 条件付き利用可。固定CycloneDX 1.7 Schema閉包とDraft7Validator/FormatChecker、承認済み専用venvの範囲で正式適合を確認。Schema適合は部品・依存・licenseの一般的な完全性を保証しない。 |
| 備考・技術Tips | [Schema宣言](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[検査範囲](../../results/sprint1/20261226T080728.845966Z/summary.json)。追加候補F-01。 [Sprint 2実機報告](../verification/sprint2-report.md)。<br><br>2027/01/02 最新版調査：CDX 1.7.2・jsonschema 4.26.0を比較。制約解消の根拠なし。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-CDX | [公式文書](http://cyclonedx.org/schema/bom-1.7.schema.json) $schema宣言。本文・参照一式・正式検証は未確認；CycloneDX 1.7；確認日 2026-12-26（出力観察のみ）；[保存参照](../verification/sprint1-test-plan.md#reference-sources) |
| 参照 REF-PY | [公式文書](https://trivy.dev/docs/latest/coverage/language/python/) requirements固定版と推移的依存（R9）；当時latest、実機0.77.0；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CDX17-FIXED | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/bom-1.7.schema.json) 正式JSON Schema、JSON Schema Draft-07。参照閉包・format検査は別途明示；CycloneDX 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式Schema本文を確認。SBOM検証は未実施） |
| 参照 REF-CDX17-DEFS | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/cryptography-defs.schema.json) CycloneDX 1.7の参照Schema：cryptography-defs.schema.json；CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式本文・参照閉包を確認） |
| 参照 REF-CDX17-JSF | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/jsf-0.82.schema.json) CycloneDX 1.7の参照Schema：jsf-0.82.schema.json；CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式本文・参照閉包を確認） |
| 参照 REF-CDX17-LICENSES | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/spdx.schema.json) CycloneDX 1.7の参照Schema：spdx.schema.json；CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式本文・参照閉包を確認） |
| 参照 REF-JSONSCHEMA410 | [公式文書](https://python-jsonschema.readthedocs.io/en/v4.10.3/validate/) Draft7Validator、RefResolver、FormatChecker。未登録formatは厳密検査の成功根拠にしない；jsonschema 4.10.3（現在の導入版）；確認日 2026-12-28（版固定公式文書を確認） |
| 実施Sprint | Sprint 2 |
| 候補Sprint | Sprint 2 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 改訂2・OBS-0045：専用venvの承認済み固定6依存とpip check成功。5種類のformat登録、正常1・異常5のSchema対照、各formatの正常／異常対照が全成功。保存CDX3件・SPDX2件の正式Schemaエラー0。初回と同一freeze・期待値改訂2、Trivy生成の再実行なし。 OBS-0045 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0007 / S1-02-03-001 | JSON読取・独自の基本検査のみ実施。正式Schema検証のログ・終了コードはない。 | 未検証 |  /  /  | [Schema宣言](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[検査範囲](../../results/sprint1/20261226T080728.845966Z/summary.json)。追加候補F-01。 |
| OBS-0042 / 新規実行 | 固定Schema閉包の構造検査では保存SBOMと新規4生成物にエラー0。ただしdate-time・uri・iri-referenceが未登録で、不正timestamp/IRI対照を拒否できず、厳密profile_ready=false。正式Schemaの受入条件は未達。 | 不合格 | 既存jsonschema環境の追加format補助依存不足。Trivy出力のSchema違反が確認されたわけではない。 / 追加6依存の固定版・導入理由を提示済み。事前承認がないため未導入。 / 厳密format不足の解消・正負対照成功・全対象Schema検証エラー0 | [実行・全工程終了コード](../../results/sprint2/S2-20261228-01/execution.json)；[Schema・対照](../../results/sprint2/S2-20261228-01/schema-validation.json)；[独立正解との差分](../../results/sprint2/S2-20261228-01/comparison.json)；[入力freeze](../../results/sprint2/S2-20261228-01/input-freeze.json) |
| OBS-0045 / 新規実行 | 専用venvの承認済み固定6依存とpip check成功。5種類のformat登録、正常1・異常5のSchema対照、各formatの正常／異常対照が全成功。保存CDX3件・SPDX2件の正式Schemaエラー0。初回と同一freeze・期待値改訂2、Trivy生成の再実行なし。 | 合格 | 初回は日時・URI/IRIの検証器依存が不足。 / 所有者の明示承認後、固定6依存を専用venvだけへ導入し同じ入力と期待値で再検証。 / pip check終了0、format未登録0、全正負対照成功、保存出力の正式Schemaエラー0。 | [再検証](../../results/sprint2/S2-20261228-02-schema/schema-validation.json)；[コマンド・版](../../results/sprint2/S2-20261228-02-schema/execution.json)；[pip check](../../results/sprint2/S2-20261228-02-schema/pip-check.stdout.log)；[異常formatのエラー内容](../../results/sprint2/S2-20261228-02-schema/format-error-details.json) |

## TP-A-03-01-001：SBOMからの脆弱性検出 {#tp-a-03-01-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 脆弱性照合 / 保存DBによる検出 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 01 検出機能 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 構成情報とDBを照合できるか確認する。機能性・セキュリティ。 |
| 公式文書・該当箇所・対象版 | T-SBOM・T-PY（当時のlatest参照、2026-12-26）；実機Trivy 0.77.0／CycloneDX 1.7；T-CLI |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | BのSBOMと取得済みSchema2 DB。`--scanners vuln --exit-code 0`。secret・misconfigは対象外。 |
| 実行手順 | 当時のBのscanコマンドでSBOMを入力し、`Results[].Vulnerabilities[]`を集計した。 |
| 期待結果 | scan CLIが成功し、入力名・版に対応する検出が1件以上ある。23件は当時の観測値であり将来の固定期待値としない。 |
| 公式仕様との差異 | 保存CLIヘルプとの相違を示す記録なし。ただし版固定Web本文は未確認のため、公式仕様への完全適合は未判定。 |
| 利用可否・制約 | 当時の入力・DBに対する静的照合は利用可。検出精度・到達可能性・安全性の認定には使わない。 |
| 備考・技術Tips | [scan](../../results/sprint1/20261226T080728.845966Z/scan.json)；[集計](../../results/sprint1/20261226T080728.845966Z/summary.json)；[commands](../../results/sprint1/20261226T080728.845966Z/commands.json)。`--exit-code 0`と検出なしは同義ではない。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0008 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0008 / S1-03-01-001 | scan CLIは0。23レコード・一意ID23、HIGH8・MEDIUM15、Jinja2 5・requests5・urllib3 13。 | 合格 |  /  /  | [scan](../../results/sprint1/20261226T080728.845966Z/scan.json)；[集計](../../results/sprint1/20261226T080728.845966Z/summary.json)；[commands](../../results/sprint1/20261226T080728.845966Z/commands.json)。`--exit-code 0`と検出なしは同義ではない。 |

## TP-A-03-01-002：SBOM内の脆弱性項目と別スキャンの区別 {#tp-a-03-01-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 脆弱性照合 / SBOM生成と照合の分離 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 01 検出機能 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 空の脆弱性配列を安全性へ読み替えない。機能性・セキュリティ。 |
| 公式文書・該当箇所・対象版 | T-SBOM・T-PY（当時のlatest参照、2026-12-26）；実機Trivy 0.77.0／CycloneDX 1.7 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 脆弱性スキャン無効で生成したBのSBOMと、同じSBOMのscan JSON。 |
| 実行手順 | 当時の生成→scanの2段階に対応し、SBOMの`vulnerabilities`とscanの検出を区別する。 |
| 期待結果 | 構成台帳の脆弱性項目が空でも、別DB照合の結果を別に評価する。 |
| 公式仕様との差異 | 当時のWeb資料の概要に反する事象は記録されていない。0.77.0の版固定仕様・CycloneDX 1.7正式Schemaへの適合は未判定。 |
| 利用可否・制約 | 台帳と評価結果を分けて保存する方式は条件付き利用可。SBOM形式自体が脆弱性を格納できないという意味ではない。 |
| 備考・技術Tips | [SBOM](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[scan](../../results/sprint1/20261226T080728.845966Z/scan.json)；[生成ログ](../../results/sprint1/20261226T080728.845966Z/generate.stderr.log)。安全性の独立評価ではない。<br><br>2027/01/02 最新版調査：SPDX 3.0.1専用出力はTrivy 0.77.0で未対応（実機確認）。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0009 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0009 / S1-03-01-002 | SBOMのvulnerabilitiesは空配列、別scanは23件。generate・scan CLIとも0。 | 合格 |  /  /  | [SBOM](../../results/sprint1/20261226T080728.845966Z/sbom.cdx.json)；[scan](../../results/sprint1/20261226T080728.845966Z/scan.json)；[生成ログ](../../results/sprint1/20261226T080728.845966Z/generate.stderr.log)。安全性の独立評価ではない。 |

## TP-A-03-02-001：採点元・CVSS版・修正版情報の記録 {#tp-a-03-02-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 精度・対応判断 / 採点元・CVSS・修正版情報 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 02 精度・影響判断 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 優先度判断の材料の出所を追跡する。セキュリティ・運用性。 |
| 公式文書・該当箇所・対象版 | T-SBOM；R5（CVSS v4.0、当時確認2026-12-26）；実機Trivy 0.77.0のDB照合 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | Bのscan JSON。個別アドバイザリーの独立再評価はしていない。 |
| 実行手順 | 当時のscanからSeveritySource、DataSource、CVSS、FixedVersionを読み取る。 |
| 期待結果 | 採点元とCVSS版を区別して保持し、修正版情報を当該IDに限定して読める。 |
| 公式仕様との差異 | CVSS採点計算自体は検証していない。採点元の異なる値を仕様違反とは判定しない。対象版仕様への適合は未判定。 |
| 利用可否・制約 | 出所の追跡に利用可。単一CVSS値や修正版1件から全体の対応優先度・推奨版を確定しない。 |
| 備考・技術Tips | [CVSS・FixedVersion](../../results/sprint1/20261226T080728.845966Z/scan.json)の`CVSS.ghsa.V3Score`・`CVSS.ghsa.V40Score`・`CVSS.redhat.V3Score`；[当時の考察](../verification/sprint1-trivy.md#脆弱性検出)。追加の個別影響調査はF-05。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-CVSS | [公式文書](https://www.first.org/cvss/v4.0/specification-document) 指標・スコアの意味（R5）。採点再計算なし；CVSS v4.0；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0010 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0010 / S1-03-02-001 | 23件のSeveritySourceはghsa。CVE-2020-28493にGHSA v3.1=5.3・v4.0=6.9、Red Hat v3.1=7.5が併存。CVE-2018-18074のFixedVersionは2.20.0。scan CLIは0、観察専用コマンドの終了コードは記録なし。 | 合格 |  /  /  | [CVSS・FixedVersion](../../results/sprint1/20261226T080728.845966Z/scan.json)の`CVSS.ghsa.V3Score`・`CVSS.ghsa.V40Score`・`CVSS.redhat.V3Score`；[当時の考察](../verification/sprint1-trivy.md#脆弱性検出)。追加の個別影響調査はF-05。 |

## TP-A-03-02-002：検出精度（偽陽性・偽陰性） {#tp-a-03-02-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 精度・対応判断 / 偽陽性・偽陰性 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 02 精度・影響判断 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 2 |
| 検証目的 | 検出件数から精度を推定しない。精度。 |
| 公式文書・該当箇所・対象版 | REF-S5-PLAN、REF-S5-U3-45803、REF-S5-GHSA-45803、REF-S5-U3-37891、REF-S5-GHSA-37891、REF-TRIVY、REF-CLI。対象Trivy 0.77.0／urllib3 1.26.17・1.26.18・1.26.19／指定2 CVE。公式告知は2026-12-31の提供確認記録。Codex未アクセス、全文未保存。 |
| 期待値の根拠 | 所有者・ChatGPT合意の2026-12-31仕様と今回の計画反映指示による実行前改訂2。公式資料の確認日は提供記録を転記、Codexの追加調査なし。元ページ全文は未保存で版固定本文の仕様適合は未判定。改訂1はexpectation_revisionsへ保持。 |
| 前提条件・入力 | Trivy 0.77.0・Python標準ライブラリのみ。仕様提供値であり版・フラグ・実DBの今回の実機確認はしていない。DB B保存元：.cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/download-cache/db/；trivy.db SHA-256=36ea95714a583027decfa3a83e43a4e93aee17b8940f11acd0973f6490466431；metadata.json SHA-256=54d709b1773c002d5ad803dbf38e3cf04e04c5f88a4fd76056ec474cc56a0f0d。保存元を変更せず専用キャッシュへコピーし、新規取得・自動更新・物理遮断試験を行わない。 3入力は1版1 requirements.txt。固定正解は出力から作らない。実ライブラリのインストール・実行、追加依存、DB取得/更新、正式Schema再試験、物理遮断試験、公開は禁止。1.26.19は安全な最新版・本番推奨版を意味しない。非検出は他CVE解消・互換性・総合安全性・任意入力の検出精度を保証しない。 |
| 実行手順 | 【未実行】所有者がUbuntuで python3 -B sprint5_runner.py --check を実行し、版・利用フラグ・保存元DB/metadataのSHA-256を確認。結果をChatGPTへ共有し、期待値との不一致は実行前に報告して所有者承認を待つ。Codexは--checkも実行しない。<br>【未実行・別途明示後】所有者が --run を明示する。3入力・独立正解6判定・CVE/GHSA対応・比較規則を実行前固定し、専用キャッシュ .cache/sprint5-execution/<新規実行ID>/ のDBコピーを使用する。<br>生成3回＋照合3回を分離し、生成CDXの宣言とurllib3のPyPI purl/版、照合結果のパッケージ一覧の同一対象、後段照合に使用したSBOMの同一SHA-256を確認する。<br>全検出の生JSONを保存し、6判定に含める対象は指定2 CVEと確認済みGHSA別名のみ。空結果・対象パッケージ未確認・コマンド失敗・DB不一致は評価不能としTNへ算入しない。差異を実測のまま保存し、正解・入力・DBを事後変更しない。<br>results/sprint5/<新規実行ID>/ に入力・独立正解（URL/確認日）・freeze・実行スクリプト・argv/時刻/終了コード/stdout/stderr・CDX/照合生JSON・比較・生値・checksumsを追記保存する。失敗も上書きしない。原本/正本SHA-256の不変を確認し、レビューtar.gzは証跡だけ（DB本体なし）。 |
| 期待結果 | Trivy 0.77.0・保存DB B・urllib3 1.26.17/1.26.18/1.26.19の3入力で生成3回＋照合3回が全て終了0。生成物と照合結果に対象PyPIパッケージ/版が正しく存在し、同一SBOMの後段照合を証跡化する。公式開発元告知を独立正解とする固定2 CVE×3版の6判定に対してTP=3/TN=3/FP=0/FN=0。指定CVEと確認済みGHSA別名だけを正規化し、他検出を母集団に加えない。空結果・パッケージ未確認・コマンド失敗・DB不一致は評価不能でTNではない。差異は実測のまま保存する。この限定精度の適用範囲・情報源重複可能性を明示し、正式判定は所有者レビュー後。 |
| 公式仕様との差異 | 公式仕様との精度差は未判定。件数一致は精度保証ではない。 |
| 利用可否・制約 | 限定条件付き利用可。固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| 備考・技術Tips | [comparison.json](../../results/sprint5/S5-20261231T004022077265Z/comparison.json)；[execution.json](../../results/sprint5/S5-20261231T004022077265Z/execution.json)。2026-12-31 所有者が実機・追加互換性試験の結果レビューと限定合格・ISS-05限定解決・正式Doneを承認。公開は別途確認。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-S5-PLAN | 公式URL未選定／自作資料 所有者・ChatGPT合意のSprint 5検証仕様。今回の計画登録指示。Codexによる実機実行・追加調査・導入・DB更新・公開を許可しない。；2026-12-31／Trivy 0.77.0／urllib3 1.26.17・1.26.18・1.26.19；確認日 2026-12-31（提供仕様の読取り）；[保存参照](../../AEGIS_SPRINT5_PLAN.md) |
| 参照 REF-S5-U3-45803 | [公式文書](https://github.com/urllib3/urllib3/security/advisories/GHSA-g4mx-q9vg-27p4) CVE-2023-45803／GHSA-g4mx-q9vg-27p4。1.26.17は該当、1.26.18/19は非該当。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。；urllib3 1.26系・修正境界1.26.18；確認日 2026-12-31（所有者・ChatGPT提供記録。Codex未確認） |
| 参照 REF-S5-GHSA-45803 | [公式文書](https://github.com/advisories/GHSA-g4mx-q9vg-27p4) 上記GHSAの集約ページ。開発元告知と別の独立正解として重複計上しない。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。；urllib3 1.26系・修正境界1.26.18；確認日 2026-12-31（所有者・ChatGPT提供記録。Codex未確認） |
| 参照 REF-S5-U3-37891 | [公式文書](https://github.com/urllib3/urllib3/security/advisories/GHSA-34jh-p97f-mpxf) CVE-2024-37891／GHSA-34jh-p97f-mpxf。1.26.17/18は該当、1.26.19は非該当。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。；urllib3 1.26系・修正境界1.26.19；確認日 2026-12-31（所有者・ChatGPT提供記録。Codex未確認） |
| 参照 REF-S5-GHSA-37891 | [公式文書](https://github.com/advisories/GHSA-34jh-p97f-mpxf) 上記GHSAの集約ページ。開発元告知と別の独立正解として重複計上しない。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。；urllib3 1.26系・修正境界1.26.19；確認日 2026-12-31（所有者・ChatGPT提供記録。Codex未確認） |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | Sprint 5 |
| 候補Sprint | Sprint 5 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 OBS-0051 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0011 / S1-03-02-002 | 23件検出と保存のみ。再現一致はあるが、精度評価の実行ID・終了コード・正解表はない。 | 未検証 |  /  /  | [観測した検出](../../results/sprint1/20261226T080728.845966Z/scan.json)。正解データ・指標の設計が先行条件。F-05。 |
| OBS-0051 / 新規実行 | 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 | 合格 | 事前固定正解との比較 / 保存証跡の登録のみ / 固定3版・2 CVEの6判定一致。TP=3/TN=3/FP=0/FN=0。生成3回・照合3回成功。 | [comparison.json](../../results/sprint5/S5-20261231T004022077265Z/comparison.json)；[execution.json](../../results/sprint5/S5-20261231T004022077265Z/execution.json) |

## TP-A-03-02-003：対応優先度と修正版の解消・互換性 {#tp-a-03-02-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 精度・対応判断 / 対応優先度・修正版の解消と互換性 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 02 精度・影響判断 / 003 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 2 |
| 検証目的 | 検出結果を対処方針へ結び付ける。セキュリティ・運用性。 |
| 公式文書・該当箇所・対象版 | REF-S5-PLAN、REF-S5-U3-45803、REF-S5-GHSA-45803、REF-S5-U3-37891、REF-S5-GHSA-37891、REF-TRIVY、REF-CLI。対象Trivy 0.77.0／urllib3 1.26.17・1.26.18・1.26.19／指定2 CVE。公式告知は2026-12-31の提供確認記録。Codex未アクセス、全文未保存。 |
| 期待値の根拠 | 所有者・ChatGPT合意の2026-12-31仕様と今回の計画反映指示による実行前改訂2。公式資料の確認日は提供記録を転記、Codexの追加調査なし。元ページ全文は未保存で版固定本文の仕様適合は未判定。改訂1はexpectation_revisionsへ保持。 |
| 前提条件・入力 | Trivy 0.77.0・Python標準ライブラリのみ。仕様提供値であり版・フラグ・実DBの今回の実機確認はしていない。DB B保存元：.cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/download-cache/db/；trivy.db SHA-256=36ea95714a583027decfa3a83e43a4e93aee17b8940f11acd0973f6490466431；metadata.json SHA-256=54d709b1773c002d5ad803dbf38e3cf04e04c5f88a4fd76056ec474cc56a0f0d。保存元を変更せず専用キャッシュへコピーし、新規取得・自動更新・物理遮断試験を行わない。 3入力は1版1 requirements.txt。固定正解は出力から作らない。実ライブラリのインストール・実行、追加依存、DB取得/更新、正式Schema再試験、物理遮断試験、公開は禁止。1.26.19は安全な最新版・本番推奨版を意味しない。非検出は他CVE解消・互換性・総合安全性・任意入力の検出精度を保証しない。 |
| 実行手順 | 【未実行】所有者がUbuntuで python3 -B sprint5_runner.py --check を実行し、版・利用フラグ・保存元DB/metadataのSHA-256を確認。結果をChatGPTへ共有し、期待値との不一致は実行前に報告して所有者承認を待つ。Codexは--checkも実行しない。<br>【未実行・別途明示後】所有者が --run を明示する。3入力・独立正解6判定・CVE/GHSA対応・比較規則を実行前固定し、専用キャッシュ .cache/sprint5-execution/<新規実行ID>/ のDBコピーを使用する。<br>生成3回＋照合3回を分離し、生成CDXの宣言とurllib3のPyPI purl/版、照合結果のパッケージ一覧の同一対象、後段照合に使用したSBOMの同一SHA-256を確認する。<br>全検出の生JSONを保存し、6判定に含める対象は指定2 CVEと確認済みGHSA別名のみ。空結果・対象パッケージ未確認・コマンド失敗・DB不一致は評価不能としTNへ算入しない。差異を実測のまま保存し、正解・入力・DBを事後変更しない。<br>results/sprint5/<新規実行ID>/ に入力・独立正解（URL/確認日）・freeze・実行スクリプト・argv/時刻/終了コード/stdout/stderr・CDX/照合生JSON・比較・生値・checksumsを追記保存する。失敗も上書きしない。原本/正本SHA-256の不変を確認し、レビューtar.gzは証跡だけ（DB本体なし）。 修正版・採点元の生値と説明用優先度3条件を比較。互換性は別承認後の別手順。 |
| 期待結果 | 対象2 CVEのInstalledVersion、FixedVersion、Severity、SeveritySource、DataSource、CVSS、VendorSeverityを生値（欠落は欠落）で保存する。1.26.17→1.26.18→1.26.19での対象CVEの消失と同一1.26系列の公式修正境界1.26.18/1.26.19を比較し、表記差・別系列・欠落を残す。優先度はCVSSだけで決めず、該当かつ利用影響あり＝優先調査、該当だが利用状況不明＝判断保留・影響調査、非該当＝当該CVEの対処不要の説明用3条件を比較し、採点元・版・実際の利用影響を分ける。本番リスク判定/自動修正実装ではない。互換性は未確認で、安全な隔離環境・対象アプリ/依存・基本動作試験を後続レビューで具体化し別途承認後に実施する。互換性等が未確認のまま無条件合格にせず、正式判定・Sprint Goal達成・ISS-05解決は所有者レビュー後。 |
| 公式仕様との差異 | DBのFixedVersionは観測値。安全な推奨版や環境別の修正保証との差異は未判定。 |
| 利用可否・制約 | 限定条件付き利用可。固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 |
| 備考・技術Tips | [comparison.json](../../results/sprint5/S5-20261231T004022077265Z/comparison.json)；[execution.json](../../results/sprint5/S5-20261231T004022077265Z/execution.json)；[summary.json](../../results/sprint5-compat/S5-COMPAT-20261231T010216053285Z/summary.json)。2026-12-31 所有者が実機・追加互換性試験の結果レビューと限定合格・ISS-05限定解決・正式Doneを承認。公開は別途確認。<br><br>2027/01/02 最新版調査：CVSS 4.0の仕様を調査。現行制約を維持。 |
| 参照 REF-S5-PLAN | 公式URL未選定／自作資料 所有者・ChatGPT合意のSprint 5検証仕様。今回の計画登録指示。Codexによる実機実行・追加調査・導入・DB更新・公開を許可しない。；2026-12-31／Trivy 0.77.0／urllib3 1.26.17・1.26.18・1.26.19；確認日 2026-12-31（提供仕様の読取り）；[保存参照](../../AEGIS_SPRINT5_PLAN.md) |
| 参照 REF-S5-U3-45803 | [公式文書](https://github.com/urllib3/urllib3/security/advisories/GHSA-g4mx-q9vg-27p4) CVE-2023-45803／GHSA-g4mx-q9vg-27p4。1.26.17は該当、1.26.18/19は非該当。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。；urllib3 1.26系・修正境界1.26.18；確認日 2026-12-31（所有者・ChatGPT提供記録。Codex未確認） |
| 参照 REF-S5-GHSA-45803 | [公式文書](https://github.com/advisories/GHSA-g4mx-q9vg-27p4) 上記GHSAの集約ページ。開発元告知と別の独立正解として重複計上しない。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。；urllib3 1.26系・修正境界1.26.18；確認日 2026-12-31（所有者・ChatGPT提供記録。Codex未確認） |
| 参照 REF-S5-U3-37891 | [公式文書](https://github.com/urllib3/urllib3/security/advisories/GHSA-34jh-p97f-mpxf) CVE-2024-37891／GHSA-34jh-p97f-mpxf。1.26.17/18は該当、1.26.19は非該当。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。；urllib3 1.26系・修正境界1.26.19；確認日 2026-12-31（所有者・ChatGPT提供記録。Codex未確認） |
| 参照 REF-S5-GHSA-37891 | [公式文書](https://github.com/advisories/GHSA-34jh-p97f-mpxf) 上記GHSAの集約ページ。開発元告知と別の独立正解として重複計上しない。 所有者・ChatGPT提供仕様の記録を転記。Codexによる追加アクセスなし、元ページ全文未保存。Trivy DBと情報源が重複する可能性がある。；urllib3 1.26系・修正境界1.26.19；確認日 2026-12-31（所有者・ChatGPT提供記録。Codex未確認） |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | Sprint 5 |
| 候補Sprint | Sprint 5 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 固定入力・保存DB B・Trivy 0.77.0・指定2 CVEに限定。公式告知全文未保存、DBと正解の情報源重複可能性あり。任意入力、本番安全性、業務互換性、HTTPS/TLS、物理遮断は未検証。 OBS-0052 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0012 / S1-03-02-003 | HIGH/MEDIUMの整理まで。環境別優先順位・修正版導入・解消・互換性の試験記録なし。 | 未検証 |  /  /  | [修正版情報](../../results/sprint1/20261226T080728.845966Z/scan.json)；[残課題](../verification/sprint1-report.md#_7-問題点・制約事項・残課題)。F-05。 |
| OBS-0052 / 新規実行 | 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 | 合格 | 事前固定正解との比較 / 保存証跡の登録のみ / 対象2 CVEの修正境界1.26.18/1.26.19一致。全検出9→8→7。優先度3条件は机上評価。基本HTTP互換性18/18合格。 | [comparison.json](../../results/sprint5/S5-20261231T004022077265Z/comparison.json)；[execution.json](../../results/sprint5/S5-20261231T004022077265Z/execution.json)；[summary.json](../../results/sprint5-compat/S5-COMPAT-20261231T010216053285Z/summary.json) |

## TP-A-04-01-001：初回DB取得・版情報の記録（失敗と再試行） {#tp-a-04-01-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-04 脆弱性DB管理 / DB取得 / 初回取得・版記録 |
| 計画・分類（ID発行時の分類） | TP-A / 04 DB・閉域網 / 01 DB取得 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 初回DB取得の可否と、取得したDBの版・更新時刻・ハッシュを確認する。失敗・改善・再試行を同じ目的として追跡する。 |
| 公式文書・該当箇所・対象版 | T-CLI（Trivy 0.77.0、2026-12-26の保存済みヘルプ）；T-AIR（当時latest、2026-12-26） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | A: DB未取得、DNSソケット制限下。B: 外部通信を許可した専用キャッシュ環境。Trivy 0.77.0。生成時license指定の省略も変更点として保存。 |
| 実行手順 | 当時のAでDB取得が失敗した後、許可されたBで同じDB取得コマンドを再実行し、DB情報を記録してscanへ進んだ。今回は再実行しない。 |
| 期待結果 | 同一のDB取得目的について、CLI終了コード0とDBスキーマ・更新日時・ハッシュを記録し後続scanへ進める。事後整理した基準。 |
| 公式仕様との差異 | 環境制約による正常系未達。Trivyの仕様違反や、計画済み通信遮断試験の成功とは扱わない。 |
| 利用可否・制約 | 通信許可・専用キャッシュというBの条件では取得可能。AのDNS制限下では取得不可。閉域搬入・復元・異世代更新・真正性は別項目で未検証。 |
| 備考・技術Tips | [A commands](../../results/sprint1/20261226T080703.289610Z/commands.json)；[失敗stderr](../../results/sprint1/20261226T080703.289610Z/download-db.stderr.log)。上位スクリプト自身の終了コードはcommands.jsonには格納されていない。失敗の観察と自動エラー処理の網羅試験は別。；再試行のDB情報・ログは対応履歴一覧と旧ID対応表を参照。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-AIR | [公式文書](https://trivy.dev/docs/latest/advanced/air-gap/) DB・資材と通信要件（R10）；当時latest、DB Schema2；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 初回は環境起因で失敗。許可後のB実行で同じDB取得目的を達成。旧2項目は履歴として保持し最終評価は1件。 OBS-0014 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0013 / S1-04-01-001 | version・generate CLIは0、download-db CLIは1。stderrにDNSソケットのoperation not permitted。summary・scan・最終チェックサムなし。 | 不合格 | DNSソケット制限でDB取得失敗 /  /  | [A commands](../../results/sprint1/20261226T080703.289610Z/commands.json)；[失敗stderr](../../results/sprint1/20261226T080703.289610Z/download-db.stderr.log)。上位スクリプト自身の終了コードはcommands.jsonには格納されていない。失敗の観察と自動エラー処理の網羅試験は別。 |
| OBS-0014 / S1-04-01-002 | 取得CLI0。配布ログはmirror.gcr.io/aquasec/trivy-db:2、Schema2。UpdatedAt=2026-12-26T01:21:17.553551056Z、DownloadedAt=2026-12-26T08:08:10.091715294Z。 | 合格 |  / 通信許可。生成時のlicense指定も省略。DB取得の目的・期待値は維持。 / 許可された通信と専用キャッシュ、同じCLI版・取得コマンド | [取得stderr](../../results/sprint1/20261226T080728.845966Z/download-db.stderr.log)；[metadata](../../results/sprint1/20261226T080728.845966Z/db-metadata.json)；[DB SHA-256](../../results/sprint1/20261226T080728.845966Z/summary.json)。DB本体はGit管理・公開対象外。 |

## TP-A-04-02-001：同一DB・入力での更新抑止再実行 {#tp-a-04-02-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-04 脆弱性DB管理 / 再現性 / 同一DB・入力による再評価 |
| 計画・分類（ID発行時の分類） | TP-A / 04 DB・閉域網 / 02 更新抑止再現 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 限定した比較条件での再現性を確認する。再現性・閉域網適合性。 |
| 公式文書・該当箇所・対象版 | T-CLI（Trivy 0.77.0、2026-12-26の保存済みヘルプ）；T-AIR；L-CODE |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | Bの取得済みDB、同じ入力、Cのoffline指定。物理的な通信遮断はしていない。 |
| 実行手順 | 当時のCで生成・scan。B/Cの5フィールドをソートして比較し、DBのSHA-256も比較した。 |
| 期待結果 | DBハッシュとPkgName・InstalledVersion・VulnerabilityID・Severity・FixedVersionの組が一致する。 |
| 公式仕様との差異 | 保存CLIヘルプとの相違を示す記録なし。ただし版固定Web本文は未確認のため、公式仕様への完全適合は未判定。 |
| 利用可否・制約 | 既存DBでの限定再現は条件付き利用可。全JSONのバイト一致、CVSS全項目一致、通信ゼロは未確認。 |
| 備考・技術Tips | [C commands](../../results/sprint1/20261226T080916.554433Z/commands.json)；[C summary](../../results/sprint1/20261226T080916.554433Z/summary.json)；[B scan](../../results/sprint1/20261226T080728.845966Z/scan.json)；[C scan](../../results/sprint1/20261226T080916.554433Z/scan.json)；[比較](../../results/replay-comparison.json)。UUID・生成日時を比較から除いた事後基準である。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-AIR | [公式文書](https://trivy.dev/docs/latest/advanced/air-gap/) DB・資材と通信要件（R10）；当時latest、DB Schema2；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0015 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0015 / S1-04-02-001 | Cの全CLIは0。比較JSONにfindings_equal=true、database_sha256_equal=true、finding_count=23。DB SHA-256は`2adb2692003b57aeda2d13f2363a0380090a05c6edb3c3ed06826a01c9e033a5`。比較コマンド自体の詳細ログはない。 | 合格 |  /  /  | [C commands](../../results/sprint1/20261226T080916.554433Z/commands.json)；[C summary](../../results/sprint1/20261226T080916.554433Z/summary.json)；[B scan](../../results/sprint1/20261226T080728.845966Z/scan.json)；[C scan](../../results/sprint1/20261226T080916.554433Z/scan.json)；[比較](../../results/replay-comparison.json)。UUID・生成日時を比較から除いた事後基準である。 |

## TP-A-04-03-001：別環境へのDB搬入・復元 {#tp-a-04-03-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-04 脆弱性DB管理 / DB運用 / 搬入・照合 |
| 計画・分類（ID発行時の分類） | TP-A / 04 DB・閉域網 / 03 搬入・更新・復帰 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 搬入資材だけで同一照合が可能か確認する。閉域網適合性・再現性。 |
| 公式文書・該当箇所・対象版 | 実機Trivy 0.77.0／DB Schema 2。 REF-CLI の保存CLIヘルプ、 REF-T077-AIR ・ REF-T077-SBOM の公式参照先。今回の公式本文再確認は行わず、旧 REF-TRIVY ・ REF-AIR の当時latest参照は履歴として区別する。 |
| 期待値の根拠 | 期待値本文・改訂1を維持。Sprint 3の正常系3・異常系5の条件は実行前に確定・freeze済み。今回はその条件と保存証跡の対応を登録した。 |
| 前提条件・入力 | Trivy 0.77.0、固定Sprint 1 SBOM、準備記録と一致するSchema 2のDB A/B。専用キャッシュと正常／異常の独立コピーを使用。 |
| 実行手順 | Sprint 3の事前確定条件に従い実行済み。詳細手順・実引数・期待結果・実測・各拒否層は[Sprint 3検証報告](../verification/sprint3-report.md)と保存証跡を参照。 |
| 期待結果 | 搬入・復元のコマンド、ハッシュ、検出差分、終了コードを記録できる。 |
| 公式仕様との差異 | 今回の固定資材と実行条件で期待結果を確認。既存REF-TRIVY／REF-AIRの版固定本文未確認の範囲について公式仕様への全面適合は未判定。 |
| 利用可否・制約 | 同一WSL2の専用キャッシュ、Trivy 0.77.0、固定SBOMとDB A/Bでの限定合格・条件付き利用可。所有者承認済み（限定達成）。別端末・完全閉域・署名真正性・任意入力への一般化は未検証。 |
| 備考・技術Tips | [搬入手順案](../verification/sprint1-trivy.md#db取得・更新と閉域網)；[当時DB情報](../../results/sprint1/20261226T080728.845966Z/db-metadata.json)。ハッシュだけで真正性は保証しない。F-03。 [Sprint 3の全8ケースと限定条件](../verification/sprint3-report.md)。所有者承認済み（限定達成）。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-AIR | [公式文書](https://trivy.dev/docs/latest/advanced/air-gap/) DB・資材と通信要件（R10）；当時latest、DB Schema2；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-T077-AIR | [公式文書](https://trivy.dev/docs/v0.77/guide/advanced/air-gap/) 閉域向けDB資材・更新抑止の参照先。実測の根拠は保存CLIヘルプとSprint 3証跡。；Trivy v0.77公式参照先／実機0.77.0。本文未再確認。；確認日 2026-12-29（参照先登録のみ。今回の再取得・本文調査なし）；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-T077-SBOM | [公式文書](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/supply-chain/sbom.md) CycloneDX/SPDXの生成形式・CLI指定。文書内の出力例を現版の実機結果と混同しない；Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d；確認日 2026-12-28（公式GitHub版固定本文を確認） |
| 実施Sprint | Sprint 3 |
| 候補Sprint | Sprint 3 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | OBS-0046：正常系A1の搬入ハッシュ一致・照合CLI 0／23件と、専用コピーによる異常系5件を確認。欠落2・不正JSON・Schema不一致はTrivyが各終了1で拒否。DB破損はSHA-256ゲート終了1で拒否しTrivy未起動。 固定条件での限定判定・所有者承認済み（限定達成）。 同一WSL2専用キャッシュでの限定合格。 OBS-0046 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0016 / S1-04-03-001 | 実行ID・復元ログなし。既存DBの同一キャッシュでの再実行は代替しない。 | 未検証 |  /  /  | [搬入手順案](../verification/sprint1-trivy.md#db取得・更新と閉域網)；[当時DB情報](../../results/sprint1/20261226T080728.845966Z/db-metadata.json)。ハッシュだけで真正性は保証しない。F-03。 |
| OBS-0046 / 新規実行 | 正常系A1の搬入ハッシュ一致・照合CLI 0／23件と、専用コピーによる異常系5件を確認。欠落2・不正JSON・Schema不一致はTrivyが各終了1で拒否。DB破損はSHA-256ゲート終了1で拒否しTrivy未起動。 | 合格 | Sprint 1では未実行だったDB搬入・更新・復元と異常系を、事前確定の条件により実行した。 / 原本・基準DBを保全し、正常系の専用作業先と異常系各専用コピーだけを使用。DB自動更新を抑止。追加改善・再試行なし。 / 対応する正常／異常シナリオの全期待条件と保護対象の前後ハッシュ一致を確認。正式完了判定とは分離。 | [正常系実行](../../results/sprint3/S3-20261229-01-normal/execution.json)／[異常系実行](../../results/sprint3/S3-20261229-02-negative/execution.json) |

## TP-A-04-03-002：DB更新による差分管理 {#tp-a-04-03-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-04 脆弱性DB管理 / DB運用 / 更新差分 |
| 計画・分類（ID発行時の分類） | TP-A / 04 DB・閉域網 / 03 搬入・更新・復帰 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 旧DBから新DBへの更新影響を確認する。運用性。 |
| 公式文書・該当箇所・対象版 | 実機Trivy 0.77.0／DB Schema 2。 REF-CLI の保存CLIヘルプ、 REF-T077-AIR ・ REF-T077-SBOM の公式参照先。今回の公式本文再確認は行わず、旧 REF-TRIVY ・ REF-AIR の当時latest参照は履歴として区別する。 |
| 期待値の根拠 | 期待値本文・改訂1を維持。Sprint 3の正常系3・異常系5の条件は実行前に確定・freeze済み。今回はその条件と保存証跡の対応を登録した。 |
| 前提条件・入力 | Trivy 0.77.0、固定Sprint 1 SBOM、準備記録と一致するSchema 2のDB A/B。専用キャッシュと正常／異常の独立コピーを使用。 |
| 実行手順 | Sprint 3の事前確定条件に従い実行済み。詳細手順・実引数・期待結果・実測・各拒否層は[Sprint 3検証報告](../verification/sprint3-report.md)と保存証跡を参照。 |
| 期待結果 | 更新による増減と再評価理由を追跡でき、旧DBの結果を保持する。 |
| 公式仕様との差異 | 今回の固定資材と実行条件で期待結果を確認。既存REF-TRIVY／REF-AIRの版固定本文未確認の範囲について公式仕様への全面適合は未判定。 |
| 利用可否・制約 | 同一WSL2の専用キャッシュ、Trivy 0.77.0、固定SBOMとDB A/Bでの限定合格・条件付き利用可。所有者承認済み（限定達成）。別端末・完全閉域・署名真正性・任意入力への一般化は未検証。 |
| 備考・技術Tips | [同一DB比較](../../results/replay-comparison.json)。F-03。 [Sprint 3の全8ケースと限定条件](../verification/sprint3-report.md)。所有者承認済み（限定達成）。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-AIR | [公式文書](https://trivy.dev/docs/latest/advanced/air-gap/) DB・資材と通信要件（R10）；当時latest、DB Schema2；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-T077-AIR | [公式文書](https://trivy.dev/docs/v0.77/guide/advanced/air-gap/) 閉域向けDB資材・更新抑止の参照先。実測の根拠は保存CLIヘルプとSprint 3証跡。；Trivy v0.77公式参照先／実機0.77.0。本文未再確認。；確認日 2026-12-29（参照先登録のみ。今回の再取得・本文調査なし）；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-T077-SBOM | [公式文書](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/supply-chain/sbom.md) CycloneDX/SPDXの生成形式・CLI指定。文書内の出力例を現版の実機結果と混同しない；Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d；確認日 2026-12-28（公式GitHub版固定本文を確認） |
| 実施Sprint | Sprint 3 |
| 候補Sprint | Sprint 3 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | OBS-0047：A1とBは各CLI 0／23件。異なるDB本体ハッシュ・更新世代で追加0・削除0・属性変更1を保存。CVE-2026-44431／urllib3 1.24.1のVendorSeverity.almaが3→2、総合SeverityはHIGHのまま。 固定条件での限定判定・所有者承認済み（限定達成）。 同一WSL2専用キャッシュでの限定合格。 比較対象属性1件とは別にReferences変更15 CVE、URL延べ追加41・削除20。 OBS-0047 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0017 / S1-04-03-002 | 初回取得と更新抑止再実行のみ。異なるDB世代の更新試験はない。 | 未検証 |  /  /  | [同一DB比較](../../results/replay-comparison.json)。F-03。 |
| OBS-0047 / 新規実行 | A1とBは各CLI 0／23件。異なるDB本体ハッシュ・更新世代で追加0・削除0・属性変更1を保存。CVE-2026-44431／urllib3 1.24.1のVendorSeverity.almaが3→2、総合SeverityはHIGHのまま。 | 合格 | Sprint 1では未実行だったDB搬入・更新・復元と異常系を、事前確定の条件により実行した。 / 原本・基準DBを保全し、正常系の専用作業先と異常系各専用コピーだけを使用。DB自動更新を抑止。追加改善・再試行なし。 / 対応する正常／異常シナリオの全期待条件と保護対象の前後ハッシュ一致を確認。正式完了判定とは分離。 | [正常系実行](../../results/sprint3/S3-20261229-01-normal/execution.json)／[DB更新差分](../../results/sprint3/S3-20261229-01-normal/A1-to-B-diff.json) |

## TP-A-04-03-003：DB旧版へのロールバック {#tp-a-04-03-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-04 脆弱性DB管理 / DB運用 / 旧版復元 |
| 計画・分類（ID発行時の分類） | TP-A / 04 DB・閉域網 / 03 搬入・更新・復帰 / 003 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 更新前の結果を復元できるか確認する。運用性・再現性。 |
| 公式文書・該当箇所・対象版 | 実機Trivy 0.77.0／DB Schema 2。 REF-CLI の保存CLIヘルプ、 REF-T077-AIR ・ REF-T077-SBOM の公式参照先。今回の公式本文再確認は行わず、旧 REF-TRIVY ・ REF-AIR の当時latest参照は履歴として区別する。 |
| 期待値の根拠 | 期待値本文・改訂1を維持。Sprint 3の正常系3・異常系5の条件は実行前に確定・freeze済み。今回はその条件と保存証跡の対応を登録した。 |
| 前提条件・入力 | Trivy 0.77.0、固定Sprint 1 SBOM、準備記録と一致するSchema 2のDB A/B。専用キャッシュと正常／異常の独立コピーを使用。 |
| 実行手順 | Sprint 3の事前確定条件に従い実行済み。詳細手順・実引数・期待結果・実測・各拒否層は[Sprint 3検証報告](../verification/sprint3-report.md)と保存証跡を参照。 |
| 期待結果 | 旧版復帰の成否と、入力・DBハッシュ・検出比較を保存できる。 |
| 公式仕様との差異 | 今回の固定資材と実行条件で期待結果を確認。既存REF-TRIVY／REF-AIRの版固定本文未確認の範囲について公式仕様への全面適合は未判定。 |
| 利用可否・制約 | 同一WSL2の専用キャッシュ、Trivy 0.77.0、固定SBOMとDB A/Bでの限定合格・条件付き利用可。所有者承認済み（限定達成）。別端末・完全閉域・署名真正性・任意入力への一般化は未検証。 |
| 備考・技術Tips | [既存の運用上の課題](../verification/sprint1-trivy.md#db取得・更新と閉域網)。F-03。 [Sprint 3の全8ケースと限定条件](../verification/sprint3-report.md)。所有者承認済み（限定達成）。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-AIR | [公式文書](https://trivy.dev/docs/latest/advanced/air-gap/) DB・資材と通信要件（R10）；当時latest、DB Schema2；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-T077-AIR | [公式文書](https://trivy.dev/docs/v0.77/guide/advanced/air-gap/) 閉域向けDB資材・更新抑止の参照先。実測の根拠は保存CLIヘルプとSprint 3証跡。；Trivy v0.77公式参照先／実機0.77.0。本文未再確認。；確認日 2026-12-29（参照先登録のみ。今回の再取得・本文調査なし）；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-T077-SBOM | [公式文書](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/supply-chain/sbom.md) CycloneDX/SPDXの生成形式・CLI指定。文書内の出力例を現版の実機結果と混同しない；Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d；確認日 2026-12-28（公式GitHub版固定本文を確認） |
| 実施Sprint | Sprint 3 |
| 候補Sprint | Sprint 3 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | OBS-0048：A2の旧DB本体・metadata・SBOMのハッシュと、照合結果の正規化ハッシュがA1と一致。CLI 0／23件。生JSONの実行日時・ReportID差は別記し、未定義の対象外差分0。 固定条件での限定判定・所有者承認済み（限定達成）。 同一WSL2専用キャッシュでの限定合格。 OBS-0048 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0018 / S1-04-03-003 | 切替・復帰のコマンド、実行ID、終了コードなし。 | 未検証 |  /  /  | [既存の運用上の課題](../verification/sprint1-trivy.md#db取得・更新と閉域網)。F-03。 |
| OBS-0048 / 新規実行 | A2の旧DB本体・metadata・SBOMのハッシュと、照合結果の正規化ハッシュがA1と一致。CLI 0／23件。生JSONの実行日時・ReportID差は別記し、未定義の対象外差分0。 | 合格 | Sprint 1では未実行だったDB搬入・更新・復元と異常系を、事前確定の条件により実行した。 / 原本・基準DBを保全し、正常系の専用作業先と異常系各専用コピーだけを使用。DB自動更新を抑止。追加改善・再試行なし。 / 対応する正常／異常シナリオの全期待条件と保護対象の前後ハッシュ一致を確認。正式完了判定とは分離。 | [正常系実行](../../results/sprint3/S3-20261229-01-normal/execution.json) |

## TP-D-04-04-001：物理的な通信遮断での実行 {#tp-d-04-04-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | D-01 閉域網管理 / 物理遮断 / 通信遮断・観測 |
| 計画・分類（ID発行時の分類） | TP-D / 04 DB・閉域網 / 04 物理遮断 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 完全閉域想定を更新抑止オプションと区別する。閉域網適合性。 |
| 公式文書・該当箇所・対象版 | REF-AIR（旧T-AIR：2026-12-26当時latest）・REF-CLI（旧T-CLI：保存済みTrivy 0.77.0ヘルプ）。0.77.0版固定本文・遮断条件は未確定。 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | DB等の事前搬入と、許可された隔離環境・遮断確認手段が必要。既存環境の設定変更を行わない。 |
| 実行手順 | 提案（未実行）: 独立した試験計画で遮断を確認し、準備済み資材で生成・scanを実行、通信観測と終了コードを保存する。 |
| 期待結果 | 遮断条件・観測範囲が明確で、外部通信なしに必要機能が完了する。 |
| 公式仕様との差異 | `--offline-scan`単体やskip系オプションを完全閉域保証と解釈しない。 |
| 利用可否・制約 | 完全閉域環境での利用可否は未判断。 |
| 備考・技術Tips | [更新抑止引数](../../results/sprint1/20261226T080916.554433Z/commands.json)；[既存の制約](../verification/sprint1-trivy.md#db取得・更新と閉域網)。F-04。 |
| 参照 REF-AIR | [公式文書](https://trivy.dev/docs/latest/advanced/air-gap/) DB・資材と通信要件（R10）；当時latest、DB Schema2；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 通信遮断・通信観測の実行証跡がなく未検証を維持。既存runの更新抑止引数や初回DNS失敗を完全遮断の成功証跡としない。 OBS-0019 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0019 / S1-04-04-001 | Cは更新抑止オプションのみ。通信キャプチャ・遮断証跡なし。AのDNS失敗は完全遮断試験ではない。 | 未検証 |  /  /  | [更新抑止引数](../../results/sprint1/20261226T080916.554433Z/commands.json)；[既存の制約](../verification/sprint1-trivy.md#db取得・更新と閉域網)。F-04。 |

## TP-A-05-01-001：generateモードの実機実行 {#tp-a-05-01-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 実行・集計 / 生成モードの実機経路 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 01 実機モード / 001 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | CLI・結合試験 |
| 期待値改訂 | 1 |
| 検証目的 | 生成だけの経路を確認し、0件をスキャン成功と扱わない。機能性。 |
| 公式文書・該当箇所・対象版 | L-CODE；T-CLI（Trivy 0.77.0、2026-12-26の保存済みヘルプ） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | D実行。解析専用入力、`--mode generate`。 |
| 実行手順 | 当時の`python3 scripts/run_sprint1.py --mode generate`はversion・generateのみ実行し、summaryを保存した。 |
| 期待結果 | 生成が成功し、scanコマンドを実行せず生成のみと識別できる。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 生成のみの用途で利用可。scan未実施なので脆弱性なしとは判定しない。 |
| 備考・技術Tips | [D commands](../../results/sprint1/20261226T081049.248896Z/commands.json)；[D summary](../../results/sprint1/20261226T081049.248896Z/summary.json)；[D checksums](../../results/sprint1/20261226T081049.248896Z/sha256sums.txt)。単体のgenerate検査とはS1-05-02-002で区別。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0020 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0020 / S1-05-01-001 | DのCLI2件は0。summary.mode=generate、finding_count=0、database項目なし、scanコマンド・scan.jsonなし。 | 合格 |  /  /  | [D commands](../../results/sprint1/20261226T081049.248896Z/commands.json)；[D summary](../../results/sprint1/20261226T081049.248896Z/summary.json)；[D checksums](../../results/sprint1/20261226T081049.248896Z/sha256sums.txt)。単体のgenerate検査とはS1-05-02-002で区別。 |

## TP-A-05-02-001：レコード件数・一意ID・深刻度の集計 {#tp-a-05-02-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 実行・集計 / 件数・ID・深刻度集計 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 02 正常系単体 / 001 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 自作の判定処理の動作を限定確認する。機能性・再現性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 同一の自作ID TEST-001を2部品に割り当てたscan。 Python 3.12.3、Trivyやネットワーク不要の自作データ。 |
| 実行手順 | 当時の`python3 -m unittest discover -s tests -v`内で`VerificationTests.test_findings_and_severity_are_counted`を実行。今回の再実行はしない。 |
| 期待結果 | レコード2、一意ID1、HIGH2と集計する。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 集計処理に限定して条件付き利用可。すべての深刻度・重複パターンを網羅しない。 |
| 備考・技術Tips | [テスト関数](../../tests/test_sprint1.py)の`test_findings_and_severity_are_counted`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。<br><br>2027/01/02 最新版調査：自作集計処理の検証範囲に関する制約を維持。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0021 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0021 / S1-05-02-001 | 戻り値に対する3assertがok。 保存ログでは7テスト全体が終了コード0。関数単独のプロセス終了コードではない。 | 合格 |  /  /  | [テスト関数](../../tests/test_sprint1.py)の`test_findings_and_severity_are_counted`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |

## TP-A-05-02-002：scan省略時の生成のみ検査 {#tp-a-05-02-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 実行・集計 / 生成専用として照合を省略 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 02 正常系単体 / 002 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 自作の判定処理の動作を限定確認する。機能性・再現性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 自作SBOM、scan引数なし。 Python 3.12.3、Trivyやネットワーク不要の自作データ。 |
| 実行手順 | 当時の`python3 -m unittest discover -s tests -v`内で`VerificationTests.test_generation_alone_is_allowed`を実行。今回の再実行はしない。 |
| 期待結果 | 例外なくfinding_count=0となる。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | scan省略を許容する単体処理に利用可。CLIモード実行とは別。 |
| 備考・技術Tips | [テスト関数](../../tests/test_sprint1.py)の`test_generation_alone_is_allowed`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0022 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0022 / S1-05-02-002 | 戻り値のfinding_countのassertがok。 保存ログでは7テスト全体が終了コード0。関数単独のプロセス終了コードではない。 | 合格 |  /  /  | [テスト関数](../../tests/test_sprint1.py)の`test_generation_alone_is_allowed`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |

## TP-A-05-03-001：空のscanの拒否 {#tp-a-05-03-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 入出力の拒否 / 空の照合結果 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 03 拒否系単体 / 001 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 自作の判定処理の動作を限定確認する。機能性・再現性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 自作SBOM、scan={'Results': []}。 Python 3.12.3、Trivyやネットワーク不要の自作データ。 |
| 実行手順 | 当時の`python3 -m unittest discover -s tests -v`内で`VerificationTests.test_empty_scan_does_not_meet_detection_goal`を実行。今回の再実行はしない。 |
| 期待結果 | ValueErrorとなり検出成功扱いしない。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | この空配列形の拒否は利用可。すべての空・欠損形式を網羅しない。 |
| 備考・技術Tips | [テスト関数](../../tests/test_sprint1.py)の`test_empty_scan_does_not_meet_detection_goal`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0023 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0023 / S1-05-03-001 | assertRaises(ValueError)がok。 保存ログでは7テスト全体が終了コード0。関数単独のプロセス終了コードではない。 | 合格 |  /  /  | [テスト関数](../../tests/test_sprint1.py)の`test_empty_scan_does_not_meet_detection_goal`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |

## TP-A-05-03-002：無関係な版の検出だけのscanを拒否 {#tp-a-05-03-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 入出力の拒否 / 無関係な版だけの検出 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 03 拒否系単体 / 002 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 自作の判定処理の動作を限定確認する。機能性・再現性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 自作scanのInstalledVersionを0.0.0へ変更。 Python 3.12.3、Trivyやネットワーク不要の自作データ。 |
| 実行手順 | 当時の`python3 -m unittest discover -s tests -v`内で`VerificationTests.test_unrelated_findings_do_not_meet_detection_goal`を実行。今回の再実行はしない。 |
| 期待結果 | 入力対象の版に一致する検出がなくValueErrorとなる。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 全件不一致の拒否は利用可。一部一致と無関係なレコードが混在するときの厳密な全件整合性は保証しない。 |
| 備考・技術Tips | [テスト関数](../../tests/test_sprint1.py)の`test_unrelated_findings_do_not_meet_detection_goal`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0024 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0024 / S1-05-03-002 | assertRaises(ValueError)がok。 保存ログでは7テスト全体が終了コード0。関数単独のプロセス終了コードではない。 | 合格 |  /  /  | [テスト関数](../../tests/test_sprint1.py)の`test_unrelated_findings_do_not_meet_detection_goal`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |

## TP-A-05-03-003：入力ライブラリ欠落の拒否 {#tp-a-05-03-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 入出力の拒否 / 入力ライブラリ欠落 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 03 拒否系単体 / 003 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 自作の判定処理の動作を限定確認する。機能性・再現性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 自作SBOMのcomponentsから1件削除。 Python 3.12.3、Trivyやネットワーク不要の自作データ。 |
| 実行手順 | 当時の`python3 -m unittest discover -s tests -v`内で`VerificationTests.test_missing_input_component_is_rejected`を実行。今回の再実行はしない。 |
| 期待結果 | ValueErrorとなる。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | この部品欠落の検出は利用可。全必須フィールドや全欠落パターンを網羅しない。 |
| 備考・技術Tips | [テスト関数](../../tests/test_sprint1.py)の`test_missing_input_component_is_rejected`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0025 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0025 / S1-05-03-003 | assertRaises(ValueError)がok。 保存ログでは7テスト全体が終了コード0。関数単独のプロセス終了コードではない。 | 合格 |  /  /  | [テスト関数](../../tests/test_sprint1.py)の`test_missing_input_component_is_rejected`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |

## TP-A-05-03-004：未定義の依存参照の拒否 {#tp-a-05-03-004}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 入出力の拒否 / 未定義依存参照 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 03 拒否系単体 / 004 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 自作の判定処理の動作を限定確認する。機能性・再現性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 自作SBOMのdependsOnにmissing-componentを指定。 Python 3.12.3、Trivyやネットワーク不要の自作データ。 |
| 実行手順 | 当時の`python3 -m unittest discover -s tests -v`内で`VerificationTests.test_dangling_dependency_is_rejected`を実行。今回の再実行はしない。 |
| 期待結果 | ValueErrorとなる。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | この未定義参照の拒否は利用可。依存グラフ全体の意味的完全性を保証しない。 |
| 備考・技術Tips | [テスト関数](../../tests/test_sprint1.py)の`test_dangling_dependency_is_rejected`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0026 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0026 / S1-05-03-004 | assertRaises(ValueError)がok。 保存ログでは7テスト全体が終了コード0。関数単独のプロセス終了コードではない。 | 合格 |  /  /  | [テスト関数](../../tests/test_sprint1.py)の`test_dangling_dependency_is_rejected`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |

## TP-A-05-03-005：非CycloneDX形式の拒否 {#tp-a-05-03-005}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 入出力の拒否 / 非CycloneDX |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 03 拒否系単体 / 005 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 自作の判定処理の動作を限定確認する。機能性・再現性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 自作SBOMのbomFormatをSPDXへ変更。 Python 3.12.3、Trivyやネットワーク不要の自作データ。 |
| 実行手順 | 当時の`python3 -m unittest discover -s tests -v`内で`VerificationTests.test_wrong_format_is_rejected`を実行。今回の再実行はしない。 |
| 期待結果 | ValueErrorとなる。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 自作inspectの入力制限に利用可。Trivy自体がSPDX非対応という結論にはならない。 |
| 備考・技術Tips | [テスト関数](../../tests/test_sprint1.py)の`test_wrong_format_is_rejected`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 保存証跡に基づく限定判定。公式仕様への全面適合ではない。 OBS-0027 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0027 / S1-05-03-005 | assertRaises(ValueError)がok。 保存ログでは7テスト全体が終了コード0。関数単独のプロセス終了コードではない。 | 合格 |  /  /  | [テスト関数](../../tests/test_sprint1.py)の`test_wrong_format_is_rejected`；[当時のunittestログ](../../results/unit-tests.txt)。自作関数の単体試験でありTrivy CLIへの異常入力試験ではない。 |

## TP-A-05-03-006：重複bom-refの拒否 {#tp-a-05-03-006}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 入出力の拒否 / bom-ref重複 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 03 拒否系単体 / 006 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 実装の存在だけで負の試験済みとしない。機能性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 自作SBOMのlibraryまたはrootのbom-refを重複させる。 |
| 実行手順 | 提案（未実行）: 独立した自作データでinspectを呼び出し、期待例外をassertするテストを追加して実行する。 |
| 期待結果 | ValueErrorとなり重複箇所を識別できる。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 限定合格。具体的な重複参照値・箇所は未識別。 |
| 備考・技術Tips | [実装](../../scripts/run_sprint1.py)；[既存7ケース](../../tests/test_sprint1.py)；[実行ログ](../../results/unit-tests.txt)。F-02。<br>所有者提供のTerminal実行結果：10/10 PASS、0.003秒。observed_atは登録日時。実行ログ未保存・実行ID事後付与。[owner-reported-result.json](../../results/sprint6/S6-UNIT-20261231-01/owner-reported-result.json)；[test_sprint1.py](../../results/sprint6/S6-UNIT-20261231-01/test_sprint1.py)<br>2026-12-31 所有者が合格2件・限定合格4件、ISS-02限定解決、Sprint Goal限定達成、正式Doneを承認。公開は別途確認。<br><br>2027/01/02 最新版調査：jsonschema 4.26.0を比較。制約解消の根拠なし。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 6 |
| 候補Sprint | Sprint 6 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | ValueErrorによるbom-ref重複拒否成功。 限定合格。具体的な重複参照値・箇所は未識別。 OBS-0053 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0028 / S1-05-03-006 | `len(set(refs)) != len(refs)`の分岐はコードにあるが、保存された7テストに対応するケース・実行ログがない。 | 未検証 |  /  /  | [実装](../../scripts/run_sprint1.py)；[既存7ケース](../../tests/test_sprint1.py)；[実行ログ](../../results/unit-tests.txt)。F-02。 |
| OBS-0053 / 新規実行 | ValueErrorによるbom-ref重複拒否成功。 限定合格。具体的な重複参照値・箇所は未識別。 | 合格 | 既存期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / ValueErrorによるbom-ref重複拒否成功。 | 所有者提供のTerminal実行結果：10/10 PASS、0.003秒。observed_atは登録日時。実行ログ未保存・実行ID事後付与。[owner-reported-result.json](../../results/sprint6/S6-UNIT-20261231-01/owner-reported-result.json)；[test_sprint1.py](../../results/sprint6/S6-UNIT-20261231-01/test_sprint1.py) |

## TP-A-05-03-007：purl欠落の拒否 {#tp-a-05-03-007}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 入出力の拒否 / purl欠落 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 03 拒否系単体 / 007 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 実装の存在だけで負の試験済みとしない。機能性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 対象libraryからpurlを削除する。 |
| 実行手順 | 提案（未実行）: 独立した自作データでinspectを呼び出し、期待例外をassertするテストを追加して実行する。 |
| 期待結果 | ValueErrorとなる。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 固定入力で合格。 |
| 備考・技術Tips | [実装](../../scripts/run_sprint1.py)；[既存7ケース](../../tests/test_sprint1.py)；[実行ログ](../../results/unit-tests.txt)。F-02。<br>所有者提供のTerminal実行結果：10/10 PASS、0.003秒。observed_atは登録日時。実行ログ未保存・実行ID事後付与。[owner-reported-result.json](../../results/sprint6/S6-UNIT-20261231-01/owner-reported-result.json)；[test_sprint1.py](../../results/sprint6/S6-UNIT-20261231-01/test_sprint1.py)<br>2026-12-31 所有者が合格2件・限定合格4件、ISS-02限定解決、Sprint Goal限定達成、正式Doneを承認。公開は別途確認。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 6 |
| 候補Sprint | Sprint 6 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | ValueErrorによるpurl欠落拒否成功。 固定入力で合格。 OBS-0054 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0029 / S1-05-03-007 | 対象名の`not c.get("purl")`の分岐はコードにあるが、保存された7テストに対応するケース・実行ログがない。 | 未検証 |  /  /  | [実装](../../scripts/run_sprint1.py)；[既存7ケース](../../tests/test_sprint1.py)；[実行ログ](../../results/unit-tests.txt)。F-02。 |
| OBS-0054 / 新規実行 | ValueErrorによるpurl欠落拒否成功。 固定入力で合格。 | 合格 | 既存期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / ValueErrorによるpurl欠落拒否成功。 | 所有者提供のTerminal実行結果：10/10 PASS、0.003秒。observed_atは登録日時。実行ログ未保存・実行ID事後付与。[owner-reported-result.json](../../results/sprint6/S6-UNIT-20261231-01/owner-reported-result.json)；[test_sprint1.py](../../results/sprint6/S6-UNIT-20261231-01/test_sprint1.py) |

## TP-A-05-03-008：specVersion欠落の拒否 {#tp-a-05-03-008}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / 入出力の拒否 / specVersion欠落 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 03 拒否系単体 / 008 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | 単体テスト |
| 期待値改訂 | 1 |
| 検証目的 | 実装の存在だけで負の試験済みとしない。機能性。 |
| 公式文書・該当箇所・対象版 | L-CODE・L-UNIT（Sprint 1の自作スクリプト・単体テスト、Python 3.12.3） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 自作SBOMのspecVersionを削除または空にする。 |
| 実行手順 | 提案（未実行）: 独立した自作データでinspectを呼び出し、期待例外をassertするテストを追加して実行する。 |
| 期待結果 | ValueErrorとなる。版値の正当性検査とは区別する。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 固定入力で合格。版値の正当性は対象外。 |
| 備考・技術Tips | [実装](../../scripts/run_sprint1.py)；[既存7ケース](../../tests/test_sprint1.py)；[実行ログ](../../results/unit-tests.txt)。F-02。<br>所有者提供のTerminal実行結果：10/10 PASS、0.003秒。observed_atは登録日時。実行ログ未保存・実行ID事後付与。[owner-reported-result.json](../../results/sprint6/S6-UNIT-20261231-01/owner-reported-result.json)；[test_sprint1.py](../../results/sprint6/S6-UNIT-20261231-01/test_sprint1.py)<br>2026-12-31 所有者が合格2件・限定合格4件、ISS-02限定解決、Sprint Goal限定達成、正式Doneを承認。公開は別途確認。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 6 |
| 候補Sprint | Sprint 6 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | ValueErrorによるspecVersion欠落拒否成功。 固定入力で合格。版値の正当性は対象外。 OBS-0055 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0030 / S1-05-03-008 | `not sbom.get("specVersion")`の分岐はコードにあるが、保存された7テストに対応するケース・実行ログがない。 | 未検証 |  /  /  | [実装](../../scripts/run_sprint1.py)；[既存7ケース](../../tests/test_sprint1.py)；[実行ログ](../../results/unit-tests.txt)。F-02。 |
| OBS-0055 / 新規実行 | ValueErrorによるspecVersion欠落拒否成功。 固定入力で合格。版値の正当性は対象外。 | 合格 | 既存期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / ValueErrorによるspecVersion欠落拒否成功。 | 所有者提供のTerminal実行結果：10/10 PASS、0.003秒。observed_atは登録日時。実行ログ未保存・実行ID事後付与。[owner-reported-result.json](../../results/sprint6/S6-UNIT-20261231-01/owner-reported-result.json)；[test_sprint1.py](../../results/sprint6/S6-UNIT-20261231-01/test_sprint1.py) |

## TP-A-05-04-001：DB未配置時のoffline失敗・自動取得抑止 {#tp-a-05-04-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / CLI例外処理 / DB欠落・自動取得抑止 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 04 CLI例外経路 / 001 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | CLI・結合試験 |
| 期待値改訂 | 1 |
| 検証目的 | DBなしでのCLI・スクリプトの挙動を確認する。運用性・閉域網適合性。 |
| 公式文書・該当箇所・対象版 | L-CODE；T-CLI・T-AIR（Trivy 0.77.0、当時参照） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 本番キャッシュを変更しない独立したDB未配置領域と通信観測手段が必要。 |
| 実行手順 | 提案（未実行）: 独立キャッシュでoffline経路を実行し、失敗理由・外部取得有無・ログを記録する。 |
| 期待結果 | DB未配置が明確な失敗となり、自動取得せず、途中の証跡が保存される。 |
| 公式仕様との差異 | コード確認に限る。対象CLI版での実際の失敗挙動・通信との差異は未判定。 |
| 利用可否・制約 | 限定合格。固定環境・観測範囲に限定。物理遮断は未検証。時刻逆転約14.6msあり。 |
| 備考・技術Tips | [実装](../../scripts/run_sprint1.py)；[DBありC](../../results/sprint1/20261226T080916.554433Z/commands.json)。F-02。<br>[test-result.json](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/test-result.json)；[sha256sums.txt](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/sha256sums.txt)；[network-observation.json](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/network-observation.json)；[network.strace](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/network.strace)；[commands.json](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/commands.json)；[generate.stderr.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/generate.stderr.log)；[generate.stdout.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/generate.stdout.log)；[requirements.input.txt](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/requirements.input.txt)；[sbom.cdx.json](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/sbom.cdx.json)；[scan.stderr.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/scan.stderr.log)；[scan.stdout.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/scan.stdout.log)；[version.stderr.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/version.stderr.log)；[version.stdout.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/version.stdout.log)<br>2026-12-31 所有者が合格2件・限定合格4件、ISS-02限定解決、Sprint Goal限定達成、正式Doneを承認。公開は別途確認。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 6 |
| 候補Sprint | Sprint 6 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | SBOM生成0、脆弱性照合1、上位終了1。外部通信試行0、分類不能0、対照通信観測成功。 限定合格。固定環境・観測範囲に限定。物理遮断は未検証。時刻逆転約14.6msあり。 OBS-0056 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0031 / S1-05-04-001 | コードはofflineでdownload-dbを呼ばずskip系を指定。CはDBありなので、DBなしの失敗と通信抑止の実機証跡にはならない。 | 未検証 |  /  /  | [実装](../../scripts/run_sprint1.py)；[DBありC](../../results/sprint1/20261226T080916.554433Z/commands.json)。F-02。 |
| OBS-0056 / 新規実行 | SBOM生成0、脆弱性照合1、上位終了1。外部通信試行0、分類不能0、対照通信観測成功。 限定合格。固定環境・観測範囲に限定。物理遮断は未検証。時刻逆転約14.6msあり。 | 合格 | 既存期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / SBOM生成0、脆弱性照合1、上位終了1。外部通信試行0、分類不能0、対照通信観測成功。 | [test-result.json](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/test-result.json)；[sha256sums.txt](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/sha256sums.txt)；[network-observation.json](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/network-observation.json)；[network.strace](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/network.strace)；[commands.json](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/commands.json)；[generate.stderr.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/generate.stderr.log)；[generate.stdout.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/generate.stdout.log)；[requirements.input.txt](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/requirements.input.txt)；[sbom.cdx.json](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/sbom.cdx.json)；[scan.stderr.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/scan.stderr.log)；[scan.stdout.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/scan.stdout.log)；[version.stderr.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/version.stderr.log)；[version.stdout.log](../../results/sprint6/TP-A-05-04-001-20261231T055514.414329Z-a20ff72af728/workspace/results/sprint1/20261231T055531.236166Z/version.stdout.log) |

## TP-A-05-04-002：CLIタイムアウト時の中断・証跡保存 {#tp-a-05-04-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / CLI例外処理 / タイムアウト・中断・保存 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 04 CLI例外経路 / 002 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | CLI・結合試験 |
| 期待値改訂 | 1 |
| 検証目的 | 失敗時の監査記録の限界を確認する。運用性。 |
| 公式文書・該当箇所・対象版 | L-CODE（Python 3.12.3）；T-CLI（Trivy 0.77.0） |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | スクリプトのsubprocess timeout=360秒、CLI timeout=5m。安全な模擬プロセス・独立作業領域を使う計画が必要。 |
| 実行手順 | 提案（未実行）: 許可された模擬でタイムアウトを発生させ、上位終了・commandsのerror・stdout/stderrの保存有無を確認する。 |
| 期待結果 | 異常中断と残った証跡、記録できない出力・終了コードを明確にする。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 限定合格。模擬CLI・1秒試験。製品設定360秒。部分ログはテスト側のみ保存。 |
| 備考・技術Tips | [run関数](../../scripts/run_sprint1.py)；[既存ケース](../../tests/test_sprint1.py)。今回は実装修正しない。F-02。<br>[test-result.json](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/test-result.json)；[sha256sums.txt](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/sha256sums.txt)；[exception-observed.json](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/exception-observed.json)；[commands.json](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/results/sprint1/20261231T055546.660489Z/commands.json)；[requirements.input.txt](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/results/sprint1/20261231T055546.660489Z/requirements.input.txt)；[version.stderr.log](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/results/sprint1/20261231T055546.660489Z/version.stderr.log)；[version.stdout.log](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/results/sprint1/20261231T055546.660489Z/version.stdout.log)<br>2026-12-31 所有者が合格2件・限定合格4件、ISS-02限定解決、Sprint Goal限定達成、正式Doneを承認。公開は別途確認。<br><br>2027/01/02 最新版調査：模擬検証に関する制約を維持。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 6 |
| 候補Sprint | Sprint 6 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | TimeoutExpired発生、上位終了1、commands.jsonへのerror保存成功。 限定合格。模擬CLI・1秒試験。製品設定360秒。部分ログはテスト側のみ保存。 OBS-0057 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0032 / S1-05-04-002 | 例外処理はコード上にある。実タイムアウトの実行IDなし。コードではTimeoutExpired時にerrorを保存するが、通常時と同じstdout/stderr保存やexit_codeが保証される形ではない。 | 未検証 |  /  /  | [run関数](../../scripts/run_sprint1.py)；[既存ケース](../../tests/test_sprint1.py)。今回は実装修正しない。F-02。 |
| OBS-0057 / 新規実行 | TimeoutExpired発生、上位終了1、commands.jsonへのerror保存成功。 限定合格。模擬CLI・1秒試験。製品設定360秒。部分ログはテスト側のみ保存。 | 合格 | 既存期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / TimeoutExpired発生、上位終了1、commands.jsonへのerror保存成功。 | [test-result.json](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/test-result.json)；[sha256sums.txt](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/sha256sums.txt)；[exception-observed.json](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/exception-observed.json)；[commands.json](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/results/sprint1/20261231T055546.660489Z/commands.json)；[requirements.input.txt](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/results/sprint1/20261231T055546.660489Z/requirements.input.txt)；[version.stderr.log](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/results/sprint1/20261231T055546.660489Z/version.stderr.log)；[version.stdout.log](../../results/sprint6/TP-A-05-04-002-20261231T055541.710323Z-3c96502180f1/workspace/results/sprint1/20261231T055546.660489Z/version.stdout.log) |

## TP-A-05-04-003：壊れたJSONの読み取り失敗 {#tp-a-05-04-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-05 検証ツール管理 / CLI例外処理 / 不正JSONの読取失敗 |
| 計画・分類（ID発行時の分類） | TP-A / 05 自作判定処理 / 04 CLI例外経路 / 003 |
| 評価対象 | 自作ツール |
| 検証方法（計画） | CLI・結合試験 |
| 期待値改訂 | 1 |
| 検証目的 | パーサー失敗を期待どおり扱えるか確認する。機能性・運用性。 |
| 公式文書・該当箇所・対象版 | L-CODE（Python 3.12.3）；CycloneDX 1.7は正常出力の観測版 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 安全な自作の構文不正JSONと独立した作業領域。 |
| 実行手順 | 提案（未実行）: read_json／呼出経路に構文不正データを与え、例外・上位終了・途中ログを確認する。 |
| 期待結果 | 構文不正を成功扱いせず、エラーと証跡の不足が明示される。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 限定合格。解析例外はcommands.jsonに保存されず、上位stderrとsidecarで確認。 |
| 備考・技術Tips | [read_json・main](../../scripts/run_sprint1.py)；[辞書ベースの単体試験](../../tests/test_sprint1.py)。F-02。<br>[test-result.json](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/test-result.json)；[sha256sums.txt](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/sha256sums.txt)；[exception-observed.json](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/exception-observed.json)；[commands.json](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/commands.json)；[generate.stderr.log](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/generate.stderr.log)；[generate.stdout.log](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/generate.stdout.log)；[requirements.input.txt](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/requirements.input.txt)；[sbom.cdx.json](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/sbom.cdx.json)；[version.stderr.log](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/version.stderr.log)；[version.stdout.log](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/version.stdout.log)<br>2026-12-31 所有者が合格2件・限定合格4件、ISS-02限定解決、Sprint Goal限定達成、正式Doneを承認。公開は別途確認。<br><br>2027/01/02 最新版調査：自作処理の証跡保存に関する制約を維持。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 実施Sprint | Sprint 6 |
| 候補Sprint | Sprint 6 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | JSONDecodeError発生、上位終了1、途中のCLI実行履歴保存成功。 限定合格。解析例外はcommands.jsonに保存されず、上位stderrとsidecarで確認。 OBS-0058 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0033 / S1-05-04-003 | 保存SBOMは正常JSONであり、7単体テストも辞書入力のみ。壊れたJSON読取の実行記録なし。 | 未検証 |  /  /  | [read_json・main](../../scripts/run_sprint1.py)；[辞書ベースの単体試験](../../tests/test_sprint1.py)。F-02。 |
| OBS-0058 / 新規実行 | JSONDecodeError発生、上位終了1、途中のCLI実行履歴保存成功。 限定合格。解析例外はcommands.jsonに保存されず、上位stderrとsidecarで確認。 | 合格 | 既存期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / JSONDecodeError発生、上位終了1、途中のCLI実行履歴保存成功。 | [test-result.json](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/test-result.json)；[sha256sums.txt](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/sha256sums.txt)；[exception-observed.json](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/exception-observed.json)；[commands.json](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/commands.json)；[generate.stderr.log](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/generate.stderr.log)；[generate.stdout.log](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/generate.stdout.log)；[requirements.input.txt](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/requirements.input.txt)；[sbom.cdx.json](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/sbom.cdx.json)；[version.stderr.log](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/version.stderr.log)；[version.stdout.log](../../results/sprint6/TP-A-05-04-003-20261231T055557.430941Z-0ec694c63595/workspace/results/sprint1/20261231T055602.385025Z/version.stdout.log) |

## TP-A-06-01-001：成功runの証跡・チェックサム {#tp-a-06-01-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-06 非機能・運用品質 / 証跡 / 成功時証跡・チェックサム |
| 計画・分類（ID発行時の分類） | TP-A / 06 証跡・非機能・連携 / 01 証跡 / 001 |
| 評価対象 | 検証基盤 |
| 検証方法（計画） | 保存証跡照合 |
| 期待値改訂 | 1 |
| 検証目的 | 入力から結果・コマンドへ追跡できることを確認する。再現性・運用性。 |
| 公式文書・該当箇所・対象版 | REF-LOCAL（旧L-CODE：自作run_sprint1.pyの成功runチェックサム保存処理）・REF-QUALITY（旧E-QUALITY：2026-12-26の保存品質記録）。Trivy公式仕様の適合項目ではない。 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 成功B/C/Dの保存ファイルとsha256sums。DB本体はGit管理外。 |
| 実行手順 | 当時のスクリプトが各runの最終チェックサムを保存。品質確認でSHA-256とJSON・リンク等を検査した。 |
| 期待結果 | 成功runの入力・コマンド・結果・ログのハッシュと関連が保存される。失敗runの未生成物も明記する。 |
| 公式仕様との差異 | 公式仕様への適合は対象外（自作の判定仕様）。実装と実行済みテストの範囲だけを評価する。 |
| 利用可否・制約 | 保存対象37ファイルの完全性の確認に利用可。DB本体の配布・真正性や失敗Aの完全な証跡を保証しない。 |
| 備考・技術Tips | [当時品質記録](../../results/quality-checks.txt)；[B sums](../../results/sprint1/20261226T080728.845966Z/sha256sums.txt)；[C sums](../../results/sprint1/20261226T080916.554433Z/sha256sums.txt)；[D sums](../../results/sprint1/20261226T081049.248896Z/sha256sums.txt)。今回の読取・保全確認は別の文書検査として報告する。 [失敗Aの未生成物を記した旧結果報告](../verification/sprint1-test-report.md#証跡から読み取れる事実と制約)。2026-12-28のレビュー対応は参照・判定理由の明確化であり、過去の実行履歴を追記・変更するものではない。 |
| 参照 REF-LOCAL | 公式URL未選定／自作資料 自作PoCの実行・inspect・成功runのチェックサム保存処理。7単体テストとの対応。公式仕様ではない；既存研究原本。実行時ソースハッシュ未確保；確認日 2026-12-27（文書整理）；[保存参照](../../scripts/run_sprint1.py) |
| 参照 REF-QUALITY | 公式URL未選定／自作資料 旧E-QUALITY：2026-12-26の品質確認記録。37ファイルのSHA-256等。個別確認コマンド・各工程の終了コードは不足；2026-12-26保存原本。実行時検査コード版は未確保；確認日 2026-12-28（既存記録の読取り照合。新規PoCではない）；[保存参照](../../results/quality-checks.txt) |
| 実施Sprint | Sprint 1 |
| 候補Sprint | 未割当 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | OBS-0034の成功B/C/Dの保存37ファイル（15/13/9）と当時品質記録による限定合格。失敗Aのsummary・scan・最終チェックサム未生成は旧結果報告に明記。品質確認の個別コマンド・終了コード、実行時コード版、真正性や失敗時の完全保存は保証範囲外。 OBS-0034 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0034 / S1-06-01-001 | 品質記録は37artifacts OK（B15、C13、D9）。JSON17、当時のローカルリンク31もOKと記載。品質検査の詳細な実行スクリプト・各工程の終了コードは残っていない。 | 合格 |  /  /  | [当時品質記録](../../results/quality-checks.txt)；[B sums](../../results/sprint1/20261226T080728.845966Z/sha256sums.txt)；[C sums](../../results/sprint1/20261226T080916.554433Z/sha256sums.txt)；[D sums](../../results/sprint1/20261226T081049.248896Z/sha256sums.txt)。今回の読取・保全確認は別の文書検査として報告する。 |

## TP-A-06-02-001：処理時間・スループット {#tp-a-06-02-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-06 非機能・運用品質 / 性能・資源 / 処理時間・スループット |
| 計画・分類（ID発行時の分類） | TP-A / 06 証跡・非機能・連携 / 02 性能・資源 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 測定条件を定めて性能を評価する。性能。 |
| 公式文書・該当箇所・対象版 | L-CODE；実機Trivy 0.77.0、性能要求値・反復条件未定 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 入力規模・DB・キャッシュ状態、開始終了点、反復回数と許容値の定義が必要。 |
| 実行手順 | 提案（未実行）: 準備済み資材で処理時間・スループットを反復測定し、DB取得時間を分けて報告する。 |
| 期待結果 | 比較条件・分母・ばらつきと測定値が記録される。 |
| 公式仕様との差異 | 性能に関する版固定仕様や受入閾値との比較は未判定。 |
| 利用可否・制約 | 限定合格。固定小規模入力・保存DB・WSL2環境。スループットはSBOM出力部品数基準の参考値。性能閾値・大規模入力・DB取得更新性能は未評価。 |
| 備考・技術Tips | [時刻記録](../../results/sprint1/20261226T080728.845966Z/commands.json)；[完了時刻](../../results/sprint1/20261226T080728.845966Z/summary.json)。時刻差を正式なベンチマーク値へ読み替えない。F-06。；[20261231T071023.176390Z/summary.json](../../results/sprint7/20261231T071023.176390Z/summary.json)；[20261231T071023.176390Z/conditions.json](../../results/sprint7/20261231T071023.176390Z/conditions.json)；[20261231T071023.176390Z/environment.json](../../results/sprint7/20261231T071023.176390Z/environment.json)；[20261231T071023.176390Z/commands.json](../../results/sprint7/20261231T071023.176390Z/commands.json)；[20261231T071023.176390Z/measurements.csv](../../results/sprint7/20261231T071023.176390Z/measurements.csv)；[20261231T071023.176390Z/sha256sums.txt](../../results/sprint7/20261231T071023.176390Z/sha256sums.txt)；[20261231T071023.176390Z/run_sprint7.py](../../results/sprint7/20261231T071023.176390Z/run_sprint7.py)；[20261231T070644.560708Z/commands.json](../../results/sprint7/20261231T070644.560708Z/commands.json)；[20261231T070644.560708Z/summary.json](../../results/sprint7/20261231T070644.560708Z/summary.json)；[run-00/scan.stderr.log](../../results/sprint7/20261231T070644.560708Z/run-00/scan.stderr.log)；[20261231T070644.560708Z/sha256sums.txt](../../results/sprint7/20261231T070644.560708Z/sha256sums.txt)；2026-12-31 所有者が2件の限定合格、ISS-06限定解決、Sprint Goal限定達成、正式Done、追加測定なしを承認。公開は別途確認。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | Sprint 7 |
| 候補Sprint | Sprint 7 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 正式測定各5回、SBOM部品数4。平均時間は生成195.84ms、照合182.36ms。標準偏差は44.96ms、59.85ms。平均スループットは21.20、23.73部品/秒。 限定合格。固定小規模入力・保存DB・WSL2環境。スループットはSBOM出力部品数基準の参考値。性能閾値・大規模入力・DB取得更新性能は未評価。 OBS-0059 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0035 / S1-06-02-001 | commandsにstarted_at、summaryにcompleted_atはあるが、段階別の終了日時・反復負荷・スループット測定はない。 | 未検証 |  /  /  | [時刻記録](../../results/sprint1/20261226T080728.845966Z/commands.json)；[完了時刻](../../results/sprint1/20261226T080728.845966Z/summary.json)。時刻差を正式なベンチマーク値へ読み替えない。F-06。 |
| OBS-0059 / 新規実行 | 正式測定各5回、SBOM部品数4。平均時間は生成195.84ms、照合182.36ms。標準偏差は44.96ms、59.85ms。平均スループットは21.20、23.73部品/秒。 限定合格。固定小規模入力・保存DB・WSL2環境。スループットはSBOM出力部品数基準の参考値。性能閾値・大規模入力・DB取得更新性能は未評価。 | 合格 | 既存期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / 正式測定各5回、SBOM部品数4。平均時間は生成195.84ms、照合182.36ms。標準偏差は44.96ms、59.85ms。平均スループットは21.20、23.73部品/秒。 | [20261231T071023.176390Z/summary.json](../../results/sprint7/20261231T071023.176390Z/summary.json)；[20261231T071023.176390Z/conditions.json](../../results/sprint7/20261231T071023.176390Z/conditions.json)；[20261231T071023.176390Z/environment.json](../../results/sprint7/20261231T071023.176390Z/environment.json)；[20261231T071023.176390Z/commands.json](../../results/sprint7/20261231T071023.176390Z/commands.json)；[20261231T071023.176390Z/measurements.csv](../../results/sprint7/20261231T071023.176390Z/measurements.csv)；[20261231T071023.176390Z/sha256sums.txt](../../results/sprint7/20261231T071023.176390Z/sha256sums.txt)；[20261231T071023.176390Z/run_sprint7.py](../../results/sprint7/20261231T071023.176390Z/run_sprint7.py)；[20261231T070644.560708Z/commands.json](../../results/sprint7/20261231T070644.560708Z/commands.json)；[20261231T070644.560708Z/summary.json](../../results/sprint7/20261231T070644.560708Z/summary.json)；[run-00/scan.stderr.log](../../results/sprint7/20261231T070644.560708Z/run-00/scan.stderr.log)；[20261231T070644.560708Z/sha256sums.txt](../../results/sprint7/20261231T070644.560708Z/sha256sums.txt) |

## TP-A-06-02-002：CPU・メモリ使用量 {#tp-a-06-02-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-06 非機能・運用品質 / 性能・資源 / CPU・メモリ |
| 計画・分類（ID発行時の分類） | TP-A / 06 証跡・非機能・連携 / 02 性能・資源 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 実行時の資源負荷を確認する。リソース。 |
| 公式文書・該当箇所・対象版 | E-ENV；Trivy 0.77.0／Python 3.12.3、資源計測手段・閾値未定 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | 入力・DB・並列度と資源計測方法の定義が必要。GPUは今回の対象外。 |
| 実行手順 | 提案（未実行）: 対象プロセスのCPU・ピークメモリ等を同一条件で測定し、背景負荷を区別する。 |
| 期待結果 | 実行処理に対応した資源測定値と再現条件を記録できる。 |
| 公式仕様との差異 | 版固定仕様・受入閾値との比較は未判定。 |
| 利用可否・制約 | 限定合格。生成並列度1、照合は既定動作。プロセスツリー全体の同時ピークメモリ、背景負荷の影響分析、資源上限への適合は未評価。 |
| 備考・技術Tips | [当時環境](../../results/environment.json)。メモリ搭載量を処理の使用量と扱わない。F-06。；[20261231T071023.176390Z/summary.json](../../results/sprint7/20261231T071023.176390Z/summary.json)；[20261231T071023.176390Z/conditions.json](../../results/sprint7/20261231T071023.176390Z/conditions.json)；[20261231T071023.176390Z/environment.json](../../results/sprint7/20261231T071023.176390Z/environment.json)；[20261231T071023.176390Z/commands.json](../../results/sprint7/20261231T071023.176390Z/commands.json)；[20261231T071023.176390Z/measurements.csv](../../results/sprint7/20261231T071023.176390Z/measurements.csv)；[20261231T071023.176390Z/sha256sums.txt](../../results/sprint7/20261231T071023.176390Z/sha256sums.txt)；[20261231T071023.176390Z/run_sprint7.py](../../results/sprint7/20261231T071023.176390Z/run_sprint7.py)；[20261231T070644.560708Z/commands.json](../../results/sprint7/20261231T070644.560708Z/commands.json)；[20261231T070644.560708Z/summary.json](../../results/sprint7/20261231T070644.560708Z/summary.json)；[run-00/scan.stderr.log](../../results/sprint7/20261231T070644.560708Z/run-00/scan.stderr.log)；[20261231T070644.560708Z/sha256sums.txt](../../results/sprint7/20261231T070644.560708Z/sha256sums.txt)；2026-12-31 所有者が2件の限定合格、ISS-06限定解決、Sprint Goal限定達成、正式Done、追加測定なしを承認。公開は別途確認。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-TRIVY | [公式文書](https://trivy.dev/docs/latest/supply-chain/sbom/) 生成・SBOMスキャン（既存調査R3）；当時latest。実機0.77.0の固定本文未確認；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 実施Sprint | Sprint 7 |
| 候補Sprint | Sprint 7 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 平均CPU使用率は生成130.6%、照合129.0%。最大RSS平均は106.1MiB、110.4MiB。最大RSS最大値は107.6MiB、111.3MiB。CPU時間・背景負荷記録・再現条件を保存。 限定合格。生成並列度1、照合は既定動作。プロセスツリー全体の同時ピークメモリ、背景負荷の影響分析、資源上限への適合は未評価。 OBS-0060 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0036 / S1-06-02-002 | 環境記録のfree -hは環境全体のスナップショット。Trivy/PythonのCPU・ピークメモリ測定はない。 | 未検証 |  /  /  | [当時環境](../../results/environment.json)。メモリ搭載量を処理の使用量と扱わない。F-06。 |
| OBS-0060 / 新規実行 | 平均CPU使用率は生成130.6%、照合129.0%。最大RSS平均は106.1MiB、110.4MiB。最大RSS最大値は107.6MiB、111.3MiB。CPU時間・背景負荷記録・再現条件を保存。 限定合格。生成並列度1、照合は既定動作。プロセスツリー全体の同時ピークメモリ、背景負荷の影響分析、資源上限への適合は未評価。 | 合格 | 既存期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / 平均CPU使用率は生成130.6%、照合129.0%。最大RSS平均は106.1MiB、110.4MiB。最大RSS最大値は107.6MiB、111.3MiB。CPU時間・背景負荷記録・再現条件を保存。 | [20261231T071023.176390Z/summary.json](../../results/sprint7/20261231T071023.176390Z/summary.json)；[20261231T071023.176390Z/conditions.json](../../results/sprint7/20261231T071023.176390Z/conditions.json)；[20261231T071023.176390Z/environment.json](../../results/sprint7/20261231T071023.176390Z/environment.json)；[20261231T071023.176390Z/commands.json](../../results/sprint7/20261231T071023.176390Z/commands.json)；[20261231T071023.176390Z/measurements.csv](../../results/sprint7/20261231T071023.176390Z/measurements.csv)；[20261231T071023.176390Z/sha256sums.txt](../../results/sprint7/20261231T071023.176390Z/sha256sums.txt)；[20261231T071023.176390Z/run_sprint7.py](../../results/sprint7/20261231T071023.176390Z/run_sprint7.py)；[20261231T070644.560708Z/commands.json](../../results/sprint7/20261231T070644.560708Z/commands.json)；[20261231T070644.560708Z/summary.json](../../results/sprint7/20261231T070644.560708Z/summary.json)；[run-00/scan.stderr.log](../../results/sprint7/20261231T070644.560708Z/run-00/scan.stderr.log)；[20261231T070644.560708Z/sha256sums.txt](../../results/sprint7/20261231T070644.560708Z/sha256sums.txt) |

## TP-A-06-03-001：SPDX比較 {#tp-a-06-03-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-02 SBOM管理 / 形式・相互運用 / SPDX形式比較 |
| 計画・分類（ID発行時の分類） | TP-A / 06 証跡・非機能・連携 / 03 将来の評価領域 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 3 |
| 検証目的 | 形式間比較の境界を明示する。拡張性・機能性。 |
| 公式文書・該当箇所・対象版 | Sprint 4改訂3：REF-T077-SBOM、REF-CDX17-FIXED、REF-CDX17-DEFS、REF-CDX17-JSF、REF-CDX17-LICENSES、REF-SPDX23-FIXED、REF-JSONSCHEMA410。公式資料の本文該当行・コミット・SHA-256は各参照レコードとresults/sprint4/official/trivy-0.77.0/sources.jsonに記録。対象版はTrivy 0.77.0、CDX 1.7、SPDX 2.3。旧版の参照記述は改訂2アーカイブへ保持。 |
| 期待値の根拠 | 所有者の本依頼によるSprint 4新期待値採用・必須10／探索4実行の明示承認。採用前の改訂2と限定合格は履歴保持。事前確認全件成功は所有者報告。改訂3の実機結果は未登録。 |
| 前提条件・入力 | Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d（保存済み版情報。今回CLI起動なし）、CycloneDX 1.7、SPDX 2.3、Draft-07、Python 3.12.3・jsonschema 4.10.3とSprint 2の既存専用Schema環境を計画対象とする。Schemaはsamples/sprint2/schemasの固定閉包を再利用し、版変更・取得・導入を行わない。 固定入力・ケース別独立正解はsamples/sprint4/、freeze SHA-256=85a15e012c1d0957d89c3f8fdb8142824c9a619868b830a20bb32aef40593da0。公式証跡はresults/sprint4/official/trivy-0.77.0/sources.json、SHA-256=94446044cf5dad8e0f39339b653b9f004b6b7d6b5dd57702cc696a1173a097d8。所有者が事前確認全件成功を報告。追加導入・DB取得は不要。 |
| 実行手順 | 研究オーナーとChatGPTが実施する承認済み手順（Codexは今回未実行）：必須5＋探索2ケース：正式Schema・参照整合・CDX/SPDXの独立比較：既存環境の版・閉包ハッシュ・date-time/uri/iri-reference/date/idn-emailの必須format登録と正常／異常対照を開始条件として確認。不足時は停止し、未検証とする。 全14生成物へ各形式の版・SPDX dataLicense=CC0-1.0、正式SchemaとID参照整合を適用。必須10／探索4を分けて記録。 必須10生成物は各々expected.jsonへ照合し、両形式間で識別・辺・licenseの保持／欠落を比較。CLI終了コードと期待達成、Schemaと網羅性は別判定。 各実行の終了コード・日時・argv・生JSON・比較結果・SHA-256を新規証跡へ記録し、失敗・再試行を上書きしない。 |
| 期待結果 | Sprint 4改訂3。必須5ケース×CDX/SPDXの10実行を必須合否とし、探索2ケース×2形式の4実行は別評価。 必須5＋探索2ケース：正式Schema・参照整合・CDX/SPDXの独立比較：必須10生成物で正式Schemaエラー0、未解決参照・重複ID等の参照不整合0。CDX=1.7／SPDX=SPDX-2.3、SPDX dataLicense=CC0-1.0。必要なformatとローカル参照を実際に検査し、JSON解析だけを適合としない。 必須部品・辺の欠落／余分0、版・purl一致、取得対象licenseのOR意味保持を、各形式から独立正解へ照合。両出力同士の一致だけを合格根拠にしない。 探索4生成物にも同じSchema・参照整合基準（エラー0）を観測するが、探索での未達・失敗は必須合否へ加算せず別記する。 |
| 公式仕様との差異 | 保存済み14出力で固定入力・独立正解・版宣言・Schema/参照整合を照合。Poetry licenseの公式非対応、requirementsの入力不足、Eの欠落を分離。条件付き依存はraw lock構造一致だがsys_platform式未保持。OS別意味保持は未確認、内部原因は未調査。 Schemaエラー0は保存検証記録に基づく。実行時validator版・format正負対照・参照閉包/補助コード版の網羅的保存には制約があり、正式適合の全面保証とはしない。期待値・既存判定を変更せず所有者の承認判断へ提示する。 |
| 利用可否・制約 | 条件付き利用可（固定必須5ケース・改訂3）。部品/辺・版/purl・既知license/OR式の確認範囲に限定。条件式が保持されずOS別依存管理には利用未判断。一般的完全性も未確認。 |
| 備考・技術Tips | 改訂1/2の期待値・限定合格・過去履歴を保持。Sprint 4改訂3の必須10回は限定合格、探索4回は別評価。第三者レビュー指摘反映済み・所有者承認済み。[Sprint 4検証報告](../verification/sprint4-report.md)；[承認・期待値改訂の記録](../verification/sprint4-plan-registration.md#expectation-adoption)。 現行の改訂3実機結果は登録済み。[レビュー指摘の反映記録](../verification/sprint4-review-update.md)。 Sprint 4正式Done・ISS-11限定解決・公開は所有者承認済み。限定条件は維持。<br><br>2027/01/02 最新版調査：SPDX 3.0.1専用出力はTrivy 0.77.0で未対応（実機確認）。 |
| 参照 REF-SPDX | [公式文書](https://spdx.dev/use/specifications/) 仕様一覧（R2）。実機版未選定；出力対象版未選定；確認日 2026-12-26；[保存参照](../research/01-sbom-basics.md#公式資料) |
| 参照 REF-T077-SBOM | [公式文書](https://raw.githubusercontent.com/aquasecurity/trivy/4443afacf0ed5869ea54462418ba06d9aaecdc0d/docs/guide/supply-chain/sbom.md) CycloneDX/SPDXの生成形式・CLI指定。文書内の出力例を現版の実機結果と混同しない；Trivy 0.77.0 / commit 4443afacf0ed5869ea54462418ba06d9aaecdc0d；確認日 2026-12-28（公式GitHub版固定本文を確認） |
| 参照 REF-SPDX23-FIXED | [公式文書](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/schemas/spdx-schema.json) SPDX 2.3の正式JSON Schema。Schema適合と意味上の完全性を区別；SPDX 2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7；確認日 2026-12-28（公式Schema本文を確認。SBOM検証は未実施） |
| 参照 REF-CLI | 公式URL未選定／自作資料 fs/sbomの保存CLIヘルプ；Trivy 0.77.0；確認日 2026-12-26；[保存参照](../../results/trivy-sbom-help.txt) |
| 参照 REF-CDX17-FIXED | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/bom-1.7.schema.json) 正式JSON Schema、JSON Schema Draft-07。参照閉包・format検査は別途明示；CycloneDX 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式Schema本文を確認。SBOM検証は未実施） |
| 参照 REF-SPDX23-REL | [公式文書](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/chapters/relationships-between-SPDX-elements.md) SPDX 2.3：関係の型・方向；SPDX v2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7；確認日 2026-12-28（公式版固定本文を確認） |
| 参照 REF-SPDX23-PKG | [公式文書](https://raw.githubusercontent.com/spdx/spdx-spec/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7/chapters/package-information.md) SPDX 2.3：パッケージ識別・purl・宣言ライセンスと結論ライセンス；SPDX v2.3 / commit aadf3b0b8dbbabdb4d880b0fc714255fea436ff7；確認日 2026-12-28（公式版固定本文を確認） |
| 参照 REF-CDX17-DEFS | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/cryptography-defs.schema.json) CycloneDX 1.7の参照Schema：cryptography-defs.schema.json；CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式本文・参照閉包を確認） |
| 参照 REF-CDX17-JSF | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/jsf-0.82.schema.json) CycloneDX 1.7の参照Schema：jsf-0.82.schema.json；CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式本文・参照閉包を確認） |
| 参照 REF-CDX17-LICENSES | [公式文書](https://raw.githubusercontent.com/CycloneDX/specification/4b3f59453366e27c8073fd24e98bf21ef8892c8e/schema/spdx.schema.json) CycloneDX 1.7の参照Schema：spdx.schema.json；CycloneDX specification 1.7 / commit 4b3f59453366e27c8073fd24e98bf21ef8892c8e；確認日 2026-12-28（公式本文・参照閉包を確認） |
| 参照 REF-JSONSCHEMA410 | [公式文書](https://python-jsonschema.readthedocs.io/en/v4.10.3/validate/) Draft7Validator、RefResolver、FormatChecker。未登録formatは厳密検査の成功根拠にしない；jsonschema 4.10.3（現在の導入版）；確認日 2026-12-28（版固定公式文書を確認） |
| 実施Sprint | Sprint 2、Sprint 4 |
| 候補Sprint | Sprint 2、Sprint 4 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 改訂3・OBS-0050：CDX 1.7／SPDX 2.3のネイティブ14出力は保存Schemaエラー0・参照不整合0。必須10出力を各expected.jsonへ個別照合し、部品・辺の欠落/余分0、版/purl一致、取得対象licenseとOR式保持を確認。SPDX declared/concluded、CDX expression、root/file関係を分離。 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 合格は固定した必須10回の条件に限り、探索の条件式欠落・OS別完全性は合格範囲外。 OBS-0050 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0037 / S1-06-03-001 | SPDX出力・比較の実行ID・終了コードなし。 | 対象外 |  /  /  | [Sprint 2予定](../sprints/sprint-02.md)；[当時調査](../research/01-sbom-basics.md#公式資料)。Sprint 2開始指示後にF-01と計画を調整する。 |
| OBS-0044 / 新規実行 | CLI4工程すべて終了0。SPDX-2.3/dataLicense=CC0-1.0を確認し、SPDX 2.3 Schemaエラー0・参照不整合0。両形式のname/version/purl・2依存辺・既知3license・欠落状態を独立正解と照合し保持を確認。 | 合格 | Sprint 1はCycloneDX出力だけでSPDXと比較していなかった。 / 同じ固定入力・Trivy版・licenseスキャナー設定でネイティブ2形式を生成。root/fileラッパーとCONTAINS/DESCRIBESはlibrary依存辺から分離、生JSONと正規化結果を保存。 / SPDX 2.3の生成・Schema・ID参照を確認し、両形式の保持情報と欠落状態を説明。 | [実行・全工程終了コード](../../results/sprint2/S2-20261228-01/execution.json)；[Schema・対照](../../results/sprint2/S2-20261228-01/schema-validation.json)；[独立正解との差分](../../results/sprint2/S2-20261228-01/comparison.json)；[入力freeze](../../results/sprint2/S2-20261228-01/input-freeze.json) |
| OBS-0050 / 新規実行 | CDX 1.7／SPDX 2.3のネイティブ14出力は保存Schemaエラー0・参照不整合0。必須10出力を各expected.jsonへ個別照合し、部品・辺の欠落/余分0、版/purl一致、取得対象licenseとOR式保持を確認。SPDX declared/concluded、CDX expression、root/file関係を分離。 必須10/10合格、探索4/4実行完了（必須合否と別集計）。全14生成物の保存Schemaエラー0・参照不整合0。循環は両形式5部品5辺一致。条件付き依存は両形式5部品4辺だがsys_platform式が保持されず、OS別完全性は未確認。 | 合格 | Sprint 2の限定入力から7ケースへ拡張し必須条件を満たした。条件付き依存では出力にsys_platform式がないことを保存JSONで確認。内部原因・仕様上の理由は追加調査していない。 / 所有者承認済みの固定資材・改訂3に対する保存済み14実行だけを照合し、既存観察へ結果を追記。今回Trivy・Schemaの再実行、環境変更、DB取得はなし。 / 必須10実行の固定部品・辺・版/purl・取得対象licenseのOR式保持・欠落区分とSchema/参照エラー0を確認。探索4件は別枠で完了・制約を記録し、OS別完全性の合格へ流用しない。 | [全14件の独立正解照合・JSONポインター・SHA-256](../../results/sprint4/result-registration-20261230/comparison.json)；[S4-20261230T055013186242Z-poetry 実行記録](../../results/sprint4/S4-20261230T055013186242Z-poetry/execution.json)／[Schema記録](../../results/sprint4/S4-20261230T055013186242Z-poetry/schema-validation.json)；[S4-20261230T060448511987Z-npm-prod 実行記録](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/execution.json)／[Schema記録](../../results/sprint4/S4-20261230T060448511987Z-npm-prod/schema-validation.json)；[S4-20261230T061127637407Z-requirements-direct 実行記録](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/execution.json)／[Schema記録](../../results/sprint4/S4-20261230T061127637407Z-requirements-direct/schema-validation.json)；[S4-20261230T061503666766Z-cycle 実行記録](../../results/sprint4/S4-20261230T061503666766Z-cycle/execution.json)／[Schema記録](../../results/sprint4/S4-20261230T061503666766Z-cycle/schema-validation.json) |

## TP-C-06-03-002：API・MCP・エージェント連携 {#tp-c-06-03-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | C-02 MCP連携 / ツール連携 / API・MCP・エージェント連携 |
| 計画・分類（ID発行時の分類） | TP-C / 06 証跡・非機能・連携 / 03 将来の評価領域 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 将来構想を実装済みと扱わない。拡張性。 |
| 公式文書・該当箇所・対象版 | 研究ロードマップ（2026-12-27）；API・MCP実装版・対象仕様未選定 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | Sprint 1はCLI・自作PythonのPoC。API/MCPサービスは未実装。 |
| 実行手順 | 対象外。将来の実行指示後にAPI方式と入力制限・権限・監査の計画を作成する。 |
| 期待結果 | Sprint 1ではAPI/MCPの利用可否を判定しない。 |
| 公式仕様との差異 | 対象API・MCP仕様との差異は未判定。 |
| 利用可否・制約 | API/MCP経由の機能利用は未判断。 |
| 備考・技術Tips | [ロードマップ](../architecture/research-roadmap.md)。再評価はAPI方式整理の着手時。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 旧Sprint対象外から技術計画の今後の対象へ移行。未実行のため未検証。 OBS-0038 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0038 / S1-06-03-002 | 連携実行の証跡なし。 | 対象外 |  /  /  | [ロードマップ](../architecture/research-roadmap.md)。再評価はAPI方式整理の着手時。 |

## TP-B-06-03-003：GPU負荷の評価 {#tp-b-06-03-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | B-04 推論性能・資源 / GPU資源 / GPU負荷評価 |
| 計画・分類（ID発行時の分類） | TP-B / 06 証跡・非機能・連携 / 03 将来の評価領域 / 003 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 共通評価軸の対象外範囲を明示する。リソース。 |
| 公式文書・該当箇所・対象版 | 研究方針の共通評価軸；対象GPU・ドライバー・計測手段の版は未選定 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | Sprint 1はGPUを使用する計画・処理を持たない。 |
| 実行手順 | 対象外。GPUを対象とする将来PoCで対象版・測定条件・閾値を定義する。 |
| 期待結果 | Sprint 1ではGPU使用量の合否を判定しない。 |
| 公式仕様との差異 | GPUに関する受入仕様がなく、仕様差異は未判定。 |
| 利用可否・制約 | GPU環境での適合は未判断。 |
| 備考・技術Tips | [共通評価軸](../architecture/project-identity.md#共通評価軸)；[当時の環境条件](../../README.md)。見直しはGPUを対象とする計画の作成時。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 旧Sprint対象外から技術計画の今後の対象へ移行。未実行のため未検証。 OBS-0039 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0039 / S1-06-03-003 | GPU負荷測定は未検証。実行ID・測定ログなし。 | 対象外 |  /  /  | [共通評価軸](../architecture/project-identity.md#共通評価軸)；[当時の環境条件](../../README.md)。見直しはGPUを対象とする計画の作成時。 |

## TP-D-06-03-004：認証認可・情報保護 {#tp-d-06-03-004}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | D-02 セキュリティ / 認証・認可 / アクセス・情報保護 |
| 計画・分類（ID発行時の分類） | TP-D / 06 証跡・非機能・連携 / 03 将来の評価領域 / 004 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | セキュリティ評価の対象外範囲を明示する。セキュリティ。 |
| 公式文書・該当箇所・対象版 | 研究方針の共通評価軸；対象サービス・認可製品・仕様の版は未選定 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | Sprint 1にサービスの認証認可・情報保護の試験計画はない。 |
| 実行手順 | 対象外。サービス化等の別計画で権限・情報保護・監査の要求とテストを定義する。 |
| 期待結果 | 脆弱性照合の成功をアクセス制御・情報保護全般の合格へ拡張しない。 |
| 公式仕様との差異 | 対象機能の公式仕様・受入仕様が未選定であり、差異は未判定。 |
| 利用可否・制約 | サービスとしての安全な運用は未判断。 |
| 備考・技術Tips | [共通評価軸](../architecture/project-identity.md#共通評価軸)；[Sprint 1の対象範囲](../verification/sprint1-trivy.md#前提・入力)。見直しはAPI化・権限設計の着手時。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 旧Sprint対象外から技術計画の今後の対象へ移行。未実行のため未検証。 OBS-0040 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0040 / S1-06-03-004 | 認証認可・秘密情報保護の試験は未検証。該当ログなし。 | 対象外 |  /  /  | [共通評価軸](../architecture/project-identity.md#共通評価軸)；[Sprint 1の対象範囲](../verification/sprint1-trivy.md#前提・入力)。見直しはAPI化・権限設計の着手時。 |

## TP-D-06-03-005：保守・費用の比較 {#tp-d-06-03-005}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | D-05 運用管理 / 継続運用 / 保守・費用 |
| 計画・分類（ID発行時の分類） | TP-D / 06 証跡・非機能・連携 / 03 将来の評価領域 / 005 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 運用評価の対象外範囲を明示する。運用性。 |
| 公式文書・該当箇所・対象版 | 研究方針の共通評価軸；比較方式・費用基準・保守期間は未選定 |
| 期待値の根拠 | 事後整理。公式概要・CLI・自作仕様の別は参照欄を参照。版固定仕様適合は未判定。 |
| 前提条件・入力 | Sprint 1に複数方式の保守・費用比較条件はない。 |
| 実行手順 | 対象外。別の方式比較計画で導入・保守・監査工数と費用の測定基準を定義する。 |
| 期待結果 | Sprint 1で保守容易性や費用優位を判定しない。 |
| 公式仕様との差異 | 比較対象・基準が未選定であり、差異は未判定。 |
| 利用可否・制約 | 費用上の適合や他方式に対する優位性は未判断。 |
| 備考・技術Tips | [共通評価軸](../architecture/project-identity.md#共通評価軸)；[方式比較の計画](../comparison/index.md)。見直しは方式比較の実行指示後。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 旧Sprint対象外から技術計画の今後の対象へ移行。未実行のため未検証。 OBS-0041 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0041 / S1-06-03-005 | 保守・費用比較は未検証。比較実行・集計記録なし。 | 対象外 |  /  /  | [共通評価軸](../architecture/project-identity.md#共通評価軸)；[方式比較の計画](../comparison/index.md)。見直しは方式比較の実行指示後。 |

## TP-A-10-01-001：VEX適用と根拠 {#tp-a-10-01-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-07 拡張機能 / 脆弱性情報拡張 / VEXの用途・根拠 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 01 方式・用途評価 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 2 |
| 検証目的 | VEX適用前後でID・影響根拠・適用期限を追跡する。 |
| 公式文書・該当箇所・対象版 | OpenVEX v0.2.0・Trivy 0.77.0固定公式資料 |
| 期待値の根拠 | STEP 3-9所有者承認・OpenVEX v0.2.0・Trivy 0.77.0対象の固定受入条件 |
| 前提条件・入力 | 固定SBOM・保存DB・自作VEX・固定評価時点・正式実行承認 |
| 実行手順 | V01基準結果とV02適用結果を比較し、対象及び抑制情報を確認する。V03～V10で関連動作と制約を確認する。 |
| 期待結果 | 固定SBOMに対するVEX適用前後で対象CVE・製品・版・抑制結果・影響根拠を追跡できる。対象外の脆弱性は維持する。独自管理の期限・矛盾・不正入力は関連異常系で検証する。 |
| 公式仕様との差異 | 模擬VEXによる限定評価。本番製品の影響根拠の真正性は未検証。 |
| 利用可否・制約 | 条件付き利用可 |
| 備考・技術Tips | 模擬VEXによる限定評価。本番製品の影響根拠の真正性は未検証。 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目およびSTEP 7全5項目の正式承認。全8項目限定合格・Product Goal限定達成・条件付き利用可。<br><br>2027/01/02 最新版調査：OpenVEX 0.2.0。制約解消の根拠なし。 |
| 参照 REF-S8-SPEC-01 | [公式文書](https://logging.apache.org/security.html) apache-log4j-security.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.847402+00:00 |
| 参照 REF-S8-SPEC-02 | [公式文書](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) cve-2021-44228.json；Sprint 8固定参照資料；確認日 2027-01-01T04:48:22.332834+00:00 |
| 参照 REF-S8-SPEC-03 | [公式文書](https://www.first.org/cvss/v3.1/specification-document) cvss-v31.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:17.791831+00:00 |
| 参照 REF-S8-SPEC-04 | [公式文書](https://api.first.org/epss/) epss-api.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.253944+00:00 |
| 参照 REF-S8-SPEC-05 | [公式文書](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) openvex-v020.md；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.754408+00:00 |
| 参照 REF-S8-SPEC-06 | [公式文書](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) trivy-filtering.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.109900+00:00 |
| 参照 REF-S8-SPEC-07 | [公式文書](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) trivy-vex.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:19.994455+00:00 |
| 参照 REF-S8-KEV | [公式文書](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) KEV掲載・非掲載の照合；2026.12.31；確認日 2027-01-01 |
| 実施Sprint | Sprint 8 |
| 候補Sprint | Sprint 8 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。VEX適用前9件、適用後8件。CVE-2023-45803のみ抑制。対象製品・版・抑制理由・情報源を保存。 OBS-0064 |
| 関連計画 | TP-B、TP-C、TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0064 / 新規実行 | VEX適用前9件、適用後8件。CVE-2023-45803のみ抑制。対象製品・版・抑制理由・情報源を保存。 限定合格。模擬VEXによる限定評価。本番製品の影響根拠の真正性は未検証。 | 合格 | 承認済み期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / VEX適用前9件、適用後8件。CVE-2023-45803のみ抑制。対象製品・版・抑制理由・情報源を保存。 | [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)；[pass-1/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)；[pass-2/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)；[inputs/expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)；[execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)；[sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)；[pass-1/V01.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V01.json)；[pass-1/V02.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V02.json)；[pass-1/vex-comparison.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/vex-comparison.json)；[inputs/vex/V02.vex.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/vex/V02.vex.json) |

## TP-A-10-01-002：AIBOM・モデル由来台帳 {#tp-a-10-01-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-07 拡張機能 / AI資産台帳 / AIBOM・モデル由来台帳 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 01 方式・用途評価 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | モデル・データの由来、権利、版とSBOMの関連を記録する。 |
| 公式文書・該当箇所・対象版 | Sprint 9の既存参照REF-S9-CDXGEN（13.12.1）、REF-S9-CDX（1.7）、REF-S9-SPDX（3.0.1）を使用。URL・確認日はreferencesを参照。今回の公式資料再取得なし。 |
| 期待値の根拠 | 既存改訂1の目的・期待本文を維持した事後総合評価。2027-01-02研究責任者最終承認。 |
| 前提条件・入力 | Sprint 9正式30項目の登録・研究責任者の最終評価承認済み。 |
| 実行手順 | 正式30項目・6指標と既存実機証跡を集約し、従来の総合期待結果と比較する。 |
| 期待結果 | モデル・データの由来、権利、版とSBOMの関連を記録する。 |
| 公式仕様との差異 | 実機で確認：総合期待条件に対する情報不足。版固定公式仕様への全面適合は未判定。 |
| 利用可否・制約 | 総合評価は利用判断保留。個別用途は検証済み条件に限定して利用可。 cdxgen 13.12.1・CycloneDX 1.7・SPDX 3.0.1・固定2モデル・固定revision・固定検証環境に限定。モデル識別・Revision・ハッシュ・内部情報を独立資料と照合し、ライセンス・由来・不明情報を明示して人が補完する。Schema・参照整合性・業務ルールの検証を区別する。物理遮断、本番適用、推論品質、攻撃耐性、法的適合性は未検証。 |
| 備考・技術Tips | 過去の未検証評価はexecutive.assessment_historyと更新前バックアップへ保存。正式30項目は不変。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 不合格 |
| 判定根拠・選択履歴 | 完全自動取得、正式モデル識別、パラメータ数取得、不明情報・データセット情報の明示的管理が不十分であるため、AIBOM総合試験は不合格。 OBS-0099 |
| 関連計画 | TP-B、TP-C、TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0099 / 新規実行 | 完全自動取得、正式モデル識別、パラメータ数取得、不明情報・データセット情報の明示的管理が不十分であるため、AIBOM総合試験は不合格。 個別用途は検証済み条件に限定して利用可。 | 不合格 | 完全自動取得、正式モデル識別、パラメータ数取得、不明情報・データセット情報の明示的管理が不十分であるため、AIBOM総合試験は不合格。 / 既存正式30項目と6指標の集約評価のみ。追加実機検証・原本変更なし。 / モデル・データの由来、権利、版とSBOMの関連を記録する。 完全自動取得・正式モデル識別・パラメータ数・不明情報・データセット情報の不足を解消し、承認済み条件で証跡を取得すること。追加実行は別途承認。 | [総合評価・承認記録](../../results/achernar-final/A-FINAL-20270102T075817549187Z/assessment.json) |

## TP-B-10-01-003：モデル品質と用途適合 {#tp-b-10-01-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | B-03 AI回答品質 / 用途適合・品質 / モデル品質と用途適合 |
| 計画・分類（ID発行時の分類） | TP-B / 10 新規設計の研究課題 / 01 方式・用途評価 / 003 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 自作正解で回答品質と不適切回答・棄却条件を評価する。 |
| 公式文書・該当箇所・対象版 | 公式URL・該当箇所・対象版・確認日を実行前に確定。現在は未選定。 |
| 期待値の根拠 | 研究上の受入基準案。公式版・用途・閾値未確定につき実行前レビュー必須。 |
| 前提条件・入力 | 公開・自作入力、対象版・環境・指標の選定、所有者の実行指示。追加導入・設定変更は事前相談。 |
| 実行手順 | 提案・未実行。モデル・量子化・プロンプト・正解・指標・閾値を実行前に固定。 |
| 期待結果 | 自作正解で回答品質と不適切回答・棄却条件を評価する。 |
| 公式仕様との差異 | 未判定（版固定公式資料・実機結果なし） |
| 利用可否・制約 | 未判断。構想を実装済み・採用済みと扱わない。 |
| 備考・技術Tips | 実行指示前。数値閾値未定の項目は実行可能な計画として完了扱いしない。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 新規の計画設計のみ。実行・測定なし。  |
| 関連計画 | TP-A、TP-C、TP-D |

実機履歴なし。未実行。

## TP-B-10-01-004：推論方式とCPU資源・性能比較 {#tp-b-10-01-004}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | B-02 推論基盤 / 推論方式 / エンジン方式・CPU資源・性能比較 |
| 計画・分類（ID発行時の分類） | TP-B / 10 新規設計の研究課題 / 01 方式・用途評価 / 004 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 同一用途でCPU・メモリ・時間・スループットの条件と差分を記録する。 |
| 公式文書・該当箇所・対象版 | 公式URL・該当箇所・対象版・確認日を実行前に確定。現在は未選定。 |
| 期待値の根拠 | 研究上の受入基準案。公式版・用途・閾値未確定につき実行前レビュー必須。 |
| 前提条件・入力 | 公開・自作入力、対象版・環境・指標の選定、所有者の実行指示。追加導入・設定変更は事前相談。 |
| 実行手順 | 提案・未実行。MoE・SLM・ONNXは候補。対象版と反復条件を選定後に計画。 |
| 期待結果 | 同一用途でCPU・メモリ・時間・スループットの条件と差分を記録する。 |
| 公式仕様との差異 | 未判定（版固定公式資料・実機結果なし） |
| 利用可否・制約 | 未判断。構想を実装済み・採用済みと扱わない。 |
| 備考・技術Tips | 実行指示前。数値閾値未定の項目は実行可能な計画として完了扱いしない。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 新規の計画設計のみ。実行・測定なし。  |
| 関連計画 | TP-A、TP-C、TP-D |

実機履歴なし。未実行。

## TP-B-10-01-005：モデル資材の閉域搬入 {#tp-b-10-01-005}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | B-05 モデル運用 / 資材管理 / モデル資材の閉域搬入 |
| 計画・分類（ID発行時の分類） | TP-B / 10 新規設計の研究課題 / 01 方式・用途評価 / 005 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | モデル・ランタイムの真正性・互換性・権利を確認して隔離環境で復元する。 |
| 公式文書・該当箇所・対象版 | 公式URL・該当箇所・対象版・確認日を実行前に確定。現在は未選定。 |
| 期待値の根拠 | 研究上の受入基準案。公式版・用途・閾値未確定につき実行前レビュー必須。 |
| 前提条件・入力 | 公開・自作入力、対象版・環境・指標の選定、所有者の実行指示。追加導入・設定変更は事前相談。 |
| 実行手順 | 提案・未実行。Aの台帳とDの隔離条件を参照し、DB搬入試験を代用しない。 |
| 期待結果 | モデル・ランタイムの真正性・互換性・権利を確認して隔離環境で復元する。 |
| 公式仕様との差異 | 未判定（版固定公式資料・実機結果なし） |
| 利用可否・制約 | 未判断。構想を実装済み・採用済みと扱わない。 |
| 備考・技術Tips | 実行指示前。数値閾値未定の項目は実行可能な計画として完了扱いしない。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 新規の計画設計のみ。実行・測定なし。  |
| 関連計画 | TP-A、TP-C、TP-D |

実機履歴なし。未実行。

## TP-C-10-01-006：API化方式の比較・設計 {#tp-c-10-01-006}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | C-01 API連携基盤 / API設計 / API化方式比較・設計 |
| 計画・分類（ID発行時の分類） | TP-C / 10 新規設計の研究課題 / 01 方式・用途評価 / 006 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 同期非同期・ジョブ・入力制限・証跡API・認可境界の方式と制約を比較し設計根拠を残す。 |
| 公式文書・該当箇所・対象版 | 公式URL・該当箇所・対象版・確認日を実行前に確定。現在は未選定。 |
| 期待値の根拠 | 研究上の受入基準案。公式版・用途・閾値未確定につき実行前レビュー必須。 |
| 前提条件・入力 | 公開・自作入力、対象版・環境・指標の選定、所有者の実行指示。追加導入・設定変更は事前相談。 |
| 実行手順 | 提案・未実行。FastAPI等は候補。公式対象版・方式比較資料を選定。実装試験とは分離。 |
| 期待結果 | 同期非同期・ジョブ・入力制限・証跡API・認可境界の方式と制約を比較し設計根拠を残す。 |
| 公式仕様との差異 | 未判定（版固定公式資料・実機結果なし） |
| 利用可否・制約 | 未判断。構想を実装済み・採用済みと扱わない。 |
| 備考・技術Tips | 実行指示前。数値閾値未定の項目は実行可能な計画として完了扱いしない。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 新規の計画設計のみ。実行・測定なし。  |
| 関連計画 | TP-A、TP-B、TP-D |

実機履歴なし。未実行。

## TP-C-10-01-007：エージェント・MCPのタスク実行 {#tp-c-10-01-007}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | C-03 エージェント制御 / タスク処理 / MCPによるエージェントタスク実行 |
| 計画・分類（ID発行時の分類） | TP-C / 10 新規設計の研究課題 / 01 方式・用途評価 / 007 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 自作シナリオの達成率とツール権限・失敗・再開履歴を確認する。 |
| 公式文書・該当箇所・対象版 | 公式URL・該当箇所・対象版・確認日を実行前に確定。現在は未選定。 |
| 期待値の根拠 | 研究上の受入基準案。公式版・用途・閾値未確定につき実行前レビュー必須。 |
| 前提条件・入力 | 公開・自作入力、対象版・環境・指標の選定、所有者の実行指示。追加導入・設定変更は事前相談。 |
| 実行手順 | 提案・未実行。基盤版・MCP仕様・シナリオ・Dのポリシーを固定。 |
| 期待結果 | 自作シナリオの達成率とツール権限・失敗・再開履歴を確認する。 |
| 公式仕様との差異 | 未判定（版固定公式資料・実機結果なし） |
| 利用可否・制約 | 未判断。構想を実装済み・採用済みと扱わない。 |
| 備考・技術Tips | 実行指示前。数値閾値未定の項目は実行可能な計画として完了扱いしない。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 新規の計画設計のみ。実行・測定なし。  |
| 関連計画 | TP-A、TP-B、TP-D |

実機履歴なし。未実行。

## TP-D-10-01-008：ポリシー・承認・監査の評価 {#tp-d-10-01-008}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | D-03 ガバナンス / ポリシー / 承認・監査 |
| 計画・分類（ID発行時の分類） | TP-D / 10 新規設計の研究課題 / 01 方式・用途評価 / 008 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 許可と拒否が規則と一致し、人間承認・監査証跡が追跡できる。 |
| 公式文書・該当箇所・対象版 | 公式URL・該当箇所・対象版・確認日を実行前に確定。現在は未選定。 |
| 期待値の根拠 | 研究上の受入基準案。公式版・用途・閾値未確定につき実行前レビュー必須。 |
| 前提条件・入力 | 公開・自作入力、対象版・環境・指標の選定、所有者の実行指示。追加導入・設定変更は事前相談。 |
| 実行手順 | 提案・未実行。OPAは候補で未導入。規則と対象版・自作正負例を固定。 |
| 期待結果 | 許可と拒否が規則と一致し、人間承認・監査証跡が追跡できる。 |
| 公式仕様との差異 | 未判定（版固定公式資料・実機結果なし） |
| 利用可否・制約 | 未判断。構想を実装済み・採用済みと扱わない。 |
| 備考・技術Tips | 実行指示前。数値閾値未定の項目は実行可能な計画として完了扱いしない。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 新規の計画設計のみ。実行・測定なし。  |
| 関連計画 | TP-A、TP-B、TP-C |

実機履歴なし。未実行。

## TP-D-10-01-009：共通再現性・証跡と真正性 {#tp-d-10-01-009}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | D-04 信頼性 / 再現性・証跡 / 共通再現性・真正性 |
| 計画・分類（ID発行時の分類） | TP-D / 10 新規設計の研究課題 / 01 方式・用途評価 / 009 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 実行時の入力・コード・DB・モデル版、時刻・終了コード・比較条件と信頼できる搬入元を記録する。 |
| 公式文書・該当箇所・対象版 | 公式URL・該当箇所・対象版・確認日を実行前に確定。現在は未選定。 |
| 期待値の根拠 | 研究上の受入基準案。公式版・用途・閾値未確定につき実行前レビュー必須。 |
| 前提条件・入力 | 公開・自作入力、対象版・環境・指標の選定、所有者の実行指示。追加導入・設定変更は事前相談。 |
| 実行手順 | 提案・未実行。ハッシュは完全性、署名・信頼経路は真正性として別記録。 |
| 期待結果 | 実行時の入力・コード・DB・モデル版、時刻・終了コード・比較条件と信頼できる搬入元を記録する。 |
| 公式仕様との差異 | 未判定（版固定公式資料・実機結果なし） |
| 利用可否・制約 | 未判断。構想を実装済み・採用済みと扱わない。 |
| 備考・技術Tips | 実行指示前。数値閾値未定の項目は実行可能な計画として完了扱いしない。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 新規の計画設計のみ。実行・測定なし。  |
| 関連計画 | TP-A、TP-B、TP-C |

実機履歴なし。未実行。

## TP-D-10-01-010：方式比較の共通条件・判断 {#tp-d-10-01-010}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | D-06 共通技術評価 / 評価基準 / 共通比較・判断 |
| 計画・分類（ID発行時の分類） | TP-D / 10 新規設計の研究課題 / 01 方式・用途評価 / 010 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 9評価軸で同一用途・同一条件を比較し対象外とコストを含む利用判断を残す。 |
| 公式文書・該当箇所・対象版 | 公式URL・該当箇所・対象版・確認日を実行前に確定。現在は未選定。 |
| 期待値の根拠 | 研究上の受入基準案。公式版・用途・閾値未確定につき実行前レビュー必須。 |
| 前提条件・入力 | 公開・自作入力、対象版・環境・指標の選定、所有者の実行指示。追加導入・設定変更は事前相談。 |
| 実行手順 | 提案・未実行。既存製品・汎用基盤・自作方式は研究対象。未導入製品を評価済みとしない。 |
| 期待結果 | 9評価軸で同一用途・同一条件を比較し対象外とコストを含む利用判断を残す。 |
| 公式仕様との差異 | 未判定（版固定公式資料・実機結果なし） |
| 利用可否・制約 | 未判断。構想を実装済み・採用済みと扱わない。 |
| 備考・技術Tips | 実行指示前。数値閾値未定の項目は実行可能な計画として完了扱いしない。 |
| 参照 REF-PENDING | 公式URL未選定／自作資料 公式URL・該当箇所・対象版の選定が実行前条件；未選定；確認日 未確認 |
| 実施Sprint | 未実施 |
| 候補Sprint | 未割当 |
| 最終判定 | 未検証 |
| 判定根拠・選択履歴 | 新規の計画設計のみ。実行・測定なし。  |
| 関連計画 | TP-A、TP-B、TP-C |

実機履歴なし。未実行。

## TP-A-03-03-001：EPSS取得・CVE照合 {#tp-a-03-03-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 脆弱性情報拡張 / EPSS取得・CVE照合 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 03 脆弱性情報拡張 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 固定25 CVEのEPSS値・percentile・日付を照合する。 |
| 公式文書・該当箇所・対象版 | Sprint 8固定公式資料 |
| 期待値の根拠 | 固定受入条件案・実行前レビュー |
| 前提条件・入力 | 固定入力・保存データ・所有者の実行承認 |
| 実行手順 | 固定25 CVEのEPSS値・percentile・日付を照合する。 |
| 期待結果 | 固定25 CVEのEPSS値・percentile・日付を照合する。 |
| 公式仕様との差異 | EPSS評価日2026-12-31。予測精度そのものは未検証。 |
| 利用可否・制約 | 条件付き利用可 |
| 備考・技術Tips | EPSS評価日2026-12-31。予測精度そのものは未検証。 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目およびSTEP 7全5項目の正式承認。全8項目限定合格・Product Goal限定達成・条件付き利用可。<br><br>2027/01/02 最新版調査：EPSS v5を調査。保存データのモデル版は未確認。 |
| 参照 REF-S8-SPEC-01 | [公式文書](https://logging.apache.org/security.html) apache-log4j-security.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.847402+00:00 |
| 参照 REF-S8-SPEC-02 | [公式文書](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) cve-2021-44228.json；Sprint 8固定参照資料；確認日 2027-01-01T04:48:22.332834+00:00 |
| 参照 REF-S8-SPEC-03 | [公式文書](https://www.first.org/cvss/v3.1/specification-document) cvss-v31.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:17.791831+00:00 |
| 参照 REF-S8-SPEC-04 | [公式文書](https://api.first.org/epss/) epss-api.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.253944+00:00 |
| 参照 REF-S8-SPEC-05 | [公式文書](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) openvex-v020.md；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.754408+00:00 |
| 参照 REF-S8-SPEC-06 | [公式文書](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) trivy-filtering.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.109900+00:00 |
| 参照 REF-S8-SPEC-07 | [公式文書](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) trivy-vex.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:19.994455+00:00 |
| 参照 REF-S8-KEV | [公式文書](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) KEV掲載・非掲載の照合；2026.12.31；確認日 2027-01-01 |
| 実施Sprint | Sprint 8 |
| 候補Sprint | Sprint 8 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。固定25 CVEのEPSS値・percentile・日付が保存データと25/25一致。 OBS-0061 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0061 / 新規実行 | 固定25 CVEのEPSS値・percentile・日付が保存データと25/25一致。 限定合格。EPSS評価日2026-12-31。予測精度そのものは未検証。 | 合格 | 承認済み期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / 固定25 CVEのEPSS値・percentile・日付が保存データと25/25一致。 | [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)；[pass-1/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)；[pass-2/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)；[inputs/expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)；[execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)；[sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt) |

## TP-A-03-03-002：KEV掲載・非掲載照合 {#tp-a-03-03-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 脆弱性情報拡張 / KEV掲載・非掲載照合 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 03 脆弱性情報拡張 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 固定25 CVEで掲載1件・非掲載24件を確認する。 |
| 公式文書・該当箇所・対象版 | Sprint 8固定公式資料 |
| 期待値の根拠 | 固定受入条件案・実行前レビュー |
| 前提条件・入力 | 固定入力・保存データ・所有者の実行承認 |
| 実行手順 | 固定25 CVEで掲載1件・非掲載24件を確認する。 |
| 期待結果 | 固定25 CVEで掲載1件・非掲載24件を確認する。 |
| 公式仕様との差異 | KEVカタログ版2026.12.31。非掲載は悪用実績がないことを保証しない。 |
| 利用可否・制約 | 条件付き利用可 |
| 備考・技術Tips | KEVカタログ版2026.12.31。非掲載は悪用実績がないことを保証しない。 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目およびSTEP 7全5項目の正式承認。全8項目限定合格・Product Goal限定達成・条件付き利用可。<br><br>2027/01/02 最新版調査：KEVカタログ更新による制約解消の根拠なし。 |
| 参照 REF-S8-SPEC-01 | [公式文書](https://logging.apache.org/security.html) apache-log4j-security.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.847402+00:00 |
| 参照 REF-S8-SPEC-02 | [公式文書](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) cve-2021-44228.json；Sprint 8固定参照資料；確認日 2027-01-01T04:48:22.332834+00:00 |
| 参照 REF-S8-SPEC-03 | [公式文書](https://www.first.org/cvss/v3.1/specification-document) cvss-v31.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:17.791831+00:00 |
| 参照 REF-S8-SPEC-04 | [公式文書](https://api.first.org/epss/) epss-api.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.253944+00:00 |
| 参照 REF-S8-SPEC-05 | [公式文書](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) openvex-v020.md；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.754408+00:00 |
| 参照 REF-S8-SPEC-06 | [公式文書](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) trivy-filtering.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.109900+00:00 |
| 参照 REF-S8-SPEC-07 | [公式文書](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) trivy-vex.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:19.994455+00:00 |
| 参照 REF-S8-KEV | [公式文書](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) KEV掲載・非掲載の照合；2026.12.31；確認日 2027-01-01 |
| 実施Sprint | Sprint 8 |
| 候補Sprint | Sprint 8 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。固定25 CVEのKEV掲載判定が25/25一致。掲載1件・非掲載24件。 OBS-0062 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0062 / 新規実行 | 固定25 CVEのKEV掲載判定が25/25一致。掲載1件・非掲載24件。 限定合格。KEVカタログ版2026.12.31。非掲載は悪用実績がないことを保証しない。 | 合格 | 承認済み期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / 固定25 CVEのKEV掲載判定が25/25一致。掲載1件・非掲載24件。 | [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)；[pass-1/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)；[pass-2/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)；[inputs/expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)；[execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)；[sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt) |

## TP-A-03-03-003：KEV掲載CVEの実機検出 {#tp-a-03-03-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 脆弱性情報拡張 / KEV掲載CVEの実機検出 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 03 脆弱性情報拡張 / 003 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 自作静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出する。 |
| 公式文書・該当箇所・対象版 | Sprint 8固定公式資料 |
| 期待値の根拠 | 固定受入条件案・実行前レビュー |
| 前提条件・入力 | 固定入力・保存データ・所有者の実行承認 |
| 実行手順 | 自作静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出する。 |
| 期待結果 | 自作静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出する。 |
| 公式仕様との差異 | 固定静的SBOMによる検証。脆弱なライブラリの導入・実行なし。 |
| 利用可否・制約 | 条件付き利用可 |
| 備考・技術Tips | 固定静的SBOMによる検証。脆弱なライブラリの導入・実行なし。 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目およびSTEP 7全5項目の正式承認。全8項目限定合格・Product Goal限定達成・条件付き利用可。<br><br>2027/01/02 最新版調査：Trivy 0.77.0。制約解消の根拠なし。 |
| 参照 REF-S8-SPEC-01 | [公式文書](https://logging.apache.org/security.html) apache-log4j-security.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.847402+00:00 |
| 参照 REF-S8-SPEC-02 | [公式文書](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) cve-2021-44228.json；Sprint 8固定参照資料；確認日 2027-01-01T04:48:22.332834+00:00 |
| 参照 REF-S8-SPEC-03 | [公式文書](https://www.first.org/cvss/v3.1/specification-document) cvss-v31.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:17.791831+00:00 |
| 参照 REF-S8-SPEC-04 | [公式文書](https://api.first.org/epss/) epss-api.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.253944+00:00 |
| 参照 REF-S8-SPEC-05 | [公式文書](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) openvex-v020.md；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.754408+00:00 |
| 参照 REF-S8-SPEC-06 | [公式文書](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) trivy-filtering.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.109900+00:00 |
| 参照 REF-S8-SPEC-07 | [公式文書](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) trivy-vex.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:19.994455+00:00 |
| 参照 REF-S8-KEV | [公式文書](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) KEV掲載・非掲載の照合；2026.12.31；確認日 2027-01-01 |
| 実施Sprint | Sprint 8 |
| 候補Sprint | Sprint 8 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出。CVSS 10.0、EPSS 0.99999、KEV掲載を確認。 OBS-0063 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0063 / 新規実行 | 静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出。CVSS 10.0、EPSS 0.99999、KEV掲載を確認。 限定合格。固定静的SBOMによる検証。脆弱なライブラリの導入・実行なし。 | 合格 | 承認済み期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / 静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出。CVSS 10.0、EPSS 0.99999、KEV掲載を確認。 | [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)；[pass-1/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)；[pass-2/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)；[inputs/expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)；[execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)；[sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)；[pass-1/log4j.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/log4j.json)；[pass-2/log4j.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/log4j.json) |

## TP-A-10-01-003：VEXステータス別動作 {#tp-a-10-01-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-07 拡張機能 / VEX拡張 / VEXステータス別動作 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 01 VEX拡張 / 003 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | not_affected・affected・under_investigation・fixedの挙動と利用条件を確認する。 |
| 公式文書・該当箇所・対象版 | Sprint 8固定公式資料 |
| 期待値の根拠 | 固定受入条件案・実行前レビュー |
| 前提条件・入力 | 固定入力・保存データ・所有者の実行承認 |
| 実行手順 | not_affected・affected・under_investigation・fixedの挙動と利用条件を確認する。 |
| 期待結果 | not_affected・affected・under_investigation・fixedの挙動と利用条件を確認する。 |
| 公式仕様との差異 | VEX宣言だけで修正済みと判断しない。fixedのTrivy実行は診断目的。 |
| 利用可否・制約 | 条件付き利用可 |
| 備考・技術Tips | VEX宣言だけで修正済みと判断しない。fixedのTrivy実行は診断目的。 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目およびSTEP 7全5項目の正式承認。全8項目限定合格・Product Goal限定達成・条件付き利用可。<br><br>2027/01/02 最新版調査：OpenVEX 0.2.0。制約解消の根拠なし。 |
| 参照 REF-S8-SPEC-01 | [公式文書](https://logging.apache.org/security.html) apache-log4j-security.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.847402+00:00 |
| 参照 REF-S8-SPEC-02 | [公式文書](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) cve-2021-44228.json；Sprint 8固定参照資料；確認日 2027-01-01T04:48:22.332834+00:00 |
| 参照 REF-S8-SPEC-03 | [公式文書](https://www.first.org/cvss/v3.1/specification-document) cvss-v31.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:17.791831+00:00 |
| 参照 REF-S8-SPEC-04 | [公式文書](https://api.first.org/epss/) epss-api.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.253944+00:00 |
| 参照 REF-S8-SPEC-05 | [公式文書](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) openvex-v020.md；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.754408+00:00 |
| 参照 REF-S8-SPEC-06 | [公式文書](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) trivy-filtering.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.109900+00:00 |
| 参照 REF-S8-SPEC-07 | [公式文書](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) trivy-vex.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:19.994455+00:00 |
| 参照 REF-S8-KEV | [公式文書](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) KEV掲載・非掲載の照合；2026.12.31；確認日 2027-01-01 |
| 実施Sprint | Sprint 8 |
| 候補Sprint | Sprint 8 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。not_affectedは対象抑制、affectedとunder_investigationは対象維持。fixedはTrivyで抑制されたが、AEGISでは修正根拠不足として適用拒否。 OBS-0065 |
| 関連計画 | TP-B、TP-C、TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0065 / 新規実行 | not_affectedは対象抑制、affectedとunder_investigationは対象維持。fixedはTrivyで抑制されたが、AEGISでは修正根拠不足として適用拒否。 限定合格。VEX宣言だけで修正済みと判断しない。fixedのTrivy実行は診断目的。 | 合格 | 承認済み期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / not_affectedは対象抑制、affectedとunder_investigationは対象維持。fixedはTrivyで抑制されたが、AEGISでは修正根拠不足として適用拒否。 | [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)；[pass-1/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)；[pass-2/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)；[inputs/expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)；[execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)；[sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)；[pass-1/V02.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V02.json)；[pass-1/V03.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V03.json)；[pass-1/V04.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V04.json)；[pass-1/V05.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V05.json)；[pass-1/vex-comparison.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/vex-comparison.json)；[sprint8_policy.py](../../results/sprint8/S8-20270101T052318796768Z/sprint8_policy.py) |

## TP-A-10-01-004：VEX異常系・期限管理 {#tp-a-10-01-004}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-07 拡張機能 / VEX拡張 / VEX異常系・期限管理 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 01 VEX拡張 / 004 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | CVE・製品・版不一致、期限切れ、不正JSONを安全側に処理する。 |
| 公式文書・該当箇所・対象版 | Sprint 8固定公式資料 |
| 期待値の根拠 | 固定受入条件案・実行前レビュー |
| 前提条件・入力 | 固定入力・保存データ・所有者の実行承認 |
| 実行手順 | CVE・製品・版不一致、期限切れ、不正JSONを安全側に処理する。 |
| 期待結果 | CVE・製品・版不一致、期限切れ、不正JSONを安全側に処理する。 |
| 公式仕様との差異 | 期限管理はAEGIS独自仕様。OpenVEX全仕様への適合性は未検証。 |
| 利用可否・制約 | 条件付き利用可 |
| 備考・技術Tips | 期限管理はAEGIS独自仕様。OpenVEX全仕様への適合性は未検証。 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目およびSTEP 7全5項目の正式承認。全8項目限定合格・Product Goal限定達成・条件付き利用可。<br><br>2027/01/02 最新版調査：OpenVEX 0.2.0。制約解消の根拠なし。 |
| 参照 REF-S8-SPEC-01 | [公式文書](https://logging.apache.org/security.html) apache-log4j-security.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.847402+00:00 |
| 参照 REF-S8-SPEC-02 | [公式文書](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) cve-2021-44228.json；Sprint 8固定参照資料；確認日 2027-01-01T04:48:22.332834+00:00 |
| 参照 REF-S8-SPEC-03 | [公式文書](https://www.first.org/cvss/v3.1/specification-document) cvss-v31.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:17.791831+00:00 |
| 参照 REF-S8-SPEC-04 | [公式文書](https://api.first.org/epss/) epss-api.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.253944+00:00 |
| 参照 REF-S8-SPEC-05 | [公式文書](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) openvex-v020.md；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.754408+00:00 |
| 参照 REF-S8-SPEC-06 | [公式文書](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) trivy-filtering.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.109900+00:00 |
| 参照 REF-S8-SPEC-07 | [公式文書](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) trivy-vex.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:19.994455+00:00 |
| 参照 REF-S8-KEV | [公式文書](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) KEV掲載・非掲載の照合；2026.12.31；確認日 2027-01-01 |
| 実施Sprint | Sprint 8 |
| 候補Sprint | Sprint 8 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。CVE・製品・版不一致では対象を維持。期限切れと不正JSONは適用前に拒否。 OBS-0066 |
| 関連計画 | TP-B、TP-C、TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0066 / 新規実行 | CVE・製品・版不一致では対象を維持。期限切れと不正JSONは適用前に拒否。 限定合格。期限管理はAEGIS独自仕様。OpenVEX全仕様への適合性は未検証。 | 合格 | 承認済み期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / CVE・製品・版不一致では対象を維持。期限切れと不正JSONは適用前に拒否。 | [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)；[pass-1/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)；[pass-2/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)；[inputs/expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)；[execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)；[sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)；[pass-1/V06.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V06.json)；[pass-1/V07.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V07.json)；[pass-1/V08.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/V08.json)；[inputs/vex/V09.vex.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/vex/V09.vex.json)；[inputs/vex/V10.vex.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/vex/V10.vex.json)；[inputs/vex-policy.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/vex-policy.json)；[sprint8_policy.py](../../results/sprint8/S8-20270101T052318796768Z/sprint8_policy.py) |

## TP-A-03-04-001：統合対応優先度判定 {#tp-a-03-04-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 脆弱性情報拡張 / 統合対応優先度判定 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 04 脆弱性情報拡張 / 001 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | CVE・CVSS v3.1・EPSS・KEV・VEXを関連付け、固定14条件と照合する。 |
| 公式文書・該当箇所・対象版 | Sprint 8固定公式資料 |
| 期待値の根拠 | 固定受入条件案・実行前レビュー |
| 前提条件・入力 | 固定入力・保存データ・所有者の実行承認 |
| 実行手順 | CVE・CVSS v3.1・EPSS・KEV・VEXを関連付け、固定14条件と照合する。 |
| 期待結果 | CVE・CVSS v3.1・EPSS・KEV・VEXを関連付け、固定14条件と照合する。 |
| 公式仕様との差異 | 実データの影響評価はunassessed。VEX実測結果から最終対応判断への自動連携は未検証。統合判定14条件は模擬条件による評価。 |
| 利用可否・制約 | 条件付き利用可 |
| 備考・技術Tips | 実データの影響評価はunassessed。VEX実測結果から最終対応判断への自動連携は未検証。統合判定14条件は模擬条件による評価。 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目およびSTEP 7全5項目の正式承認。全8項目限定合格・Product Goal限定達成・条件付き利用可。<br><br>2027/01/02 最新版調査：CVSS 4.0の仕様を調査。現行制約を維持。 |
| 参照 REF-S8-SPEC-01 | [公式文書](https://logging.apache.org/security.html) apache-log4j-security.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.847402+00:00 |
| 参照 REF-S8-SPEC-02 | [公式文書](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) cve-2021-44228.json；Sprint 8固定参照資料；確認日 2027-01-01T04:48:22.332834+00:00 |
| 参照 REF-S8-SPEC-03 | [公式文書](https://www.first.org/cvss/v3.1/specification-document) cvss-v31.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:17.791831+00:00 |
| 参照 REF-S8-SPEC-04 | [公式文書](https://api.first.org/epss/) epss-api.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.253944+00:00 |
| 参照 REF-S8-SPEC-05 | [公式文書](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) openvex-v020.md；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.754408+00:00 |
| 参照 REF-S8-SPEC-06 | [公式文書](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) trivy-filtering.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.109900+00:00 |
| 参照 REF-S8-SPEC-07 | [公式文書](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) trivy-vex.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:19.994455+00:00 |
| 参照 REF-S8-KEV | [公式文書](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) KEV掲載・非掲載の照合；2026.12.31；確認日 2027-01-01 |
| 実施Sprint | Sprint 8 |
| 候補Sprint | Sprint 8 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。25 CVE・33レコードの情報を統合。CVSS v3.1取得31件・unknown 2件。固定統合判定14/14条件一致。 OBS-0067 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0067 / 新規実行 | 25 CVE・33レコードの情報を統合。CVSS v3.1取得31件・unknown 2件。固定統合判定14/14条件一致。 限定合格。実データの影響評価はunassessed。VEX実測結果から最終対応判断への自動連携は未検証。統合判定14条件は模擬条件による評価。 | 合格 | 承認済み期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / 25 CVE・33レコードの情報を統合。CVSS v3.1取得31件・unknown 2件。固定統合判定14/14条件一致。 | [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)；[pass-1/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)；[pass-2/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)；[inputs/expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)；[execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)；[sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)；[sprint8_policy.py](../../results/sprint8/S8-20270101T052318796768Z/sprint8_policy.py) |

## TP-A-03-04-002：統合判定の再現性 {#tp-a-03-04-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-03 脆弱性管理 / 脆弱性情報拡張 / 統合判定の再現性 |
| 計画・分類（ID発行時の分類） | TP-A / 03 脆弱性照合・判断 / 04 脆弱性情報拡張 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 固定入力・保存DB・保存データ・判定規則で2回の正規化結果が一致する。 |
| 公式文書・該当箇所・対象版 | Sprint 8固定公式資料 |
| 期待値の根拠 | 固定受入条件案・実行前レビュー |
| 前提条件・入力 | 固定入力・保存データ・所有者の実行承認 |
| 実行手順 | 固定入力・保存DB・保存データ・判定規則で2回の正規化結果が一致する。 |
| 期待結果 | 固定入力・保存DB・保存データ・判定規則で2回の正規化結果が一致する。 |
| 公式仕様との差異 | 同一環境・固定入力・保存DB・保存外部データによる限定再現性。 |
| 利用可否・制約 | 条件付き利用可 |
| 備考・技術Tips | 同一環境・固定入力・保存DB・保存外部データによる限定再現性。 2027-01-01 研究責任者・研究オーナーによるSTEP 6全4項目およびSTEP 7全5項目の正式承認。全8項目限定合格・Product Goal限定達成・条件付き利用可。<br><br>2027/01/02 最新版調査：固定条件による再現性検証の制約を維持。 |
| 参照 REF-S8-SPEC-01 | [公式文書](https://logging.apache.org/security.html) apache-log4j-security.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.847402+00:00 |
| 参照 REF-S8-SPEC-02 | [公式文書](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2021/44xxx/CVE-2021-44228.json) cve-2021-44228.json；Sprint 8固定参照資料；確認日 2027-01-01T04:48:22.332834+00:00 |
| 参照 REF-S8-SPEC-03 | [公式文書](https://www.first.org/cvss/v3.1/specification-document) cvss-v31.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:17.791831+00:00 |
| 参照 REF-S8-SPEC-04 | [公式文書](https://api.first.org/epss/) epss-api.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.253944+00:00 |
| 参照 REF-S8-SPEC-05 | [公式文書](https://raw.githubusercontent.com/openvex/spec/v0.2.0/OPENVEX-SPEC.md) openvex-v020.md；Sprint 8固定参照資料；確認日 2027-01-01T04:48:18.754408+00:00 |
| 参照 REF-S8-SPEC-06 | [公式文書](https://trivy.dev/docs/v0.77/guide/configuration/filtering/) trivy-filtering.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:21.109900+00:00 |
| 参照 REF-S8-SPEC-07 | [公式文書](https://trivy.dev/docs/v0.77/guide/supply-chain/vex/file/) trivy-vex.html；Sprint 8固定参照資料；確認日 2027-01-01T04:48:19.994455+00:00 |
| 参照 REF-S8-KEV | [公式文書](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) KEV掲載・非掲載の照合；2026.12.31；確認日 2027-01-01 |
| 実施Sprint | Sprint 8 |
| 候補Sprint | Sprint 8 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。固定条件による2回の正規化結果が完全一致。保護対象変更なし。 OBS-0068 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0068 / 新規実行 | 固定条件による2回の正規化結果が完全一致。保護対象変更なし。 限定合格。同一環境・固定入力・保存DB・保存外部データによる限定再現性。 | 合格 | 承認済み期待値と実測結果の比較 / 検証結果・保存証跡の登録のみ / 固定条件による2回の正規化結果が完全一致。保護対象変更なし。 | [summary.json](../../results/sprint8/S8-20270101T052318796768Z/summary.json)；[pass-1/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-1/normalized.json)；[pass-2/normalized.json](../../results/sprint8/S8-20270101T052318796768Z/pass-2/normalized.json)；[inputs/expected.json](../../results/sprint8/S8-20270101T052318796768Z/inputs/expected.json)；[execution-approval.json](../../results/sprint8/S8-20270101T052318796768Z/execution-approval.json)；[sha256sums.txt](../../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)；[freeze.json](../../results/sprint8/S8-20270101T052318796768Z/freeze.json)；[run_sprint8.py](../../results/sprint8/S8-20270101T052318796768Z/run_sprint8.py)；[sprint8_policy.py](../../results/sprint8/S8-20270101T052318796768Z/sprint8_policy.py)；[commands.json](../../results/sprint8/S8-20270101T052318796768Z/commands.json) |

## TP-A-10-02-001：ツール導入・版確認 {#tp-a-10-02-001}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 環境・資材管理 / ツール導入・版確認 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 001 |
| 評価対象 | 検証基盤 |
| 検証方法（計画） | 保存証跡照合 |
| 期待値改訂 | 1 |
| 検証目的 | ツール導入・版確認の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 専用環境に承認済み固定版を導入する |
| 期待結果 | 導入版・配布元・ハッシュ・依存関係・終了コードが確認できる |
| 公式仕様との差異 | 専用環境へ固定版を導入。CLI起動、配布元、SHA-256、Python依存関係を確認。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。専用環境へ固定版を導入。CLI起動、配布元、SHA-256、Python依存関係を確認。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。専用環境へ固定版を導入。CLI起動、配布元、SHA-256、Python依存関係を確認。 OBS-0069 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0069 / 新規実行 | 合格。専用環境へ固定版を導入。CLI起動、配布元、SHA-256、Python依存関係を確認。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 導入版・配布元・ハッシュ・依存関係・終了コードが確認できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-001.json) |

## TP-A-10-02-002：CLI機能確認 {#tp-a-10-02-002}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 環境・資材管理 / CLI機能確認 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 002 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | CLI機能確認の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 各CLIのhelpとversionを実行する |
| 期待結果 | 対応形式と実際の指定方法を確認し、非対応機能を区別できる |
| 公式仕様との差異 | 4種類のCLIのversion/help確認に成功。対応オプションを実機確認。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。4種類のCLIのversion/help確認に成功。対応オプションを実機確認。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。4種類のCLIのversion/help確認に成功。対応オプションを実機確認。 OBS-0070 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0070 / 新規実行 | 合格。4種類のCLIのversion/help確認に成功。対応オプションを実機確認。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 対応形式と実際の指定方法を確認し、非対応機能を区別できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-002.json) |

## TP-A-10-02-003：モデル取得 {#tp-a-10-02-003}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 環境・資材管理 / モデル取得 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 003 |
| 評価対象 | 検証基盤 |
| 検証方法（計画） | 保存証跡照合 |
| 期待値改訂 | 1 |
| 検証目的 | モデル取得の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 固定revisionから対象2モデルを取得する |
| 期待結果 | 対象ファイル名・取得元・revision・サイズが一致する |
| 公式仕様との差異 | 固定Revisionの2モデルと関連資材19件を取得。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。固定Revisionの2モデルと関連資材19件を取得。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。固定Revisionの2モデルと関連資材19件を取得。 OBS-0071 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0071 / 新規実行 | 合格。固定Revisionの2モデルと関連資材19件を取得。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 対象ファイル名・取得元・revision・サイズが一致する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-003.json) |

## TP-A-10-02-004：ファイル完全性 {#tp-a-10-02-004}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 環境・資材管理 / ファイル完全性 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 004 |
| 評価対象 | 検証基盤 |
| 検証方法（計画） | 保存証跡照合 |
| 期待値改訂 | 1 |
| 検証目的 | ファイル完全性の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 取得済み2モデルのSHA-256を計算する |
| 期待結果 | 配布元が提示したサイズとSHA-256が2件とも一致する |
| 公式仕様との差異 | 両モデルのファイルサイズとSHA-256が配布元の値に一致。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。両モデルのファイルサイズとSHA-256が配布元の値に一致。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。両モデルのファイルサイズとSHA-256が配布元の値に一致。 OBS-0072 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0072 / 新規実行 | 合格。両モデルのファイルサイズとSHA-256が配布元の値に一致。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 配布元が提示したサイズとSHA-256が2件とも一致する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-004.json) |

## TP-A-10-02-005：破損ファイル拒否 {#tp-a-10-02-005}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 環境・資材管理 / 破損ファイル拒否 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 005 |
| 評価対象 | 検証基盤 |
| 検証方法（計画） | 保存証跡照合 |
| 期待値改訂 | 1 |
| 検証目的 | 破損ファイル拒否の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 別コピーを変更して完全性検査を実行する |
| 期待結果 | 不一致を検出し正常資材として後続処理へ渡さない |
| 公式仕様との差異 | 正常ファイルは終了0、改変ファイルは終了1。SHA-256による受入拒否を確認。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。正常ファイルは終了0、改変ファイルは終了1。SHA-256による受入拒否を確認。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。正常ファイルは終了0、改変ファイルは終了1。SHA-256による受入拒否を確認。 OBS-0073 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0073 / 新規実行 | 合格。正常ファイルは終了0、改変ファイルは終了1。SHA-256による受入拒否を確認。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 不一致を検出し正常資材として後続処理へ渡さない | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-005.json) |

## TP-A-10-02-006：Safetensors AIBOM生成 {#tp-a-10-02-006}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / AIBOM生成・標準適合 / Safetensors AIBOM生成 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 006 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | Safetensors AIBOM生成の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 固定Safetensors入力からAIBOM生成を試行する |
| 期待結果 | 生成有無とCLI終了コードを確認し正常結果または非対応を証跡化する |
| 公式仕様との差異 | SafetensorsからCycloneDX 1.7を生成。モデル構成要素を確認。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。SafetensorsからCycloneDX 1.7を生成。モデル構成要素を確認。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。SafetensorsからCycloneDX 1.7を生成。モデル構成要素を確認。 OBS-0074 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0074 / 新規実行 | 合格。SafetensorsからCycloneDX 1.7を生成。モデル構成要素を確認。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 生成有無とCLI終了コードを確認し正常結果または非対応を証跡化する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-006.json) |

## TP-A-10-02-007：GGUF AIBOM生成 {#tp-a-10-02-007}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / AIBOM生成・標準適合 / GGUF AIBOM生成 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 007 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | GGUF AIBOM生成の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 固定GGUF入力からAIBOM生成を試行する |
| 期待結果 | 生成有無とCLI終了コードを確認し正常結果または非対応を証跡化する |
| 公式仕様との差異 | GGUFからCycloneDX 1.7を生成。モデル構成要素を確認。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。GGUFからCycloneDX 1.7を生成。モデル構成要素を確認。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。GGUFからCycloneDX 1.7を生成。モデル構成要素を確認。 OBS-0075 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0075 / 新規実行 | 合格。GGUFからCycloneDX 1.7を生成。モデル構成要素を確認。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 生成有無とCLI終了コードを確認し正常結果または非対応を証跡化する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-007.json) |

## TP-A-10-02-008：CycloneDX正常系 {#tp-a-10-02-008}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / AIBOM生成・標準適合 / CycloneDX正常系 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 008 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | CycloneDX正常系の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 生成AIBOMを固定公式Schemaと独立検証器で検査する |
| 期待結果 | 正常対照と対象AIBOMがSchema検査に合格する |
| 公式仕様との差異 | 固定公式Schemaによる正常系検証成功。厳密format検査は未実施。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。固定公式Schemaによる正常系検証成功。厳密format検査は未実施。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-JSONSCHEMA | [公式文書](https://pypi.org/project/jsonschema/4.26.0/) JSON Schema検証器の導入候補；4.26.0；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-PYSHACL | [公式文書](https://pypi.org/project/pyshacl/0.40.2/) SHACL検証器の導入候補；0.40.2；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。固定公式Schemaによる正常系検証成功。厳密format検査は未実施。 OBS-0076 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0076 / 新規実行 | 限定合格。固定公式Schemaによる正常系検証成功。厳密format検査は未実施。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 正常対照と対象AIBOMがSchema検査に合格する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-008.json) |

## TP-A-10-02-009：CycloneDX異常系 {#tp-a-10-02-009}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / AIBOM生成・標準適合 / CycloneDX異常系 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 009 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | CycloneDX異常系の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 必須項目欠落と不正型を含む対照を検査する |
| 期待結果 | 事前定義した負例をすべて拒否する |
| 公式仕様との差異 | 必須属性欠落と型不正をSchemaで拒否。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。必須属性欠落と型不正をSchemaで拒否。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-JSONSCHEMA | [公式文書](https://pypi.org/project/jsonschema/4.26.0/) JSON Schema検証器の導入候補；4.26.0；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-PYSHACL | [公式文書](https://pypi.org/project/pyshacl/0.40.2/) SHACL検証器の導入候補；0.40.2；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。必須属性欠落と型不正をSchemaで拒否。 OBS-0077 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0077 / 新規実行 | 合格。必須属性欠落と型不正をSchemaで拒否。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 事前定義した負例をすべて拒否する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-009.json) |

## TP-A-10-02-010：SPDX 3.0.1生成 {#tp-a-10-02-010}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / AIBOM生成・標準適合 / SPDX 3.0.1生成 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 010 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | SPDX 3.0.1生成の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | AIプロファイルを含むSPDX生成経路を試行する |
| 期待結果 | 対象版のAIBOM生成と識別情報を確認する |
| 公式仕様との差異 | SPDX 3.0.1 JSON-LDを生成。AI専用型ではなくSoftware Package中心の表現。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。SPDX 3.0.1 JSON-LDを生成。AI専用型ではなくSoftware Package中心の表現。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-JSONSCHEMA | [公式文書](https://pypi.org/project/jsonschema/4.26.0/) JSON Schema検証器の導入候補；4.26.0；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-PYSHACL | [公式文書](https://pypi.org/project/pyshacl/0.40.2/) SHACL検証器の導入候補；0.40.2；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。SPDX 3.0.1 JSON-LDを生成。AI専用型ではなくSoftware Package中心の表現。 OBS-0078 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0078 / 新規実行 | 限定合格。SPDX 3.0.1 JSON-LDを生成。AI専用型ではなくSoftware Package中心の表現。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 対象版のAIBOM生成と識別情報を確認する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-010.json) |

## TP-A-10-02-011：SPDX正常系 {#tp-a-10-02-011}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / AIBOM生成・標準適合 / SPDX正常系 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 011 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | SPDX正常系の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 固定公式Schema・SHACLによる独立検証を行う |
| 期待結果 | 正常対照と対象文書が各検証範囲で合格する |
| 公式仕様との差異 | 公式SHACLによる6生成物の検証成功。独立JSON Schema検証は未実施。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。公式SHACLによる6生成物の検証成功。独立JSON Schema検証は未実施。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-JSONSCHEMA | [公式文書](https://pypi.org/project/jsonschema/4.26.0/) JSON Schema検証器の導入候補；4.26.0；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-PYSHACL | [公式文書](https://pypi.org/project/pyshacl/0.40.2/) SHACL検証器の導入候補；0.40.2；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。公式SHACLによる6生成物の検証成功。独立JSON Schema検証は未実施。 OBS-0079 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0079 / 新規実行 | 限定合格。公式SHACLによる6生成物の検証成功。独立JSON Schema検証は未実施。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 正常対照と対象文書が各検証範囲で合格する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-011.json) |

## TP-A-10-02-012：SPDX異常系 {#tp-a-10-02-012}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / AIBOM生成・標準適合 / SPDX異常系 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 012 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | SPDX異常系の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 必須情報欠落や制約違反の対照を検査する |
| 期待結果 | 事前定義したSchema・SHACL負例を拒否する |
| 公式仕様との差異 | SHACL正常系・異常系の判定成功。独立JSON Schema負例検証は未実施。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。SHACL正常系・異常系の判定成功。独立JSON Schema負例検証は未実施。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-JSONSCHEMA | [公式文書](https://pypi.org/project/jsonschema/4.26.0/) JSON Schema検証器の導入候補；4.26.0；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-PYSHACL | [公式文書](https://pypi.org/project/pyshacl/0.40.2/) SHACL検証器の導入候補；0.40.2；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。SHACL正常系・異常系の判定成功。独立JSON Schema負例検証は未実施。 OBS-0080 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0080 / 新規実行 | 限定合格。SHACL正常系・異常系の判定成功。独立JSON Schema負例検証は未実施。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 事前定義したSchema・SHACL負例を拒否する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-012.json) |

## TP-A-10-02-013：モデル識別情報 {#tp-a-10-02-013}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / モデル情報・識別 / モデル識別情報 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 013 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | モデル識別情報の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | モデル名・配布元・revision・ファイルを照合する |
| 期待結果 | 固定入力の既知識別情報と一致する |
| 公式仕様との差異 | 正式Repository識別情報とRevisionが不足。生成物単体ではモデルの正式識別が不十分。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 不合格。正式Repository識別情報とRevisionが不足。生成物単体ではモデルの正式識別が不十分。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 不合格 |
| 判定根拠・選択履歴 | 不合格。正式Repository識別情報とRevisionが不足。生成物単体ではモデルの正式識別が不十分。 OBS-0081 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0081 / 新規実行 | 不合格。正式Repository識別情報とRevisionが不足。生成物単体ではモデルの正式識別が不十分。 | 不合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 固定入力の既知識別情報と一致する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-013.json) |

## TP-A-10-02-014：モデル内部構造 {#tp-a-10-02-014}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / モデル情報・識別 / モデル内部構造 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 014 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | モデル内部構造の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | SafetensorsヘッダーとGGUF情報を独立解析する |
| 期待結果 | 取得可能なテンソル名・shape・型などが独立正解と一致する |
| 公式仕様との差異 | 独立内部解析でアーキテクチャ・テンソル情報を確認。生成物単体での全内部情報取得ではない。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。独立内部解析でアーキテクチャ・テンソル情報を確認。生成物単体での全内部情報取得ではない。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。独立内部解析でアーキテクチャ・テンソル情報を確認。生成物単体での全内部情報取得ではない。 OBS-0082 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0082 / 新規実行 | 合格。独立内部解析でアーキテクチャ・テンソル情報を確認。生成物単体での全内部情報取得ではない。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 取得可能なテンソル名・shape・型などが独立正解と一致する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-014.json) |

## TP-A-10-02-015：パラメータ数 {#tp-a-10-02-015}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / モデル情報・識別 / パラメータ数 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 015 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | パラメータ数の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | shape等から定義済み計算法で算出し台帳と比較する |
| 期待結果 | 同一計数定義の独立算出値と一致する |
| 公式仕様との差異 | 独立解析では格納テンソル要素数を算出可能。AIBOMへのパラメータ数自動取得は不足。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 不合格。独立解析では格納テンソル要素数を算出可能。AIBOMへのパラメータ数自動取得は不足。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 不合格 |
| 判定根拠・選択履歴 | 不合格。独立解析では格納テンソル要素数を算出可能。AIBOMへのパラメータ数自動取得は不足。 OBS-0083 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0083 / 新規実行 | 不合格。独立解析では格納テンソル要素数を算出可能。AIBOMへのパラメータ数自動取得は不足。 | 不合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 同一計数定義の独立算出値と一致する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-015.json) |

## TP-A-10-02-016：量子化情報 {#tp-a-10-02-016}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / モデル情報・識別 / 量子化情報 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 016 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 量子化情報の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | GGUFの格納型・量子化メタデータを確認する |
| 期待結果 | ファイル名だけでなく実データを根拠に記録できる |
| 公式仕様との差異 | GGUF内部file_type=15、MOSTLY_Q4_K_M、量子化版2を確認。生成物の取得は部分的。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。GGUF内部file_type=15、MOSTLY_Q4_K_M、量子化版2を確認。生成物の取得は部分的。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。GGUF内部file_type=15、MOSTLY_Q4_K_M、量子化版2を確認。生成物の取得は部分的。 OBS-0084 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0084 / 新規実行 | 合格。GGUF内部file_type=15、MOSTLY_Q4_K_M、量子化版2を確認。生成物の取得は部分的。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / ファイル名だけでなく実データを根拠に記録できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-016.json) |

## TP-A-10-02-017：欠落情報管理 {#tp-a-10-02-017}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / モデル情報・識別 / 欠落情報管理 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 017 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 欠落情報管理の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 情報が取得不能な入力・文書を比較する |
| 期待結果 | unknownと対象外を区別し根拠なく既知値を生成しない |
| 公式仕様との差異 | 不明情報の明示的な状態管理が不足。全項目の捏造防止を保証できない。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 不合格。不明情報の明示的な状態管理が不足。全項目の捏造防止を保証できない。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 不合格 |
| 判定根拠・選択履歴 | 不合格。不明情報の明示的な状態管理が不足。全項目の捏造防止を保証できない。 OBS-0085 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0085 / 新規実行 | 不合格。不明情報の明示的な状態管理が不足。全項目の捏造防止を保証できない。 | 不合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / unknownと対象外を区別し根拠なく既知値を生成しない | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-017.json) |

## TP-A-10-02-018：同一内容・別ファイル名 {#tp-a-10-02-018}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / モデル情報・識別 / 同一内容・別ファイル名 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 018 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 同一内容・別ファイル名の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 同一ファイルを別名に複写し比較する |
| 期待結果 | SHA-256による同一内容の識別と別名を区別できる |
| 公式仕様との差異 | Q4_K_MとQ4_K_LのSHA-256・内容が一致。ファイル名は異なる。ファイル単位の識別評価。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。Q4_K_MとQ4_K_LのSHA-256・内容が一致。ファイル名は異なる。ファイル単位の識別評価。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。Q4_K_MとQ4_K_LのSHA-256・内容が一致。ファイル名は異なる。ファイル単位の識別評価。 OBS-0086 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0086 / 新規実行 | 合格。Q4_K_MとQ4_K_LのSHA-256・内容が一致。ファイル名は異なる。ファイル単位の識別評価。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / SHA-256による同一内容の識別と別名を区別できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-018.json) |

## TP-A-10-02-019：モデルライセンス {#tp-a-10-02-019}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 来歴・相互運用 / モデルライセンス |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 019 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | モデルライセンスの評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | モデルカードと配布元のライセンス声明を照合する |
| 期待結果 | 両モデルの申告ライセンスと出典を追跡できる |
| 公式仕様との差異 | 両モデルの申告Apache-2.0と配布元を確認。保存済み出典を併用。法的適合性は未評価。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。両モデルの申告Apache-2.0と配布元を確認。保存済み出典を併用。法的適合性は未評価。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。両モデルの申告Apache-2.0と配布元を確認。保存済み出典を併用。法的適合性は未評価。 OBS-0087 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0087 / 新規実行 | 合格。両モデルの申告Apache-2.0と配布元を確認。保存済み出典を併用。法的適合性は未評価。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 両モデルの申告ライセンスと出典を追跡できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-019.json) |

## TP-A-10-02-020：データセット情報 {#tp-a-10-02-020}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 来歴・相互運用 / データセット情報 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 020 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | データセット情報の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 配布元の記載とAIBOMを比較する |
| 期待結果 | 記載有無・出典・不明項目を区別できる |
| 公式仕様との差異 | モデルAの13データセットを確認。モデルBでは不明と未取得を明示的に区別できない。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 不合格。モデルAの13データセットを確認。モデルBでは不明と未取得を明示的に区別できない。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 不合格 |
| 判定根拠・選択履歴 | 不合格。モデルAの13データセットを確認。モデルBでは不明と未取得を明示的に区別できない。 OBS-0088 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0088 / 新規実行 | 不合格。モデルAの13データセットを確認。モデルBでは不明と未取得を明示的に区別できない。 | 不合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 記載有無・出典・不明項目を区別できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-020.json) |

## TP-A-10-02-021：モデル来歴 {#tp-a-10-02-021}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 来歴・相互運用 / モデル来歴 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 021 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | モデル来歴の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 変換元と派生モデルの関係を記録する |
| 期待結果 | 固定revisionと由来の申告根拠を追跡できる |
| 公式仕様との差異 | GGUFの直接元モデルを確認。変換元の厳密なRevisionは未確認。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。GGUFの直接元モデルを確認。変換元の厳密なRevisionは未確認。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。GGUFの直接元モデルを確認。変換元の厳密なRevisionは未確認。 OBS-0089 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0089 / 新規実行 | 限定合格。GGUFの直接元モデルを確認。変換元の厳密なRevisionは未確認。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 固定revisionと由来の申告根拠を追跡できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-021.json) |

## TP-A-10-02-022：CycloneDXからSPDXへの変換 {#tp-a-10-02-022}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 来歴・相互運用 / CycloneDXからSPDXへの変換 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 022 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | CycloneDXからSPDXへの変換の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 固定入力で変換機能を実行する |
| 期待結果 | 変換の成否・出力版・検証結果を証跡化し適合出力を確認する |
| 公式仕様との差異 | CycloneDXからSPDXへの通常・厳格変換成功。AI専用型とModel Cardの保持に制約。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。CycloneDXからSPDXへの通常・厳格変換成功。AI専用型とModel Cardの保持に制約。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-JSONSCHEMA | [公式文書](https://pypi.org/project/jsonschema/4.26.0/) JSON Schema検証器の導入候補；4.26.0；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-PYSHACL | [公式文書](https://pypi.org/project/pyshacl/0.40.2/) SHACL検証器の導入候補；0.40.2；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。CycloneDXからSPDXへの通常・厳格変換成功。AI専用型とModel Cardの保持に制約。 OBS-0090 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0090 / 新規実行 | 限定合格。CycloneDXからSPDXへの通常・厳格変換成功。AI専用型とModel Cardの保持に制約。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 変換の成否・出力版・検証結果を証跡化し適合出力を確認する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-022.json) |

## TP-A-10-02-023：変換時の情報保持 {#tp-a-10-02-023}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 来歴・相互運用 / 変換時の情報保持 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 023 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 変換時の情報保持の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 変換前後で対応付け可能な情報を比較する |
| 期待結果 | 対応済み情報の保持と欠落を定量化し記録できる |
| 公式仕様との差異 | 101比較項目中60完全保持、38部分保持、3未解決。欠落・保持状況を定量化。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。101比較項目中60完全保持、38部分保持、3未解決。欠落・保持状況を定量化。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。101比較項目中60完全保持、38部分保持、3未解決。欠落・保持状況を定量化。 OBS-0091 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0091 / 新規実行 | 合格。101比較項目中60完全保持、38部分保持、3未解決。欠落・保持状況を定量化。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 対応済み情報の保持と欠落を定量化し記録できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-023.json) |

## TP-A-10-02-024：SBOMとAIBOMの統合 {#tp-a-10-02-024}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 来歴・相互運用 / SBOMとAIBOMの統合 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 024 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | SBOMとAIBOMの統合の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 既存SBOMと固定AIBOMの関係を定義し照合する |
| 期待結果 | ソフトウェアとモデルの関連が明示され未定義参照がない |
| 公式仕様との差異 | 自作ソフトウェア構成とモデルの統合成功。参照整合性を確認。自動・本番統合は未検証。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。自作ソフトウェア構成とモデルの統合成功。参照整合性を確認。自動・本番統合は未検証。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。自作ソフトウェア構成とモデルの統合成功。参照整合性を確認。自動・本番統合は未検証。 OBS-0092 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0092 / 新規実行 | 限定合格。自作ソフトウェア構成とモデルの統合成功。参照整合性を確認。自動・本番統合は未検証。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / ソフトウェアとモデルの関連が明示され未定義参照がない | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-024.json) |

## TP-A-10-02-025：論理ネットワーク隔離 {#tp-a-10-02-025}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 運用・再現性 / 論理ネットワーク隔離 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 025 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 論理ネットワーク隔離の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 専用ネットワーク名前空間で経路と通信を確認する |
| 期待結果 | DNS・直接IP通信の失敗と隔離条件を証跡化する |
| 公式仕様との差異 | ネットワーク名前空間で8/8確認成功。DNS・直接IPv4/IPv6通信を遮断。物理遮断は対象外。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。ネットワーク名前空間で8/8確認成功。DNS・直接IPv4/IPv6通信を遮断。物理遮断は対象外。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。ネットワーク名前空間で8/8確認成功。DNS・直接IPv4/IPv6通信を遮断。物理遮断は対象外。 OBS-0093 |
| 関連計画 | TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0093 / 新規実行 | 合格。ネットワーク名前空間で8/8確認成功。DNS・直接IPv4/IPv6通信を遮断。物理遮断は対象外。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / DNS・直接IP通信の失敗と隔離条件を証跡化する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-025.json) |

## TP-A-10-02-026：オフラインAIBOM生成 {#tp-a-10-02-026}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 運用・再現性 / オフラインAIBOM生成 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 026 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | オフラインAIBOM生成の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 固定ローカル資材だけで生成する |
| 期待結果 | 外部通信なしで対象形式の生成が成功する |
| 公式仕様との差異 | 論理遮断環境で固定3入力のAIBOM生成成功。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。論理遮断環境で固定3入力のAIBOM生成成功。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。論理遮断環境で固定3入力のAIBOM生成成功。 OBS-0094 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0094 / 新規実行 | 合格。論理遮断環境で固定3入力のAIBOM生成成功。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 外部通信なしで対象形式の生成が成功する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-026.json) |

## TP-A-10-02-027：オフライン形式検証 {#tp-a-10-02-027}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 運用・再現性 / オフライン形式検証 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 027 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | オフライン形式検証の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL、REF-S9-JSONSCHEMA、REF-S9-PYSHACL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 固定Schemaと参照閉包で検証する |
| 期待結果 | 外部通信なしで正常対照・異常対照を正しく判定する |
| 公式仕様との差異 | 論理遮断環境でCDX・SHACL正常系と異常系9/9確認成功。検証範囲は固定仕様。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。論理遮断環境でCDX・SHACL正常系と異常系9/9確認成功。検証範囲は固定仕様。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-JSONSCHEMA | [公式文書](https://pypi.org/project/jsonschema/4.26.0/) JSON Schema検証器の導入候補；4.26.0；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-PYSHACL | [公式文書](https://pypi.org/project/pyshacl/0.40.2/) SHACL検証器の導入候補；0.40.2；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。論理遮断環境でCDX・SHACL正常系と異常系9/9確認成功。検証範囲は固定仕様。 OBS-0095 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0095 / 新規実行 | 合格。論理遮断環境でCDX・SHACL正常系と異常系9/9確認成功。検証範囲は固定仕様。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 外部通信なしで正常対照・異常対照を正しく判定する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-027.json) |

## TP-A-10-02-028：再現性 {#tp-a-10-02-028}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 運用・再現性 / 再現性 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 028 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | 再現性の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 固定入力・版・設定で2回生成し正規化比較する |
| 期待結果 | 承認済み比較対象の結果が2回完全一致する |
| 公式仕様との差異 | 承認済み正規化後488/488属性値一致。構成・依存関係変更検出6/6成功。CycloneDXの固定条件に限定。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 合格。承認済み正規化後488/488属性値一致。構成・依存関係変更検出6/6成功。CycloneDXの固定条件に限定。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 合格。承認済み正規化後488/488属性値一致。構成・依存関係変更検出6/6成功。CycloneDXの固定条件に限定。 OBS-0096 |
| 関連計画 |  |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0096 / 新規実行 | 合格。承認済み正規化後488/488属性値一致。構成・依存関係変更検出6/6成功。CycloneDXの固定条件に限定。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 承認済み比較対象の結果が2回完全一致する | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-028.json) |

## TP-A-10-02-029：AI品質評価情報 {#tp-a-10-02-029}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 運用・再現性 / AI品質評価情報 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 029 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | AI品質評価情報の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | モデルカード等の評価指標・評価条件・出典を整理する |
| 期待結果 | 記載済み評価値と未確認情報を区別し追跡できる |
| 公式仕様との差異 | 配布元の品質評価14指標を出典付きで管理。量子化モデルへの誤帰属を拒否。品質そのものの実測は対象外。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。配布元の品質評価14指標を出典付きで管理。量子化モデルへの誤帰属を拒否。品質そのものの実測は対象外。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。配布元の品質評価14指標を出典付きで管理。量子化モデルへの誤帰属を拒否。品質そのものの実測は対象外。 OBS-0097 |
| 関連計画 | TP-B |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0097 / 新規実行 | 限定合格。配布元の品質評価14指標を出典付きで管理。量子化モデルへの誤帰属を拒否。品質そのものの実測は対象外。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 記載済み評価値と未確認情報を区別し追跡できる | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-029.json) |

## TP-A-10-02-030：AIセキュリティ評価情報 {#tp-a-10-02-030}

| 管理項目 | 内容 |
| --- | --- |
| 機能分類 | A-08 AIBOM・AI資産管理 / 運用・再現性 / AIセキュリティ評価情報 |
| 計画・分類（ID発行時の分類） | TP-A / 10 新規設計の研究課題 / 02 AIBOM詳細評価 / 030 |
| 評価対象 | 対象技術 |
| 検証方法（計画） | 実機・設計評価 |
| 期待値改訂 | 1 |
| 検証目的 | AIセキュリティ評価情報の評価 |
| 公式文書・該当箇所・対象版 | REF-S9-CDXGEN、REF-S9-CDX、REF-S9-SPDX、REF-S9-MINILM、REF-S9-GGUF、REF-S9-BASEMODEL |
| 期待値の根拠 | 研究責任者承認済みSprint 9計画 |
| 前提条件・入力 | 固定入力・対象版・独立正解・正式実行承認。 |
| 実行手順 | 既存評価報告とリスク関連情報の記載を確認する |
| 期待結果 | 確認済み情報と未評価情報を区別し安全性を断定しない |
| 公式仕様との差異 | 自作評価情報でセキュリティ評価状態を管理。実際の攻撃耐性・安全性は未評価。 |
| 利用可否・制約 | 業務適用総合評価待ち |
| 備考・技術Tips | 限定合格。自作評価情報でセキュリティ評価状態を管理。実際の攻撃耐性・安全性は未評価。<br>2027-01-02 研究責任者・研究オーナーがSprint 9最終判定（合格17件、限定合格9件、不合格4件）および正式登録を承認。 |
| 参照 REF-S9-CDXGEN | [公式文書](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.1) 導入候補・CLI。実機能力は未検証；v13.12.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-CDX | [公式文書](https://cyclonedx.org/docs/1.7/json/) AI/ML-BOM・モデルカード・構成要素。Schema固定前；CycloneDX 1.7；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-SPDX | [公式文書](https://spdx.github.io/spdx-spec/v3.0.1/) AI・Dataset・Softwareプロファイル。正式検証前；SPDX 3.0.1；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-MINILM | [公式文書](https://huggingface.co/api/models/sentence-transformers/paraphrase-MiniLM-L3-v2?blobs=true) モデル配布元のAPI応答。重み取得前；4ca70771034acceecb2e72475f72050fcdde4ddc；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-GGUF | [公式文書](https://huggingface.co/api/models/bartowski/SmolLM2-135M-Instruct-GGUF?blobs=true) GGUF配布元のAPI応答。重み取得前；09816acd5d99df7be770d85ea30822623dab342c；確認日 2027-01-02（事前調査・正式検証前） |
| 参照 REF-S9-BASEMODEL | [公式文書](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct?blobs=true) 変換元モデルのAPI応答。来歴の申告情報；12fd25f77366fa6b3b4b768ec3050bf629380bac；確認日 2027-01-02（事前調査・正式検証前） |
| 実施Sprint | Sprint 9 |
| 候補Sprint | Sprint 9 |
| 最終判定 | 合格 |
| 判定根拠・選択履歴 | 限定合格。自作評価情報でセキュリティ評価状態を管理。実際の攻撃耐性・安全性は未評価。 OBS-0098 |
| 関連計画 | TP-B、TP-D |

| 履歴ID・旧ID | 実機結果 | 判定 | 原因・変更・成功条件 | 証跡 |
| --- | --- | --- | --- | --- |
| OBS-0098 / 新規実行 | 限定合格。自作評価情報でセキュリティ評価状態を管理。実際の攻撃耐性・安全性は未評価。 | 合格 | 承認済み期待値と実機証跡の比較 / 正式評価結果の登録のみ / 確認済み情報と未評価情報を区別し安全性を断定しない | [正式評価証跡](../../results/sprint9/S9-REG-20270102T074148949380Z/TP-A-10-02-030.json) |

