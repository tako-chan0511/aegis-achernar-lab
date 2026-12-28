<script setup>
import { ref, nextTick } from 'vue'
import { withBase } from 'vitepress'
import GlossaryText from './GlossaryText.vue'
const props=defineProps({learning:Object,commands:Array})
const root=ref(null),glossary=ref(null)
const link=path=>withBase('/'+path)
const open=async(term)=>{
  root.value.open=true
  if(term)glossary.value.open=true
  await nextTick()
  const target=document.getElementById(term?'term-'+term:'plan-learning')
  target?.scrollIntoView({block:'start'});target?.setAttribute('tabindex','-1');target?.focus({preventScroll:true})
  history.replaceState(history.state,'','#'+(term?'term-'+term:'plan-learning'))
}
const openCommand=async id=>{
 root.value.open=true
 await nextTick()
 const target=document.getElementById('command-'+id)
 if(target)target.open=true
 target?.scrollIntoView({block:'start'})
 history.replaceState(history.state,'','#command-'+id)
}
defineExpose({open,openCommand})
</script>
<template>
 <details ref="root" id="plan-learning" class="plan-learning"><summary>初心者向け：技術の全体像・実行コマンド・用語</summary>
  <p>{{ learning.scope_note }}</p>
  <h2>何を入力し、何を確認したか</h2>
  <div role="group" :aria-label="learning.diagram_description" class="process-diagram">
   <section v-for="flow in learning.flows" :key="flow.id" class="flow-lane"><h3>{{ flow.title }}</h3>
    <ol class="flow-steps"><li v-for="step in flow.steps" :key="step.title"><span class="judgement available">{{ step.state }}</span><b><GlossaryText :text="step.title" :terms="learning.glossary" @term="open" /></b><span><GlossaryText :text="step.note" :terms="learning.glossary" @term="open" /></span></li></ol><p>{{ flow.note }}</p>
   </section>
   <p class="flow-unexecuted"><b>未実施の経路</b>：{{ learning.unexecuted }}</p>
  </div>
  <h2>{{ learning.roles_title }}</h2>
  <dl><template v-for="r in learning.roles" :key="r.term"><dt><code>{{ r.term }}</code></dt><dd><GlossaryText :text="r.description" :terms="learning.glossary" @term="open" /></dd></template></dl>
  <details><summary>初心者向けの簡略コマンド例（説明用・未実行）</summary><p>{{ learning.example_note }}</p><section v-for="example in learning.simple_examples" :key="example.title"><h3>{{ example.title }}</h3><pre class="recorded-command"><code>{{ example.code }}</code></pre></section></details>
  <h2>{{ learning.generation_title }}</h2>
  <p><GlossaryText :text="learning.metadata_note" :terms="learning.glossary" @term="open" /></p>
  <div class="generation-cards"><article v-for="c in commands.filter(c=>learning.generation_ids.includes(c.id))" :key="c.id" class="generation-card"><h3>{{ c.title }}</h3><p><b>入力：</b><a v-for="p in c.inputs" :key="p" :href="link(p)">{{ p.split('/').slice(-2).join('/') }}　</a></p><p><b>出力：</b><a v-for="p in c.outputs" :key="p" :href="link(p)">{{ p.split('/').at(-1) }}</a></p><p><code>VIRTUAL_ENV</code>上書き：<code>{{ c.virtual_env_override ?? 'null（上書きなしという記録）' }}</code></p><a :href="'#command-'+c.id" @click.prevent="openCommand(c.id)">実際の保存コマンドへ</a></article></div>
  <h2>実行済みコマンド（保存証跡から取得）</h2>
  <p>{{ learning.command_note }}</p>
  <p><a v-for="item in learning.verification_links" :key="item.path" :href="link(item.path)">{{ item.label }}　</a></p>
  <details v-for="c in commands" :key="c.id" :id="'command-'+c.id" class="command-record"><summary>{{ c.sprint }}：{{ c.title }}（CLI {{ c.exit_code }}）</summary>
   <p><a :href="link(c.record)">{{ c.record }}</a> ／ JSON位置：<code>{{ c.pointer || '（ルート）' }}</code> ／ {{ c.started_at }}</p>
   <p v-if="c.record_note" class="unverified-evidence">{{ c.record_note }}</p>
   <pre class="recorded-command" :data-command-id="c.id"><code data-command-value="command">{{ c.command }}</code></pre>
   <p v-if="c.environment_recorded"><b>保存された環境変数上書き：</b><code>VIRTUAL_ENV={{ c.virtual_env_override ?? 'null' }}</code></p><p v-else>この記録には環境変数の上書きが保存されていません。推測で補完していません。</p>
   <p>CLI終了コード {{ c.exit_code }}<span v-if="c.run_exit_code!==null"> ／ run全体 {{ c.run_exit_code }}</span></p>
   <dl><template v-for="(paths,label) in {入力:c.inputs,生成物:c.outputs,実行ログ:c.logs}" :key="label"><dt>{{ label }}</dt><dd><a v-for="p in paths" :key="p" :href="link(p)" class="evidence-link">{{ p }}</a><span v-if="!paths.length">この工程の入力ファイル指定なし</span></dd></template></dl>
  </details>
  <details><summary>オプションの意味と指定理由</summary><dl><template v-for="o in learning.options" :key="o.flag"><dt><code>{{ o.flag }}</code></dt><dd><GlossaryText :text="o.description" :terms="learning.glossary" @term="open" /></dd></template></dl></details>
  <details ref="glossary" id="plan-glossary"><summary>専門用語の解説</summary><dl><template v-for="t in learning.glossary" :key="t.id"><dt :id="'term-'+t.id">{{ t.label }}</dt><dd>{{ t.explanation }}</dd></template></dl></details>
 </details>
</template>
