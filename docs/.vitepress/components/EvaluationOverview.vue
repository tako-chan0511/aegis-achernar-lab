<script setup>
import ManagementOutlook from './ManagementOutlook.vue'
import { withBase } from 'vitepress'
import data from './evaluation-data.json'
</script>
<template>
  <section class="evaluation overview" aria-label="現在の総合評価">
    <div class="evaluation-lead"><strong><span data-count="total">{{ data.counts.total }}</span>項目：<span v-for="status in ['合格','不合格','未検証','対象外']" :key="status">{{ status }} <span :data-count="status">{{ data.counts[status] }}</span>　</span></strong><p>個別項目の判定です。Sprint Goalの評価と計画全体・Achernarの完了判断は別に管理します。</p></div>
    <ManagementOutlook />
    <p class="evaluation-actions"><a :href="withBase('/downloads/achernar-tests.xlsx')" download>最新版Excelをダウンロード</a><a :href="withBase('/docs/testing/issues.html')">全課題・Tips</a></p>
    <details><summary>補助情報：評価対象・検証方法別の内訳</summary>
    <h2 id="evaluation-classification">評価対象・検証方法別の内訳</h2>
    <p>分類は計画上の検証方法です。実施済みかどうかは実機結果・判定・履歴で確認します。自作単体テストの合格は対象技術のCLI試験合格へ拡張しません。</p>
    <div class="evaluation-scroll" tabindex="0" role="region" aria-label="評価対象・検証方法別の集計">
      <table><thead><tr><th>評価区分</th><th>評価対象</th><th>検証方法（計画）</th><th>項目数</th><th v-for="s in ['合格','不合格','未検証','対象外']" :key="s">{{ s }}</th></tr></thead><tbody>
        <tr v-for="r in data.category_summary" :key="r.id" :data-category="r.id"><td data-category-value="title">{{ r.title }}</td><td data-category-value="evaluation_target">{{ r.evaluation_target }}</td><td data-category-value="verification_method">{{ r.verification_method }}</td><td data-category-value="total">{{ r.total }}</td><td v-for="s in ['合格','不合格','未検証','対象外']" :key="s" :data-category-value="s">{{ r[s] }}</td></tr>
      </tbody></table>
    </div>
    </details>
    <details><summary>過去の管理条件・判断履歴（G1〜G6）</summary><p>{{ data.management_view.gate_policy }}</p><article v-for="g in data.gates" :key="g.id" :data-gate="g.id"><b>{{ g.id }} {{ g.title }}</b><dl><dt>必須条件対応ID</dt><dd data-gate-value="case_ids">{{ g.case_ids.join('、') }}</dd><template v-if="g.supporting_case_ids"><dt>補助証拠ID（必須条件に追加せず、重複集計しません）</dt><dd data-gate-value="supporting_case_ids">{{ g.supporting_case_ids.join('、') }}</dd></template><template v-if="g.scope_note"><dt>対応範囲</dt><dd data-gate-value="scope_note">{{ g.scope_note }}</dd></template><dt>判断</dt><dd data-gate-value="decision">{{ g.decision }}</dd></dl></article></details>
    <details><summary>Sprint活動記録・正式判断の原履歴</summary>
    <ul><li v-for="p in data.preparations" :key="p.sprint"><b>{{ p.sprint }}：{{ p.status }}</b> — <a :href="withBase('/docs/testing/plans.html#'+p.sprint.toLowerCase().replaceAll(' ','-')+'-preparation')">原Sprint Goal・受入条件・活動記録</a><a v-if="p.report_link" :href="withBase(p.report_link.replace('../','/docs/').replace('.md','.html'))" class="evidence-link">実機結果・利用条件・判断履歴</a></li></ul>
    </details>
    <details><summary>評価の読み方・計画の詳細・過去記録</summary><p>主管計画の一意な項目IDで集計します。DB初回失敗と再試行成功は履歴2件・現在評価1件です。旧{{ data.migration.old }}項目は{{ data.migration.migrated }}評価目的へ移行し、将来課題{{ data.migration.added }}件を追加しています。</p><p>技術評価は計画単位、Sprintは時間軸の活動管理です。公式本文未確認・未実行の項目は合格扱いしません。</p><ul><li><a :href="withBase('/docs/testing/plans.html')">研究課題・評価軸・完了条件</a></li><li><a :href="withBase('/docs/testing/migration.html')">旧IDとの対応</a></li><li><a :href="withBase('/docs/testing/sprints.html')">Sprintとの対応</a></li><li><a :href="withBase('/docs/guide/test-management.html')">管理方式・DRIVE</a></li></ul><p class="evaluation-meta">共通データ SHA-256: {{ data.source_sha256 }}</p></details>
  </section>
</template>
