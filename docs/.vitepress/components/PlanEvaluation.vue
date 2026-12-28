<script setup>
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'
import data from './evaluation-data.json'
const props=defineProps({planId:{type:String,required:true}})
const plan=computed(()=>data.plans.find(p=>p.id===props.planId))
const rows=computed(()=>data.rows.filter(r=>r.plan_id===props.planId))
const query=ref(''), verdict=ref(''), major=ref(''), expanded=ref({})
const groups=computed(()=>[...new Set(rows.value.map(r=>r.major_name))])
const filtered=computed(()=>rows.value.filter(r=>(!verdict.value||r.final_status===verdict.value)&&(!major.value||r.major_name===major.value)&&(!query.value||[r.id,r.title,r.expected,r.actual_result,r.final_status,r.availability,...r.history.map(h=>h.legacy_id)].join(' ').toLowerCase().includes(query.value.toLowerCase()))))
const tips=computed(()=>data.tips.filter(t=>t.case_ids.some(id=>rows.value.some(r=>r.id===id))))
const issues=computed(()=>data.issues.filter(t=>t.case_ids.some(id=>rows.value.some(r=>r.id===id))))
const selectedRefs=r=>data.references.filter(x=>r.reference_ids.includes(x.id))
const links=s=>[...s.matchAll(/\[([^\]]+)\]\(([^)]+)\)/g)].map(m=>({label:m[1],href:m[2]}))
const url=href=>{
  if (/^https?:\/\//.test(href)) return href
  const u=new URL(href,'https://local/docs/testing/plan-a.html')
  return withBase(u.pathname.replace(/\.md$/, '.html')+u.search+u.hash)
}
const plain=s=>s.replace(/`/g,'')
</script>
<template>
<section class="evaluation" v-if="plan" :data-plan-id="planId">
  <div class="evaluation-lead"><strong>{{ plan.result_summary }}</strong><p><b>利用できる範囲：</b>{{ plan.can_use }}</p><p><b>残課題・制約：</b>{{ plan.limitations }}</p></div>
  <p class="evaluation-actions"><a :href="withBase('/downloads/achernar-tests.xlsx')" download>最新版Excelをダウンロード</a><a href="#plan-tips">この計画の課題・Tips</a><a :href="withBase('/docs/testing/index.html')">全体評価へ</a></p>
  <p class="evaluation-counts">{{ rows.length }}項目：合格 {{ rows.filter(r=>r.final_status==='合格').length }}／不合格 {{ rows.filter(r=>r.final_status==='不合格').length }}／未検証 {{ rows.filter(r=>r.final_status==='未検証').length }}／対象外 {{ rows.filter(r=>r.final_status==='対象外').length }}</p>
  <p class="evaluation-meta">期待値は事後整理・自作仕様・研究提案を含みます。版固定の公式本文が未確認の場合は、仕様への適合を未判定として詳細に記録しています。</p>
  <details><summary>計画の研究課題・検証範囲・評価基準・完了条件</summary><dl><dt>研究課題</dt><dd>{{ plan.research_question }}</dd><dt>検証目的</dt><dd>{{ plan.purpose }}</dd><dt>対象技術・範囲</dt><dd>{{ plan.technologies.join('・') }}：{{ plan.scope }}</dd><dt>評価基準</dt><dd>{{ plan.evaluation_criteria }}</dd><dt>完了条件</dt><dd>{{ plan.completion }}</dd></dl><p>{{ plan.boundary }}</p><p>{{ plan.phase }}／{{ plan.review_status }}</p><ul><li v-for="(value,axis) in plan.evaluation_axes" :key="axis">{{ axis }}：{{ value }}</li></ul></details>
  <h2 id="plan-results">テスト項目・現在の実機評価</h2>
  <div class="evaluation-filters"><label>項目・旧ID・結果を検索<input type="search" v-model="query" placeholder="例：DB取得 / S1-04-01-001" /></label><label>最終判定<select v-model="verdict"><option value="">すべて</option><option v-for="s in ['合格','不合格','未検証','対象外']" :key="s">{{ s }}</option></select></label><label>大項目<select v-model="major"><option value="">すべて</option><option v-for="g in groups" :key="g">{{ g }}</option></select></label><button type="button" @click="query='';verdict='';major=''">絞り込み解除</button></div>
  <p aria-live="polite">{{ filtered.length }} / {{ rows.length }}項目を表示。狭い画面では比較表を横にスクロールできます。詳細は各行の折りたたみを開いてください。</p>
  <div class="evaluation-scroll" tabindex="0" role="region" aria-label="期待結果と実機結果の比較表">
    <table class="evaluation-results"><thead><tr><th>分類・テスト項目</th><th>期待結果</th><th>実機結果（選択した履歴）</th><th>最終判定・利用可否</th><th>資料・手順・履歴</th></tr></thead><tbody>
      <template v-for="r in filtered" :key="r.id"><tr :data-case-id="r.id" :id="r.id.toLowerCase()">
        <td><small>{{ r.major }} {{ r.major_name }} / {{ r.middle }} {{ r.middle_name }} / {{ r.minor }}</small><br><b>{{ r.title }}</b><br><code>{{ r.id }}</code></td>
        <td data-value="expected">{{ plain(r.expected) }}<details><summary>期待値の根拠</summary><p>{{ r.expectation_basis }}</p></details></td>
        <td data-value="actual_result">{{ plain(r.actual_result) }}</td>
        <td><strong data-value="final_status" :class="['verdict',r.final_status==='合格'?'pass':'pending']">{{ r.final_status }}</strong><p>{{ r.availability }}</p></td>
        <td><button type="button" class="evaluation-detail-button" :data-details="r.id" :aria-expanded="!!expanded[r.id]" :aria-controls="r.id+'-details'" @click="expanded[r.id]=!expanded[r.id]">{{ expanded[r.id] ? '詳細を閉じる' : '資料・手順・履歴を開く' }}</button></td></tr><tr v-if="expanded[r.id]" class="evaluation-detail-row"><td colspan="5"><div :id="r.id+'-details'"><h3>公式資料・手順・実行証跡</h3><h3>参照資料と対象版</h3><p>{{ r.reference_locator }}</p><ul><li v-for="s in selectedRefs(r)" :key="s.id"><a v-if="s.url" :href="s.url">{{ s.id }}</a><span v-else>{{ s.id }}（公式URL未選定／自作資料）</span>：{{ s.section }}／{{ s.version }}／{{ s.checked_at }}<a v-if="s.local" :href="url(s.local)">保存参照</a></li></ul><h3>前提・手順・仕様差異</h3><p>{{ r.preconditions }}</p><p>{{ r.procedure }}</p><p>{{ r.spec_difference }}</p><h3>判定根拠・備考</h3><p>{{ r.final_reason }}</p><p>{{ r.notes }}</p><h3>実行履歴（過去判定）</h3><p v-if="!r.history.length">実機履歴なし。</p><article v-for="h in r.history" :key="h.id"><b>{{ h.id }} / {{ h.legacy_id || '新規実行' }}：{{ h.status }}（過去判定）</b><p>{{ h.result }}</p><p>{{ h.cause_type }}：{{ h.cause }} {{ h.change }} {{ h.success_conditions }}</p><p>{{ h.observed_at }}／{{ h.sprint }}</p><p v-if="h.expected_snapshot">実行時の期待値（改訂{{ h.expectation_revision }}）：{{ h.expected_snapshot }}</p><a v-for="e in (h.evidence_files || [])" :key="e.path" :href="url('/'+e.path)" class="evidence-link">{{ e.path }}（SHA-256: {{ e.sha256 }}）</a><a v-for="l in links(h.evidence)" :href="url(l.href)" :key="l.href" class="evidence-link">{{ l.label }}</a></article><p>実施Sprint：{{ r.executed_sprints.join('、')||'未実施' }}</p></div></td>
      </tr></template>
    </tbody></table>
    <p v-if="!filtered.length">一致する項目はありません。絞り込みを解除してください。</p>
  </div>
  <h2 id="plan-tips">技術課題・制約・Tips</h2>
  <p v-if="!tips.length">確認済みの成功Tipsはありません。未実施の計画を成功事例として扱いません。</p>
  <div v-for="t in tips" :key="t.id" class="evaluation-tip"><b>{{ t.id }}：{{ t.kind }}</b><p>{{ t.cause_type }}：{{ t.cause }}</p><p>対処：{{ t.change }}</p><p>成功条件：{{ t.success_condition }}</p><p>制約：{{ t.limitation }} <a :href="url(t.evidence)">証跡</a></p></div>
  <ul><li v-for="i in issues" :key="i.id"><b>{{ i.id }} {{ i.title }}（{{ i.status }}）</b>：{{ i.reason }}<details><summary>開始条件・必要証跡</summary><p>{{ i.start_condition }}</p><p>{{ i.required_evidence }}</p></details></li></ul>
  <details><summary>全詳細・旧ID対応・データ版</summary><p><a :href="withBase('/docs/testing/items.html')">全項目の従来形式</a>／<a :href="withBase('/docs/testing/migration.html')">旧ID対応表</a></p><p class="evaluation-meta">共通データ SHA-256: {{ data.source_sha256 }}</p></details>
</section>
</template>
