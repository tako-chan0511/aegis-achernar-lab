<script setup>
import { computed, ref } from 'vue'
import GlossaryText from './GlossaryText.vue'
import { withBase } from 'vitepress'
const props=defineProps({plan:Object,rows:Array,categories:Array,allIssues:Array})
const emit=defineEmits(['inspect-case','open-results','term'])
const expanded=ref({})
const technology=computed(()=>props.categories.find(c=>c.evaluation_target==='対象技術'))
const e=computed(()=>props.plan.executive)
const statuses=['合格','不合格','未検証','対象外']
const count=s=>props.rows.filter(r=>r.final_status===s).length
const issues=computed(()=>e.value.issue_impacts.map(i=>({...props.allIssues.find(r=>r.id===i.issue_id),impact:i.impact})).sort((a,b)=>({高:0,中:1,低:2}[a.priority]-{高:0,中:1,低:2}[b.priority])))
const issue=id=>props.allIssues.find(i=>i.id===id)
const row=id=>props.rows.find(r=>r.id===id)
const featureStatus=f=>f.case_ids.some(id=>row(id).final_status==='不合格')?'不合格を含む':f.case_ids.some(id=>row(id).final_status==='未検証')?'未検証を含む':f.case_ids.some(id=>row(id).final_status==='対象外')?'対象外を含む':'合格（記載条件内）'
const featureGroups=computed(()=>[{confirmed:true,features:e.value.features.filter(f=>f.availability==='条件付き利用可')},{confirmed:false,features:e.value.features.filter(f=>f.availability!=='条件付き利用可')}])
const availabilityClass=f=>f.availability==='条件付き利用可'?'available':'hold'
</script>

