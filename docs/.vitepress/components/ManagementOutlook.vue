<script setup>
import { computed } from 'vue'
import { withBase } from 'vitepress'
import data from './evaluation-data.json'
const props=defineProps({ sprintOnly: Boolean, futureOnly: Boolean })
const sprintRows=computed(()=>data.sprint_outlook.filter(s=>!props.futureOnly||s.kind!=='実績要約'))
const active=computed(()=>data.plans.find(p=>p.id===data.management_view.active_plan_id))
const statuses=['合格','不合格','未検証','対象外']
const count=(id,status)=>data.rows.filter(r=>r.plan_id===id&&(!status||r.final_status===status)).length
const url=p=>withBase('/docs/testing/plan-'+p.id.slice(-1).toLowerCase()+'.html')
</script>
<template>
  <section aria-label="業務目的とSprint見通し">
    <template v-if="!sprintOnly">
      <h2>開発世代・計画とProduct Goal（業務目的）</h2>
      <p><b>現在のProduct Goal：{{ active.generation }}／計画{{ active.id.slice(-1) }}</b>。{{ active.product_goal }}</p>
      <p>{{ data.management_view.goal_rule }}</p>
      <div class="evaluation-scroll" tabindex="0" role="region" aria-label="世代・計画ごとの目的と件数">
        <table><thead><tr><th>開発世代・計画</th><th>Product Goal（業務目的）</th><th>項目数</th><th v-for="s in statuses" :key="s">{{ s }}</th></tr></thead><tbody>
          <tr v-for="p in data.plans" :key="p.id" :data-product-goal="p.id"><td><a :href="url(p)" :data-plan="p.id">{{ p.generation }}／計画{{ p.id.slice(-1) }}：{{ p.title }}</a></td><td data-goal-value="product_goal">{{ p.product_goal }}</td><td data-goal-value="total">{{ count(p.id) }}</td><td v-for="s in statuses" :key="s" :data-goal-value="s">{{ count(p.id,s) }}</td></tr>
        </tbody></table>
      </div>
      <p>{{ data.management_view.future_integration }}</p>
      <details><summary>Product Goal・Sprint Goal・受入条件・Definition of Doneの関係</summary><p>{{ data.management_view.sprint_rule }}</p></details>
    </template>
    <h2>{{ futureOnly?'今後のSprint見通し（計画A）':'計画AのSprint見通し' }}</h2>
    <p>{{ data.management_view.outlook_note }}</p>
    <div class="evaluation-scroll" tabindex="0" role="region" aria-label="実績と今後のSprint候補">
      <table><thead><tr><th>Sprint</th><th>成果要約／今後の目標</th><th>対象・原履歴</th><th>状態</th></tr></thead><tbody>
        <tr v-for="s in sprintRows" :key="s.sprint" :data-outlook="s.sprint"><td>{{ s.sprint }}</td><td data-outlook-value="summary">{{ s.summary }}</td><td><a v-if="s.record" :href="withBase(s.record.replace('../','/docs/').replace('.md','.html'))">原Sprint Goal・受入条件・判断・限定条件</a><a v-for="id in s.case_ids" :key="id" :href="withBase('/docs/testing/plan-a.html#'+id.toLowerCase())" class="evidence-link">{{ id }}</a></td><td data-outlook-value="status">{{ s.status }}</td></tr>
      </tbody></table>
    </div>
  </section>
</template>
