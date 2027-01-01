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
 if(target){
    for(let node=target;node;node=node.parentElement){
      if(node.tagName==='DETAILS')node.open=true
    }
  }
 target?.scrollIntoView({block:'start'})
 history.replaceState(history.state,'','#command-'+id)
}
defineExpose({open,openCommand})
</script>
<template>
 <details open ref="root" id="plan-learning" class="plan-learning"><summary>初心者向け：技術の全体像・実行コマンド・用語</summary>

   <p>まず、ソフトウェアの部品を把握することから
   始めましょう。部品に問題が見つかったとき、
   その問題の深刻さや影響を調べ、
   対応の必要性を判断することが研究の目的です。</p>

   <p><b>SBOMとは：</b>
   ソフトウェアに使われている部品と、
   そのバージョンなどを記録した一覧です。
   食品の原材料表示に似た役割を持ちます。</p>

   <p>以下の図で、部品の把握から
   対応判断までの全体像を確認してください。</p>

   <p><a href="#plan-current-evaluation">
   技術に詳しい方は評価結果へ進む</a></p>

  <h2 id="sprint8-relations">SBOMと5つの評価情報の関係</h2>
  <p>5つとも同じ種類の点数ではありません。CVEは識別番号、CVSSは深刻度、EPSSは悪用可能性、KEVは既知悪用の情報、VEXは製品ごとの影響情報です。</p>
  <figure class="aegis-relation">
   <div class="aegis-box aegis-source"><strong>SBOM</strong><span>どの部品・版を使っているか</span></div>
   <div class="aegis-arrow" aria-hidden="true">↓</div>
   <div class="aegis-box aegis-source"><strong>Trivy ＋ 保存脆弱性DB</strong><span>部品と脆弱性を照合</span></div>
   <div class="aegis-arrow" aria-hidden="true">↓</div>
   <div class="aegis-box aegis-id"><a href="#term-cve" @click.prevent="open('cve')">CVE</a><span>どの脆弱性か（照合の共通ID）</span></div>
   <div class="aegis-arrow" aria-hidden="true">↓</div>
   <div class="aegis-metrics">
    <div class="aegis-box"><a href="#term-cvss" @click.prevent="open('cvss')">CVSS</a><span>深刻度はどの程度？</span></div>
    <div class="aegis-box"><a href="#term-epss" @click.prevent="open('epss')">EPSS</a><span>今後30日の悪用可能性は？</span></div>
    <div class="aegis-box"><a href="#term-kev" @click.prevent="open('kev')">KEV</a><span>既知悪用の掲載はある？</span></div>
    <div class="aegis-box"><a href="#term-vex" @click.prevent="open('vex')">VEX</a><span>対象製品・版の影響と根拠は？</span></div>
   </div>
   <div class="aegis-arrow" aria-hidden="true">↓</div>
   <div class="aegis-box aegis-decision"><strong>AEGISの対応判断支援</strong><span>情報を統合し、責任者が判断する</span></div>
   <figcaption>概念図。Sprint 8では固定データの照合、模擬VEX、模擬統合判定を別々に確認。本番システムの自動連携・実製品の影響判定は未検証。</figcaption>
  </figure>
  <aside class="aegis-example"><b>たとえば：</b>重大なCVEでも、CVSSだけで対応順は決まりません。EPSSで悪用可能性、KEVで既知悪用、VEXで対象製品の影響情報を確認します。根拠がない場合は安全・対応不要と扱いません。</aside>

   <details id="plan-learning-flows">
    <summary>さらに学ぶ：Sprint 1～8の技術解説</summary>
    <p>{{ learning.scope_note }}</p>
    <h2>何を入力し、何を確認したか</h2>

  <div role="group" :aria-label="learning.diagram_description" class="process-diagram">
   <section v-for="flow in learning.flows" :key="flow.id" class="flow-lane"><h3>{{ flow.title }}</h3>
    <ol class="flow-steps"><li v-for="step in flow.steps" :key="step.title"><span class="judgement available">{{ step.state }}</span><b><GlossaryText :text="step.title" :terms="learning.glossary" @term="open" /></b><span><GlossaryText :text="step.note" :terms="learning.glossary" @term="open" /></span></li></ol><p>{{ flow.note }}</p>
    <p v-if="flow.id !== 's1'"><a :href="link('docs/verification/sprint'+flow.id.slice(1)+'-report.html')">このSprintの詳細・検証証跡へ</a></p>

   </section>
   <p class="flow-unexecuted"><b>未実施の経路</b>：{{ learning.unexecuted }}</p>
  </div>

   </details>
   <details id="plan-learning-commands">
    <summary>技術者向け：ツール・実行コマンド・証跡</summary>
    <h2>{{ learning.roles_title }}</h2>

  <dl><template v-for="r in learning.roles" :key="r.term"><dt><code>{{ r.term }}</code></dt><dd><GlossaryText :text="r.description" :terms="learning.glossary" @term="open" /></dd></template></dl>
  <details><summary>初心者向けの簡略コマンド例（説明用・未実行）</summary><p>{{ learning.example_note }}</p><section v-for="example in learning.simple_examples" :key="example.title"><h3>{{ example.title }}</h3><pre class="recorded-command"><code>{{ example.code }}</code></pre></section></details>
  <h2>{{ learning.generation_title }}</h2>
  <p><GlossaryText :text="learning.metadata_note" :terms="learning.glossary" @term="open" /></p>
  <div class="generation-cards"><article v-for="c in commands.filter(c=>learning.generation_ids.includes(c.id))" :key="c.id" class="generation-card"><h3>{{ c.title }}</h3><p><b>入力：</b><a v-for="p in c.inputs" :key="p" :href="link(p)">{{ p.split('/').slice(-2).join('/') }}　</a></p><p><b>出力：</b><a v-for="p in c.outputs" :key="p" :href="link(p)">{{ p.split('/').at(-1) }}</a></p><p><code>VIRTUAL_ENV</code>上書き：<code>{{ c.virtual_env_override ?? 'null（上書きなしという記録）' }}</code></p><a :href="'#command-'+c.id" @click.prevent="openCommand(c.id)">実際の保存コマンドへ</a></article></div>
  <h2>実行済みコマンド（保存証跡から取得）</h2>
  <p>{{ learning.command_note }}</p>
  <nav class="aegis-command-nav" aria-label="Sprint別の保存コマンド">
   <a v-for="s in [...new Set(commands.map(c=>c.sprint))]" :key="s"
      :href="'#command-'+commands.find(c=>c.sprint===s).id"
      @click.prevent="openCommand(commands.find(c=>c.sprint===s).id)">{{ s }}</a>
  </nav>

  <p><a v-for="item in learning.verification_links" :key="item.path" :href="link(item.path)">{{ item.label }}　</a></p>
  <details v-for="c in commands" :key="c.id" :id="'command-'+c.id" class="command-record"><summary>{{ c.sprint }}：{{ c.title }}（CLI {{ c.exit_code }}）</summary>
   <p><a :href="link(c.record)">{{ c.record }}</a> ／ JSON位置：<code>{{ c.pointer || '（ルート）' }}</code> ／ {{ c.started_at }}</p>
   <p v-if="c.record_note" class="unverified-evidence">{{ c.record_note }}</p>
   <pre class="recorded-command" :data-command-id="c.id"><code data-command-value="command">{{ c.command }}</code></pre>
   <p v-if="c.environment_recorded"><b>保存された環境変数上書き：</b><code>VIRTUAL_ENV={{ c.virtual_env_override ?? 'null' }}</code></p><p v-else>共通VIRTUAL_ENV欄は未記録です。別形式で保存された環境設定は原記録で確認してください。</p>
   <p>CLI終了コード {{ c.exit_code }}<span v-if="c.run_exit_code!==null"> ／ run全体 {{ c.run_exit_code }}</span></p>
   <dl><template v-for="(paths,label) in {入力:c.inputs,生成物:c.outputs,実行ログ:c.logs}" :key="label"><dt>{{ label }}</dt><dd><a v-for="p in paths" :key="p" :href="link(p)" class="evidence-link">{{ p }}</a><span v-if="!paths.length">この欄に直接リンクするファイルなし（原記録参照）</span></dd></template></dl>
  </details>
  <details><summary>オプションの意味と指定理由</summary><dl><template v-for="o in learning.options" :key="o.flag"><dt><code>{{ o.flag }}</code></dt><dd><GlossaryText :text="o.description" :terms="learning.glossary" @term="open" /></dd></template></dl></details>

   </details>
   <details ref="glossary" id="plan-glossary">