<template>
  <div class="plan-executive" aria-label="業務への適用判断と根拠">
    <section :data-executive="plan.id" class="executive-lead" aria-labelledby="executive-conclusion">
      <p class="executive-eyebrow">総合結論・業務への適用見通し</p>
      <h2 id="executive-conclusion" data-executive-value="headline"><GlossaryText :text="e.headline" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></h2>
      <p class="executive-decision"><span class="judgement hold" data-executive-value="decision">{{ e.decision }}</span></p>
      <div class="executive-comparison">
        <div class="confirmed-panel"><b>確認できたこと</b><p data-executive-value="confirmed"><GlossaryText :text="e.confirmed" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></p></div>
        <div class="remaining-panel"><b>未確認・残課題</b><p data-executive-value="limitations"><GlossaryText :text="e.limitations" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></p></div>
      </div>
      <details class="executive-context"><summary>業務上の活用価値・適用条件</summary><p data-executive-value="business_value"><GlossaryText :text="e.business_value" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></p></details><b>利用条件：</b><p data-executive-value="conditions"><GlossaryText :text="e.conditions" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></p>
    </section>
    <section aria-labelledby="executive-counts">
      <h2 id="executive-counts">計画{{ plan.id.slice(-1) }}・全{{ rows.length }}項目の集計</h2>
      <div class="technology-score" data-plan-counts><b><span data-plan-count="total">{{ rows.length }}</span>項目</b><span v-for="s in statuses" :key="s" :class="['score-chip',s==='合格'?'score-pass':s==='未検証'?'score-pending':'']">{{ s }} <strong :data-plan-count="s">{{ count(s) }}</strong></span></div>
      <p class="executive-note">主管計画の一意なテストIDで集計します。合格は各項目の期待条件内の判定で、Product Goalの達成認定・無条件の利用許可とは別です。</p>
    </section>
    <slot />
    <section aria-labelledby="executive-features">
      <h2 id="executive-features">確認済み機能・利用条件</h2>
      <p class="executive-note">緑＝記載条件内で利用可、黄＝利用判断保留。詳細は展開できます。機能間の重複IDは集計へ加算しません。</p>
      <component v-for="group in featureGroups" :key="String(group.confirmed)" :is="group.confirmed?'section':'details'">
      <summary v-if="!group.confirmed">未確認機能・利用判断保留の詳細</summary>
      <div class="evaluation-scroll feature-overview" tabindex="0" role="region" :aria-label="group.confirmed?'確認済み機能の利用可否一覧':'未確認機能の利用判断一覧'">
        <table><thead><tr><th>機能</th><th>利用判断</th><th>テスト判定</th><th>根拠</th></tr></thead>
        <tbody v-for="f in group.features" :key="f.id" :data-feature="f.id">
          <tr><th scope="row" data-feature-value="title"><GlossaryText :text="f.title" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></th><td><span :class="['judgement',availabilityClass(f)]" data-feature-value="availability">{{ f.availability }}</span></td><td><span :class="['judgement',f.case_ids.some(id=>row(id).final_status==='不合格')?'failed':f.availability==='条件付き利用可'?'available':'hold']">{{ featureStatus(f) }}</span></td><td><button type="button" class="feature-toggle" :data-feature-toggle="f.id" :aria-expanded="!!expanded[f.id]" :aria-controls="'feature-proof-'+f.id" @click="expanded[f.id]=!expanded[f.id]">{{ expanded[f.id]?'閉じる':'詳細' }}</button></td></tr>
          <tr class="feature-expanded" :hidden="!expanded[f.id]"><td colspan="4"><div :id="'feature-proof-'+f.id">
            <p><b>検証結果：</b><span data-feature-value="result"><GlossaryText :text="f.result" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></span></p>
            <p><b>活用価値・見通し：</b><span data-feature-value="business_value"><GlossaryText :text="f.business_value" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></span></p>
            <p><b>利用条件：</b><span data-feature-value="conditions"><GlossaryText :text="f.conditions" :terms="plan.learning?.glossary || []" @term="emit('term',$event)" /></span></p>
            <ul class="feature-evidence"><li v-for="id in f.case_ids" :key="id"><button type="button" :data-inspect-case="id" @click="emit('inspect-case',id)">{{ id }}：{{ row(id).title }}</button><span> {{ row(id).final_status }}（項目の期待条件内）</span></li></ul>
            <p>各IDから期待結果・実機結果・判定・利用条件・実行履歴へ移動できます。</p>
            <p>関連課題：<template v-if="f.issue_ids.length"><a v-for="id in f.issue_ids" :key="id" :href="'#issue-'+id">{{ id }} {{ issue(id).title }}　</a></template><span v-else>個別テストの未検証事項として管理</span></p>
          </div></td></tr>
        </tbody></table>
      </div>
      </component>
    </section>
    <slot name="outlook" />
    <section aria-labelledby="executive-details"><h2 id="executive-details">詳細テスト結果・Excel・検証証跡</h2><div class="evaluation-actions"><a href="#plan-results" @click="emit('open-results')">詳細テスト結果を開く</a><a :href="withBase('/downloads/achernar-tests.xlsx')" download>3シートExcelをダウンロード</a><a href="#plan-tips">技術Tips・全関連課題</a><a href="#plan-sprint-evidence">Sprint活動・詳細報告を参照</a></div><p class="executive-note">根拠は同じ管理データから生成したExcelのテストIDと対応しています。Sprint活動記録は検証結果を裏付ける詳細資料として参照できます。</p></section>
    <details><summary>補助情報：評価対象・検証方法別の集計</summary>
    <section aria-label="対象技術と検証方法の補助集計">
      <h2>対象技術そのものの評価</h2>
      <div v-if="technology" class="technology-score" data-technology-score><b>{{ technology.total }}項目</b><span v-for="s in statuses" :key="s" :class="['score-chip',s==='合格'?'score-pass':s==='未検証'?'score-pending':'']">{{ s }} <strong>{{ technology[s] }}</strong></span></div>
      <p class="executive-note">対象技術のみの集計です。合格は記載した期待条件の範囲に限ります。</p>
      <details class="all-test-counts"><summary>全{{ rows.length }}項目の集計と内訳（自作ツール・検証基盤を含む）</summary>
      <p><b>{{ rows.length }}項目</b>：<span v-for="s in statuses" :key="s" class="count-chip">{{ s }} {{ count(s) }}</span></p>
      <p class="executive-note">各項目の期待条件に対する判定です。合格は無条件の利用許可ではありません。自作ツールの試験は技術評価と分けて集計します。</p>
      <div class="evaluation-scroll executive-counts" tabindex="0" role="region" aria-label="評価対象別の集計">
        <table><thead><tr><th>評価対象・方法</th><th>項目数</th><th v-for="s in statuses" :key="s">{{ s }}</th></tr></thead><tbody>
          <tr v-for="r in categories" :key="r.id" :data-category="r.id"><td><b data-category-value="title">{{ r.title }}</b><small><span data-category-value="evaluation_target">{{ r.evaluation_target }}</span>／<span data-category-value="verification_method">{{ r.verification_method }}</span></small></td><td data-category-value="total">{{ r.total }}</td><td v-for="s in statuses" :key="s" :data-category-value="s">{{ r[s] }}</td></tr>
        </tbody></table>
      </div>
      </details>
    </section>

    </details>

    <details id="executive-issues"><summary>重要度別の問題点・残課題（詳細）</summary>
    <section aria-label="重要度別の問題点・残課題">
      <h2>重要度別の問題点・残課題</h2>
      <p class="executive-note">既存課題の重要度を使用しています。脆弱性の深刻度とは別です。解決済み課題・その他の課題は詳細資料で確認できます。</p>
      <article v-for="i in issues" :key="i.id" :id="'issue-'+i.id" class="executive-issue" :data-executive-issue="i.id">
        <p><span :class="['judgement',i.priority==='高'?'priority-high':'hold']">重要度 {{ i.priority }}</span> <span class="judgement hold">{{ i.status }}</span></p><h3>{{ i.id }}：{{ i.title }}</h3><p>{{ i.impact }}</p>
        <details><summary>理由・対象テスト・開始条件</summary><p>{{ i.reason }}</p><p><template v-for="id in i.case_ids" :key="id"><button v-if="row(id)" class="inline-case-link" @click="emit('inspect-case',id)">{{ id }}</button><a v-else :href="withBase('/docs/testing/plan-'+id[3].toLowerCase()+'.html#'+id.toLowerCase())">{{ id }}（関連計画・集計対象外）</a>　</template></p><p>{{ i.start_condition }}</p><p>{{ i.required_approval }}</p><p>{{ i.required_evidence }}</p></details>
      </article>
    </section>

    </details>
    <details><summary>従来の推奨検証・判断の背景</summary><section aria-labelledby="executive-next"><h2 id="executive-next">次に実施すべき検証</h2><p>利用目的に応じて選択し、計画をレビューします。候補の提示は実行承認ではありません。</p>
      <article v-for="n in e.next_checks" :key="n.id" class="executive-next"><h3>{{ n.title }}</h3><p>{{ n.reason }}</p><p><span class="judgement hold">{{ n.status }}</span></p><a v-for="id in n.issue_ids" :key="id" :href="'#issue-'+id">{{ id }}：{{ issue(id).title }}　</a></article>
    </section>

    </details>

  </div>
</template>
