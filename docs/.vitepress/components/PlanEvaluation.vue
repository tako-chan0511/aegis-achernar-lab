<script setup>
import { computed, ref, nextTick, onMounted, onBeforeUnmount } from 'vue'
import FunctionClassification from './FunctionClassification.vue'
import ManagementOutlook from './ManagementOutlook.vue'
import PlanExecutive from './PlanExecutive.vue'
import PlanLearning from './PlanLearning.vue'
import GlossaryText from './GlossaryText.vue'
import { withBase } from 'vitepress'
import data from './evaluation-data.json'
const props=defineProps({planId:{type:String,required:true}})
const plan=computed(()=>data.plans.find(p=>p.id===props.planId))
const rows=computed(()=>data.rows.filter(r=>r.plan_id===props.planId))
const query=ref(''), verdict=ref(''), major=ref(''), category=ref(''), expanded=ref({})
const groups=computed(()=>[...new Set(rows.value.map(r=>r.function_major))])
const filtered=computed(()=>rows.value.filter(r=>(!verdict.value||r.final_status===verdict.value)&&(!major.value||r.function_major===major.value)&&(!category.value||data.categories.some(c=>c.id===category.value&&c.evaluation_target===r.evaluation_target&&c.verification_method===r.verification_method))&&(!query.value||[r.id,r.title,r.expected,r.actual_result,r.final_status,r.availability,r.evaluation_target,r.verification_method,...r.history.map(h=>h.legacy_id)].join(' ').toLowerCase().includes(query.value.toLowerCase()))))
const tips=computed(()=>data.tips.filter(t=>t.case_ids.some(id=>rows.value.some(r=>r.id===id))))
const issues=computed(()=>data.issues.filter(t=>t.case_ids.some(id=>rows.value.some(r=>r.id===id))))
const preparations=computed(()=>data.preparations.filter(p=>p.plan_id===props.planId))
const preparedTopics=id=>preparations.value.flatMap(p=>p.targets.filter(t=>t.case_id===id).map(t=>`${p.sprint} ${t.priority}：${t.title}`))
const selectedRefs=r=>data.references.filter(x=>r.reference_ids.includes(x.id))
const links=s=>[...s.matchAll(/\[([^\]]+)\]\(([^)]+)\)/g)].map(m=>({label:m[1],href:m[2]}))
const url=href=>{
  if (/^https?:\/\//.test(href)) return href
  const u=new URL(href,'https://local/docs/testing/plan-a.html')
  return withBase(u.pathname.replace(/\.md$/, '.html')+u.search+u.hash)
}
const caseSection=ref(null),learningPanel=ref(null)
const openLearning=term=>learningPanel.value?.open(term)
const caseCommands=id=>(data.learning_commands?.[props.planId] || []).filter(c=>c.case_ids.includes(id))
const openCase=async id=>{
  query.value='';verdict.value='';major.value='';category.value='';expanded.value[id]=true
  if(caseSection.value)caseSection.value.open=true
  await nextTick()
  const target=document.getElementById(id.toLowerCase())
  target?.scrollIntoView({block:'start'});target?.setAttribute('tabindex','-1');target?.focus({preventScroll:true})
  history.replaceState(history.state,'','#'+id.toLowerCase())
}
const handleHash=()=>{
  const id=decodeURIComponent(location.hash.slice(1)).toUpperCase()
  if(location.hash.startsWith('#term-'))openLearning(location.hash.slice(6))
  else if(location.hash==='#plan-learning')openLearning()
  else if(location.hash.startsWith('#command-'))learningPanel.value?.openCommand(location.hash.slice(9))
  else if(rows.value.some(r=>r.id===id))openCase(id)
  else if(location.hash==='#plan-results'&&caseSection.value)caseSection.value.open=true
  else {
    const target=document.getElementById(decodeURIComponent(location.hash.slice(1)))
    for(let node=target;node;node=node.parentElement)if(node.tagName==='DETAILS')node.open=true
  }
}
onMounted(()=>{handleHash();window.addEventListener('hashchange',handleHash)})
onBeforeUnmount(()=>window.removeEventListener('hashchange',handleHash))
const plain=s=>s.replace(/`/g,'')
</script>
<template>
<section class="evaluation" v-if="plan" :data-plan-id="planId">
  <figure v-if="planId === 'TP-A'"
    style="margin: 16px 0 24px;">
    <img
      :src="withBase('/images/achernar.jpg')"
      alt="Project AEGIS Achernar — エリダヌス座、川の果てに輝く星"
      width="1672"
      height="941"
      style="display: block; width: 100%; height: auto; border-radius: 10px;"
    />
  </figure>

  <p class="evaluation-lead"><b>{{ plan.generation }}／計画{{ planId.slice(-1) }}のProduct Goal（業務目的）</b><br>{{ plan.product_goal }}</p>
  <nav v-if="!plan.executive" class="reader-tools" aria-label="結果と技術解説への導線"><a href="#plan-results" @click="caseSection && (caseSection.open=true)">テスト結果・実行証跡</a><a v-if="plan.learning" href="#plan-learning" @click.prevent="openLearning()">技術の全体像・コマンド</a><a v-if="plan.learning" :href="'#term-'+plan.learning.glossary[0].id" @click.prevent="openLearning(plan.learning.glossary[0].id)">用語の解説</a></nav>

  <section v-if="planId==='TP-A'" class="reader-introduction">
    <h2>この研究で何ができるようになるのか？</h2>
    <p>ソフトウェアを構成する部品を把握し、
    問題のある部品やライセンスを調査することで、
    安全な運用と対応判断を支援することが目的です。</p>

    <h2>研究成果と業務への活用</h2>
    <p>確認済みの固定条件では、条件付き利用が可能です。
    部品の把握、脆弱性の調査、対応優先度や修正判断を
    支援できます。ただし、本番環境での全面的な
    利用を保証するものではありません。</p>

    <h2>初めてお読みになる方へ</h2>
    <p>専門知識は必要ありません。
    まず下の技術解説をご覧ください。
    詳しい検証結果や実行証跡は後から確認できます。</p>

    <nav class="reader-tools" aria-label="読者別の入口">
      <a href="#plan-learning"
         @click.prevent="openLearning()">初心者向け解説</a>
      <a href="#plan-current-evaluation">
        技術に詳しい方：評価結果へ進む</a>
      <a href="#plan-results"
         @click="caseSection && (caseSection.open=true)">
        詳細テスト結果・証跡へ</a>
    </nav>
  </section>

  <PlanLearning v-if="plan.learning" ref="learningPanel" :learning="plan.learning" :commands="data.learning_commands[planId]" />
  <h2 v-if="plan.learning" id="plan-current-evaluation">現在の評価結果・利用条件</h2>
  <PlanExecutive v-if="plan.executive" :plan="plan" :rows="rows" :categories="data.category_by_plan[planId]" :all-issues="data.issues" @term="openLearning" @inspect-case="openCase" @open-results="caseSection && (caseSection.open=true)"><FunctionClassification :plan-id="planId" @inspect-case="openCase" /><template #outlook><ManagementOutlook v-if="planId===data.management_view.active_plan_id" sprint-only future-only /></template></PlanExecutive>
  <div v-if="!plan.executive" class="evaluation-lead"><strong>{{ plan.result_summary }}</strong><p><b>利用できる範囲：</b>{{ plan.can_use }}</p><p><b>残課題・制約：</b>{{ plan.limitations }}</p></div>

  <FunctionClassification v-if="!plan.executive" :plan-id="planId" @inspect-case="openCase" />

  <nav v-if="plan.executive" class="reader-tools" aria-label="結果と技術解説への導線"><a href="#plan-results" @click="caseSection && (caseSection.open=true)">テスト結果・実行証跡</a><a v-if="plan.learning" href="#plan-learning" @click.prevent="openLearning()">技術の全体像・コマンド</a><a v-if="plan.learning" :href="'#term-'+plan.learning.glossary[0].id" @click.prevent="openLearning(plan.learning.glossary[0].id)">用語の解説</a></nav>

  <p v-if="!plan.executive" class="evaluation-actions"><a :href="withBase('/downloads/achernar-tests.xlsx')" download>最新版Excelをダウンロード</a><a href="#plan-tips">この計画の課題・Tips</a><a :href="withBase('/docs/testing/index.html')">全体評価へ</a></p>
  <p v-if="!plan.executive" class="evaluation-counts">{{ rows.length }}項目：合格 {{ rows.filter(r=>r.final_status==='合格').length }}／不合格 {{ rows.filter(r=>r.final_status==='不合格').length }}／未検証 {{ rows.filter(r=>r.final_status==='未検証').length }}／対象外 {{ rows.filter(r=>r.final_status==='対象外').length }}</p>
  <p class="evaluation-meta">期待値は事後整理・自作仕様・研究提案を含みます。版固定の公式本文が未確認の場合は、仕様への適合を未判定として詳細に記録しています。</p>
  <details v-if="!plan.executive"><summary>評価対象・検証方法別の内訳</summary><p>分類は計画上の方法です。実施済みかどうかは実機結果・判定・履歴で確認します。</p><div class="evaluation-scroll" tabindex="0" role="region" aria-label="計画内の評価区分別集計"><table><thead><tr><th>評価区分</th><th>評価対象</th><th>検証方法（計画）</th><th>項目数</th><th v-for="s in ['合格','不合格','未検証','対象外']" :key="s">{{ s }}</th></tr></thead><tbody><tr v-for="r in data.category_by_plan[planId]" :key="r.id" :data-category="r.id"><td data-category-value="title"><GlossaryText :text="r.title" :terms="plan.learning?.glossary || []" @term="openLearning" /></td><td data-category-value="evaluation_target">{{ r.evaluation_target }}</td><td data-category-value="verification_method">{{ r.verification_method }}</td><td data-category-value="total">{{ r.total }}</td><td v-for="s in ['合格','不合格','未検証','対象外']" :key="s" :data-category-value="s">{{ r[s] }}</td></tr></tbody></table></div></details>
  <details><summary>計画の研究課題・検証範囲・評価基準・完了条件</summary><dl><dt>研究課題</dt><dd>{{ plan.research_question }}</dd><dt>検証目的</dt><dd>{{ plan.purpose }}</dd><dt>対象技術・範囲</dt><dd>{{ plan.technologies.join('・') }}：{{ plan.scope }}</dd><dt>評価基準</dt><dd>{{ plan.evaluation_criteria }}</dd><dt>完了条件</dt><dd>{{ plan.completion }}</dd></dl><p>{{ plan.result_summary }}</p><p>{{ plan.can_use }}</p><p>{{ plan.limitations }}</p><p>{{ plan.boundary }}</p><p>{{ plan.phase }}／{{ plan.review_status }}</p><ul><li v-for="(value,axis) in plan.evaluation_axes" :key="axis">{{ axis }}：{{ value }}</li></ul></details>
  <details ref="caseSection" class="case-section" :open="!plan.executive"><summary id="plan-results">詳細テスト結果・期待値と実機結果（{{ rows.length }}項目）</summary>
  <h2>テスト項目・現在の実機評価</h2>
  <div class="evaluation-filters"><label>項目・旧ID・結果を検索<input type="search" v-model="query" placeholder="例：DB取得 / S1-04-01-001" /></label><label>最終判定<select v-model="verdict"><option value="">すべて</option><option v-for="s in ['合格','不合格','未検証','対象外']" :key="s">{{ s }}</option></select></label><label>大項目<select v-model="major"><option value="">すべて</option><option v-for="g in groups" :key="g">{{ g }}</option></select></label><label>評価区分<select v-model="category" data-category-filter><option value="">すべて</option><option v-for="c in data.categories" :key="c.id" :value="c.id">{{ c.title }}</option></select></label><button type="button" @click="query='';verdict='';major='';category=''">絞り込み解除</button></div>
  <p aria-live="polite">{{ filtered.length }} / {{ rows.length }}項目を表示。各IDの直下から実行証跡・履歴を開けます。証跡は横スクロールせず参照できます。</p>
  <div class="case-results" role="region" aria-label="期待結果と実機結果・証跡">
    <table class="evaluation-results"><thead><tr><th>分類・テスト項目</th><th>期待結果</th><th>実機結果（選択した履歴）</th><th>最終判定・利用可否</th><th>資料・手順・履歴</th></tr></thead><tbody>
      <template v-for="r in filtered" :key="r.id"><tr :data-case-id="r.id" :id="r.id.toLowerCase()">
        <td><small>{{ r.function_major }} / {{ r.function_middle }} / {{ r.function_minor }}</small><br><b><GlossaryText :text="r.title" :terms="plan.learning?.glossary || []" @term="openLearning" /></b><br><code>{{ r.id }}</code><br><button type="button" class="case-evidence-button" :data-evidence="r.id" @click="openCase(r.id)">実行証跡・履歴を見る</button><br><small>評価対象：<span data-value="evaluation_target">{{ r.evaluation_target }}</span><br>検証方法（計画）：<span data-value="verification_method">{{ r.verification_method }}</span></small><p v-if="preparedTopics(r.id).length" class="evaluation-meta">関連Sprint計画：{{ preparedTopics(r.id).join('／') }}</p></td>
        <td data-value="expected"><GlossaryText :text="plain(r.expected)" :terms="plan.learning?.glossary || []" @term="openLearning" /><details><summary>期待値の根拠</summary><p>{{ r.expectation_basis }}</p><p v-for="old in (r.expectation_revisions || [])" :key="old.revision">過去の期待値（改訂{{ old.revision }}）：{{ old.expected }}／{{ old.reason }}</p></details></td>
        <td data-value="actual_result"><GlossaryText :text="plain(r.actual_result)" :terms="plan.learning?.glossary || []" @term="openLearning" /></td>
        <td><strong data-value="final_status" :class="['verdict',r.final_status==='合格'?'pass':r.final_status==='不合格'?'fail':'pending']">{{ r.final_status }}</strong><p>{{ r.availability }}</p></td>
        <td><button type="button" class="evaluation-detail-button" :data-details="r.id" :aria-expanded="!!expanded[r.id]" :aria-controls="r.id+'-details'" @click="expanded[r.id]=!expanded[r.id]">{{ expanded[r.id] ? '詳細を閉じる' : '資料・手順・履歴を開く' }}</button></td></tr><tr v-if="expanded[r.id]" class="evaluation-detail-row"><td colspan="5"><div :id="r.id+'-details'"><h3>実行証跡・履歴</h3><p v-if="r.final_status==='未検証'" class="unverified-evidence">未検証：現行期待条件を満たす実行証跡はありません。過去の限定観察・対象外記録がある場合は、その範囲を下に区別して表示します。</p><dl><dt>期待結果</dt><dd>{{ plain(r.expected) }}</dd><dt>実機結果</dt><dd>{{ plain(r.actual_result) }}</dd><dt>現在判定・利用条件</dt><dd>{{ r.final_status }}：{{ r.availability }}</dd></dl><h3>保存された実行コマンド</h3><article v-for="c in caseCommands(r.id)" :key="c.id"><p>{{ c.sprint }}：{{ c.title }} ／ CLI {{ c.exit_code }} <a :href="url('/'+c.record)">保存記録 {{ c.pointer }}</a></p><pre class="recorded-command"><code>{{ c.command }}</code></pre><div class="command-attachments"><p v-for="(paths,label) in {入力:c.inputs,生成JSON:c.outputs,実行ログ:c.logs}" :key="label"><b>{{ label }}：</b><a v-for="path in paths" :key="path" :href="url('/'+path)" class="evidence-link">{{ path.split('/').at(-1)==='METADATA' ? path.split('/').slice(-2).join('/') : path.split('/').at(-1) }}</a><span v-if="!paths.length">この工程のファイル指定なし</span></p></div><p v-if="c.environment_recorded"><code>VIRTUAL_ENV={{ c.virtual_env_override ?? 'null' }}</code></p></article><p v-if="r.verification_method==='単体テスト'">自作処理を関数単位で確認する項目です。Trivy CLIの実機試験とは区別し、元のテスト関数・全体ログへ結び付けています。</p><p v-if="!caseCommands(r.id).length">この項目に直接対応するコマンドの再掲は登録されていません。下の選択履歴・元ログを参照してください。未検証項目のコマンドを推測で作成していません。</p><h3>参照資料と対象版</h3><p>{{ r.reference_locator }}</p><ul><li v-for="s in selectedRefs(r)" :key="s.id"><a v-if="s.url" :href="s.url">{{ s.id }}</a><span v-else>{{ s.id }}（公式URL未選定／自作資料）</span>：{{ s.section }}／{{ s.version }}／{{ s.checked_at }}<a v-if="s.local" :href="url(s.local)">保存参照</a></li></ul><h3>前提・手順・仕様差異</h3><p>{{ r.preconditions }}</p><p>{{ r.procedure }}</p><p>{{ r.spec_difference }}</p><h3>関連課題</h3><p><a v-for="i in data.issues.filter(i=>i.case_ids.includes(r.id))" :key="i.id" :href="plan.executive?.issue_impacts.some(x=>x.issue_id===i.id) ? '#issue-'+i.id : '#plan-tips'">{{ i.id }} {{ i.title }}（{{ i.priority }}・{{ i.status }}）　</a></p><h3>ID発行時の分類</h3><p>{{ r.major }} {{ r.major_name }} / {{ r.middle }} {{ r.middle_name }} / {{ r.minor }}</p><h3>判定根拠・備考</h3><p>{{ r.final_reason }}</p><p>{{ r.notes }}</p><p><a v-for="l in links(r.notes)" :href="url(l.href)" :key="l.href" class="evidence-link">{{ l.label }}</a></p><h3>実行履歴（過去判定）</h3><p v-if="!r.history.length">実機履歴なし。</p><article v-for="h in r.history" :key="h.id" :data-history-id="h.id"><b>{{ h.id }} / {{ h.legacy_id || '新規実行' }}：{{ h.status }}（過去判定）</b><p>{{ h.result }}</p><p>{{ h.cause_type }}：{{ h.cause }} {{ h.change }} {{ h.success_conditions }}</p><p>{{ h.observed_at }}／{{ h.sprint }}</p><p v-if="h.expected_snapshot">実行時の期待値（改訂{{ h.expectation_revision }}）：{{ h.expected_snapshot }}</p><p><a v-for="l in links(h.evidence)" :href="url(l.href)" :key="l.href" class="evidence-link">{{ l.label }}</a></p><details v-if="h.evidence_files?.length"><summary>保存ファイル一覧と<GlossaryText text="SHA-256" :terms="plan.learning?.glossary || []" @term="openLearning" />（{{ h.evidence_files.length }}件）</summary><a v-for="e in h.evidence_files" :key="e.path" :href="url('/'+e.path)" class="evidence-link">{{ e.path }}（SHA-256: {{ e.sha256 }}）</a></details></article><p>実施Sprint：{{ r.executed_sprints.join('、')||'未実施' }}</p></div></td>
      </tr></template>
    </tbody></table>
    <p v-if="!filtered.length">一致する項目はありません。絞り込みを解除してください。</p>
  </div>
  </details>
  <details id="plan-sprint-evidence"><summary>Sprint活動記録・検証の詳細報告</summary>
  <aside v-for="p in preparations" :key="p.sprint" class="evaluation-tip" :data-preparation="p.sprint"><b>{{ p.sprint }}：{{ p.status }}</b><p><a :href="withBase('/docs/testing/plans.html#'+p.sprint.toLowerCase().replaceAll(' ','-')+'-preparation')">原Sprint Goal・受入条件・活動記録</a><a v-if="p.report_link" :href="url(p.report_link)" class="evidence-link">実機結果・利用条件・判断履歴</a></p></aside>
  </details>
  <component :is="plan.executive?'details':'section'" id="plan-tips"><summary v-if="plan.executive">技術課題・制約・Tips（詳細）</summary>
  <h2>技術課題・制約・Tips</h2>
  <p v-if="!tips.length">確認済みの成功Tipsはありません。未実施の計画を成功事例として扱いません。</p>
  <div v-for="t in tips" :key="t.id" class="evaluation-tip" :id="t.id.toLowerCase()"><b>{{ t.id }}：{{ t.kind }}</b><p>{{ t.cause_type }}：{{ t.cause }}</p><p>対処：{{ t.change }}</p><p>成功条件：{{ t.success_condition }}</p><p>制約：{{ t.limitation }} <a :href="url(t.evidence)">証跡</a></p><p v-if="t.reference_ids?.length">公式参照：<span v-for="s in data.references.filter(s=>t.reference_ids.includes(s.id))" :key="s.id"><a :href="s.url || url(s.local)">{{ s.id }}</a>（{{ s.version }}／{{ s.checked_at }}）　</span></p><p v-if="t.related_tip_ids?.length">後続の検証：<a v-for="id in t.related_tip_ids" :key="id" :href="'#'+id.toLowerCase()">{{ id }}　</a></p></div>
  <ul><li v-for="i in issues" :key="i.id"><b>{{ i.id }} {{ i.title }}（{{ i.priority }}・{{ i.status }}）</b>：{{ i.reason }}<details><summary>開始条件・必要な承認・必要証跡</summary><p>{{ i.start_condition }}</p><p>{{ i.required_approval }}</p><p>{{ i.required_evidence }}</p></details></li></ul>
  </component>
  <details><summary>全詳細・旧ID対応・データ版</summary><p><a :href="withBase('/docs/testing/items.html')">全項目の従来形式</a>／<a :href="withBase('/docs/testing/migration.html')">旧ID対応表</a></p><p class="evaluation-meta">共通データ SHA-256: {{ data.source_sha256 }}</p></details>
</section>
</template>