<summary>専門用語の解説</summary><dl><template v-for="t in learning.glossary" :key="t.id"><dt :id="'term-'+t.id">{{ t.label }}</dt><dd>
  <div v-if="t.english_name" class="glossary-name">
    <b>英語名称：</b>{{ t.english_name }}
  </div>
  <div v-if="t.japanese_name" class="glossary-name">
    <b>日本語名称：</b>{{ t.japanese_name }}
  </div>
  <div class="glossary-explanation">
    {{ t.explanation }}
  </div>
</dd></template></dl></details>
 </details>
</template>

<style scoped>
.glossary-name {
  font-size: .9rem;
  line-height: 1.6;
  overflow-wrap: anywhere;
}
.glossary-explanation {
  margin-top: .5rem;
}
.aegis-relation { margin: 1rem 0; padding: 1.1rem; border: 1px solid var(--vp-c-divider); border-radius: 12px; background: var(--vp-c-bg-soft); text-align: center; }
.aegis-box { display: flex; flex-direction: column; justify-content: center; gap: 4px; padding: 12px 7px; border: 1px solid var(--vp-c-divider); background: var(--vp-c-bg); border-radius: 9px; min-width: 0; overflow-wrap: anywhere; }
.aegis-box span { font-size: .87rem; line-height: 1.5; }
.aegis-box a,.aegis-box strong { font-weight: 700; font-size: 1.05rem; }
.aegis-source,.aegis-id,.aegis-decision { max-width: 440px; margin: 0 auto; border-color: var(--vp-c-brand-1); }
.aegis-arrow { color: var(--vp-c-brand-1); font-size: 1.35rem; line-height: 1.65; }
.aegis-id,.aegis-decision { background: var(--vp-c-brand-soft); }
.aegis-metrics { display: grid; grid-template-columns: repeat(4,minmax(0,1fr)); gap: 8px; }
.aegis-relation figcaption { margin-top: .8rem; text-align: left; font-size: .83rem; line-height: 1.55; color: var(--vp-c-text-2); }
.aegis-example { border-left: 3px solid var(--vp-c-brand-1); padding: .75rem 1rem; background: var(--vp-c-bg-soft); }
.aegis-command-nav { display: flex; flex-wrap: wrap; gap: 8px; margin: .8rem 0; }
.aegis-command-nav a { padding: 4px 9px; border: 1px solid var(--vp-c-divider); border-radius: 6px; }
@media(max-width:720px) { .aegis-metrics {grid-template-columns:repeat(2,minmax(0,1fr));} }
</style>
