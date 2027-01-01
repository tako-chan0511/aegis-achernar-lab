# Project AEGIS — Sprint 8 検証計画

- 状態：計画レビュー待ち
- 正式実行：未承認

## Sprint Goal

CVE・CVSS・EPSS・KEV・VEXを統合し、固定条件で脆弱性対応優先度を証跡に基づいて判断できる。

## 対象項目

### TP-A-03-03-001：EPSS取得・CVE照合

固定25 CVEのEPSS値・percentile・日付を照合する。

### TP-A-03-03-002：KEV掲載・非掲載照合

固定25 CVEで掲載1件・非掲載24件を確認する。

### TP-A-03-03-003：KEV掲載CVEの実機検出

自作静的SBOMのlog4j-core 2.14.1からCVE-2021-44228を検出する。

### TP-A-10-01-001：VEX適用と根拠

VEX適用前後の対象CVEと抑制根拠を比較し、期限管理と関連付ける。

### TP-A-10-01-003：VEXステータス別動作

not_affected・affected・under_investigation・fixedの挙動と利用条件を確認する。

### TP-A-10-01-004：VEX異常系・期限管理

CVE・製品・版不一致、期限切れ、不正JSONを安全側に処理する。

### TP-A-03-04-001：統合対応優先度判定

CVE・CVSS v3.1・EPSS・KEV・VEXを関連付け、固定14条件と照合する。

### TP-A-03-04-002：統合判定の再現性

固定入力・保存DB・保存データ・判定規則で2回の正規化結果が一致する。

## 固定期待値

`samples/sprint8/expected.json`

VEX 10条件・統合優先度14条件。
EPSS 25 CVE、KEV掲載1件・非掲載24件。

既存の最終評価と観測履歴は保持する。

## STEP 3-9 所有者承認

受入条件承認済み。VEX Revision 2採用。正式実行は未許可。
