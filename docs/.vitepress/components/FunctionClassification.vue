<script setup>
import data from './evaluation-data.json'
const props=defineProps({planId:{type:String,required:true}})
const emit=defineEmits(['inspect-case'])
const statuses=['合格','不合格','未検証','対象外']
const verdict=id=>data.rows.find(r=>r.id===id)?.final_status
</script>
<template>
  <section aria-label="機能大中小分類別の判定集計">
    <h2 id="function-classification">機能別の判定集計</h2>
    <p>各テストは一つの小分類に主所属します。判定は既存IDの現在値から集計し、履歴回数を加算しません。利用判断は各項目の条件・残課題を含めて行います。</p>
    <div class="evaluation-scroll" tabindex="0" role="region" aria-label="機能大分類別の集計">
      <table><thead><tr><th>機能大分類</th><th>項目数</th><th v-for="s in statuses" :key="s">{{ s }}</th></tr></thead><tbody>
        <tr v-for="g in data.function_by_plan[planId]" :key="g.id" :data-function-group="g.id"><th scope="row"><a :href="'#function-'+g.id">{{ g.id }} {{ g.title }}</a></th><td data-function-value="total">{{ g.total }}</td><td v-for="s in statuses" :key="s" :data-function-value="s">{{ g[s] }}</td></tr>
      </tbody></table>
    </div>
    <details v-for="g in data.function_by_plan[planId]" :key="g.id" :id="'function-'+g.id"><summary>{{ g.id }} {{ g.title }}：中・小分類と既存ID</summary>
      <article v-for="m in g.middles" :key="m.title"><h3>{{ m.title }}</h3><p>{{ m.total }}項目：<span v-for="s in statuses" :key="s">{{ s }} {{ m[s] }}　</span></p><ul><li v-for="i in m.items" :key="i.minor"><b>{{ i.minor }}</b>：<template v-if="i.case_id"><button type="button" class="inline-case-link" @click="emit('inspect-case',i.case_id)">{{ i.case_id }}</button>／{{ verdict(i.case_id) }}</template><span v-else>方向性のみ・新規テスト／確定受入条件ではなく、件数に含めません。</span></li></ul></article>
    </details>
    <p v-if="data.plans.find(p=>p.id===planId).detail_candidates">詳細化候補（方向性のみ）：{{ data.plans.find(p=>p.id===planId).detail_candidates }} 対象世代の着手時に所有者とChatGPTが具体化します。</p>
  </section>
</template>
