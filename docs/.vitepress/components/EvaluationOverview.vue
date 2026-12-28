<script setup>
import { withBase } from 'vitepress'
import data from './evaluation-data.json'
const planUrl = id => withBase('/docs/testing/plan-' + id.slice(-1).toLowerCase() + '.html')
</script>
<template>
  <section class="evaluation overview" aria-label="現在の総合評価">
    <div class="evaluation-lead"><strong><span data-count="total">{{ data.counts.total }}</span>項目：<span v-for="status in ['合格','不合格','未検証','対象外']" :key="status">{{ status }} <span :data-count="status">{{ data.counts[status] }}</span>　</span></strong><p>計画全体・Achernarの完了を意味しません。設計レビュー待ち／新規PoC・Sprint 2は未実施です。</p></div>
    <p class="evaluation-actions"><a :href="withBase('/downloads/achernar-tests.xlsx')" download>最新版Excelをダウンロード</a><a :href="withBase('/docs/testing/issues.html')">全課題・Tips</a></p>
    <p>計画を選ぶと、期待結果・実機結果・判定・利用制約を同じ画面で確認できます。</p>
    <div class="evaluation-scroll" tabindex="0" role="region" aria-label="計画別の現在評価">
      <table><thead><tr><th>テスト計画</th><th>何を検証するか</th><th>合格 / 不合格 / 未検証 / 対象外</th><th>結論・残課題</th></tr></thead><tbody>
        <tr v-for="p in data.plans" :key="p.id"><td><a :href="planUrl(p.id)" :data-plan="p.id">計画{{ p.id.slice(-1) }}</a><br>{{ p.title }}</td><td>{{ p.scope }}</td><td>{{ data.summary.find(s=>s[0]===p.id).slice(3,7).join(' / ') }}</td><td>{{ p.result_summary }}<br>{{ p.limitations }}</td></tr>
      </tbody></table>
    </div>
    <details><summary>Achernar（v0.1）の完了条件</summary><ul><li v-for="g in data.gates" :key="g.id">{{ g.title }} — {{ g.decision }}</li></ul></details>
    <details><summary>評価の読み方・計画の詳細・過去記録</summary><p>主管計画の一意な項目IDで集計します。DB初回失敗と再試行成功は履歴2件・現在評価1件です。旧{{ data.migration.old }}項目は{{ data.migration.migrated }}評価目的へ移行し、将来課題{{ data.migration.added }}件を追加しています。</p><p>技術評価は計画単位、Sprintは時間軸の活動管理です。公式本文未確認・未実行の項目は合格扱いしません。</p><ul><li><a :href="withBase('/docs/testing/plans.html')">研究課題・評価軸・完了条件</a></li><li><a :href="withBase('/docs/testing/migration.html')">旧IDとの対応</a></li><li><a :href="withBase('/docs/testing/sprints.html')">Sprintとの対応</a></li><li><a :href="withBase('/docs/guide/test-management.html')">管理方式・DRIVE</a></li></ul><p class="evaluation-meta">共通データ SHA-256: {{ data.source_sha256 }}</p></details>
  </section>
</template>
