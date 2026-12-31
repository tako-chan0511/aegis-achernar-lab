# Project AEGIS / Achernar Sprint 7

## 管理情報

- 計画日：2026-12-31
- 状態：所有者承認済み
- 対象計画：TP-A
- 関連課題：ISS-06
- 期待値Revision：1（変更なし）

## Sprint Goal

固定条件下でTrivyの処理時間・スループット・
CPU使用量・メモリ使用量を測定し、
業務適用判断のための基礎データを取得する。

## 対象テスト項目

### TP-A-06-02-001

処理時間・スループット

期待値：
比較条件・分母・ばらつきと測定値が記録される。

### TP-A-06-02-002

CPU・メモリ使用量

期待値：
実行処理に対応した資源測定値と再現条件を記録できる。

## 測定条件

- Trivy：0.77.0
- 実行環境：WSL2 Ubuntu
- 論理CPU：8
- 入力：既存Python検証資材
- DB：保存済み脆弱性DB
- DB取得・更新：実施しない
- Trivy並列度：SBOM生成は1、脆弱性照合は既定動作
- 条件変更理由：Trivy 0.77.0のsbomコマンドは--parallel非対応（初回実行証跡で確認）
- 実行方式：逐次実行
- ウォームアップ：1回
- 正式測定：5回
- 経過時間：Python perf_counter_ns
- CPU・最大RSS：GNU time
- GPU：対象外
- 性能受入閾値：未設定

## 測定手順

1. 環境情報・背景負荷・保護対象ハッシュ取得
2. SBOM生成・脆弱性照合のウォームアップ
3. SBOM生成・脆弱性照合を5回反復
4. 各処理の終了コード・測定値・出力保存
5. 処理対象部品数とスループットの算出
6. 最小・最大・平均・中央値・標準偏差の算出
7. 保護対象ハッシュの実行前後比較
8. 証跡チェックサム作成
9. 所有者による結果レビュー・正式判定

## 保護対象

- scripts/run_sprint1.py
- samples/python/requirements.txt
- management/poc/achernar.json
- .cache/trivy/db/trivy.db
- .cache/trivy/db/metadata.json

## 成果物

- scripts/run_sprint7.py
- results/sprint7/<run_id>/environment.json
- results/sprint7/<run_id>/conditions.json
- results/sprint7/<run_id>/commands.json
- results/sprint7/<run_id>/measurements.csv
- results/sprint7/<run_id>/summary.json
- results/sprint7/<run_id>/RESULT.md
- results/sprint7/<run_id>/sha256sums.txt
- 各回のSBOM・脆弱性照合結果・測定ログ

## 評価上の制約

- 性能要求への適合判定は対象外
- 大規模入力・スケーラビリティは未検証
- 厳密なコールドキャッシュ性能は対象外
- プロセスツリー全体の同時ピークメモリは対象外
- DB取得・更新性能は対象外
- WSL2環境の背景負荷による影響は残る
- ISS-06は測定結果に基づき限定解決を判断する

## 変更制約

- 既存CLIを変更しない
- 既存期待値・観測履歴を変更しない
- 追加ツールを導入しない
- DBを更新しない
- Codexを使用しない
- 正式判定は測定結果レビュー後に行う
