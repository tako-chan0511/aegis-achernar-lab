<script setup>
import { withBase } from 'vitepress'
import data from './evaluation-data.json'
const planUrl = id => withBase('/docs/testing/plan-' + id.slice(-1).toLowerCase() + '.html')
</script>
<template>
  <section class="evaluation overview" aria-label="現在の総合評価">
    <div class="evaluation-lead"><strong><span data-count="total">{{ data.counts.total }}</span>項目：<span v-for="status in ['合格','不合格','未検証','対象外']" :key="status">{{ status }} <span :data-count="status">{{ data.counts[status] }}</span>　</span></strong><p>個別項目の判定です。Sprint Goalの評価と計画全体・Achernarの完了判断は別に管理します。</p></div>
    <p class="evaluation-actions"><a :href="withBase('/downloads/achernar-tests.xlsx')" download>最新版Excelをダウンロード</a><a :href="withBase('/docs/testing/issues.html')">全課題・Tips</a></p>
    <aside v-for="p in data.preparations" :key="p.sprint" class="evaluation-tip" :data-preparation="p.sprint"><b>{{ p.sprint }}：{{ p.status }}</b><p>{{ p.goal }}</p><p>既存{{ p.case_ids.length }}項目・{{ p.targets.length }}観点。{{ p.expectation_policy }}</p><p v-if="p.goal_assessment" data-sprint-goal><b>Sprint Goal：{{ p.goal_assessment.status }}</b>。{{ p.goal_assessment.reason }} 所有者判断：{{ p.goal_assessment.owner_decision }}</p><a :href="withBase('/docs/testing/plans.html#'+p.sprint.toLowerCase().replaceAll(' ','-')+'-preparation')">公式資料・手順・WSL2条件・完了条件</a><p v-if="p.report_link"><a :href="withBase(p.report_link.replace('../','/docs/').replace('.md','.html'))">実機結果・利用条件・DRIVE分析</a></p></aside>
    <p>計画を選ぶと、期待結果・実機結果・判定・利用制約を同じ画面で確認できます。</p>
    <div class="evaluation-scroll" tabindex="0" role="region" aria-label="計画別の現在評価">
      <table><thead><tr><th>テスト計画</th><th>何を検証するか</th><th>合格 / 不合格 / 未検証 / 対象外</th><th>結論・残課題</th></tr></thead><tbody>
        <tr v-for="p in data.plans" :key="p.id"><td><a :href="planUrl(p.id)" :data-plan="p.id">計画{{ p.id.slice(-1) }}</a><br>{{ p.title }}</td><td>{{ p.scope }}</td><td>{{ data.summary.find(s=>s[0]===p.id).slice(3,7).join(' / ') }}</td><td>{{ p.result_summary }}<br>{{ p.limitations }}</td></tr>
      </tbody></table>
    </div>
    <h2 id="evaluation-classification">評価対象・検証方法別の内訳</h2>
    <p>分類は計画上の検証方法です。実施済みかどうかは実機結果・判定・履歴で確認します。自作単体テストの合格は対象技術のCLI試験合格へ拡張しません。</p>
    <div class="evaluation-scroll" tabindex="0" role="region" aria-label="評価対象・検証方法別の集計">
      <table><thead><tr><th>評価区分</th><th>評価対象</th><th>検証方法（計画）</th><th>項目数</th><th v-for="s in ['合格','不合格','未検証','対象外']" :key="s">{{ s }}</th></tr></thead><tbody>
        <tr v-for="r in data.category_summary" :key="r.id" :data-category="r.id"><td data-category-value="title">{{ r.title }}</td><td data-category-value="evaluation_target">{{ r.evaluation_target }}</td><td data-category-value="verification_method">{{ r.verification_method }}</td><td data-category-value="total">{{ r.total }}</td><td v-for="s in ['合格','不合格','未検証','対象外']" :key="s" :data-category-value="s">{{ r[s] }}</td></tr>
      </tbody></table>
    </div>
    <details><summary>Achernar（v0.1）の完了条件・必須条件と補助証拠</summary><article v-for="g in data.gates" :key="g.id" :data-gate="g.id"><b>{{ g.id }} {{ g.title }}</b><dl><dt>必須条件対応ID</dt><dd data-gate-value="case_ids">{{ g.case_ids.join('、') }}</dd><template v-if="g.supporting_case_ids"><dt>補助証拠ID（必須条件に追加せず、重複集計しません）</dt><dd data-gate-value="supporting_case_ids">{{ g.supporting_case_ids.join('、') }}</dd></template><template v-if="g.scope_note"><dt>対応範囲</dt><dd data-gate-value="scope_note">{{ g.scope_note }}</dd></template><dt>判断</dt><dd data-gate-value="decision">{{ g.decision }}</dd></dl></article></details>
    <details><summary>評価の読み方・計画の詳細・過去記録</summary><p>主管計画の一意な項目IDで集計します。DB初回失敗と再試行成功は履歴2件・現在評価1件です。旧{{ data.migration.old }}項目は{{ data.migration.migrated }}評価目的へ移行し、将来課題{{ data.migration.added }}件を追加しています。</p><p>技術評価は計画単位、Sprintは時間軸の活動管理です。公式本文未確認・未実行の項目は合格扱いしません。</p><ul><li><a :href="withBase('/docs/testing/plans.html')">研究課題・評価軸・完了条件</a></li><li><a :href="withBase('/docs/testing/migration.html')">旧IDとの対応</a></li><li><a :href="withBase('/docs/testing/sprints.html')">Sprintとの対応</a></li><li><a :href="withBase('/docs/guide/test-management.html')">管理方式・DRIVE</a></li></ul><p class="evaluation-meta">共通データ SHA-256: {{ data.source_sha256 }}</p></details>
  </section>
</template>
