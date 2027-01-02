<script setup>
import { ref, computed, nextTick, onMounted, onUnmounted } from 'vue'
const props = defineProps({ learning: Object })
const glossaryCategoryMap = {
  "sbom": "ソフトウェア構成管理",
  "trivy": "ソフトウェア構成管理",
  "transitive": "ソフトウェア構成管理",
  "metadata": "ソフトウェア構成管理",
  "purl": "ソフトウェア構成管理",
  "supply-chain": "ソフトウェア構成管理",
  "dependency": "ソフトウェア構成管理",
  "direct-dependency": "ソフトウェア構成管理",
  "lockfile": "ソフトウェア構成管理",
  "requirements": "ソフトウェア構成管理",
  "poetry": "ソフトウェア構成管理",
  "npm": "ソフトウェア構成管理",
  "dev-dependency": "ソフトウェア構成管理",
  "conditional-dependency": "ソフトウェア構成管理",
  "cycle": "ソフトウェア構成管理",
  "cve": "脆弱性・リスク管理",
  "cvss": "脆弱性・リスク管理",
  "db": "脆弱性・リスク管理",
  "vex": "脆弱性・リスク管理",
  "db-metadata": "脆弱性・リスク管理",
  "version-boundary": "脆弱性・リスク管理",
  "epss": "脆弱性・リスク管理",
  "percentile": "脆弱性・リスク管理",
  "kev": "脆弱性・リスク管理",
  "cvss-vector": "脆弱性・リスク管理",
  "openvex": "脆弱性・リスク管理",
  "vex-status": "脆弱性・リスク管理",
  "fixed": "脆弱性・リスク管理",
  "suppression": "脆弱性・リスク管理",
  "priority": "脆弱性・リスク管理",
  "cyclonedx": "標準規格・データ形式",
  "spdx": "標準規格・データ形式",
  "schema": "標準規格・データ形式",
  "json": "標準規格・データ形式",
  "uri": "標準規格・データ形式",
  "bom-ref": "標準規格・データ形式",
  "spec-version": "標準規格・データ形式",
  "schema-format": "標準規格・データ形式",
  "rdf": "標準規格・データ形式",
  "json-ld": "標準規格・データ形式",
  "shacl": "標準規格・データ形式",
  "owl": "標準規格・データ形式",
  "ontology": "標準規格・データ形式",
  "license": "ライセンス・由来管理",
  "license-expression": "ライセンス・由来管理",
  "provenance": "ライセンス・由来管理",
  "data-lineage": "ライセンス・由来管理",
  "signature": "ライセンス・由来管理",
  "attestation": "ライセンス・由来管理",
  "aibom": "AI・モデル構成管理",
  "ml-bom": "AI・モデル構成管理",
  "data-bom": "AI・モデル構成管理",
  "model-card": "AI・モデル構成管理",
  "dataset": "AI・モデル構成管理",
  "base-model": "AI・モデル構成管理",
  "model-weights": "AI・モデル構成管理",
  "parameters": "AI・モデル構成管理",
  "tokenizer": "AI・モデル構成管理",
  "safetensors": "AI・モデル構成管理",
  "gguf": "AI・モデル構成管理",
  "quantization": "AI・モデル構成管理",
  "fine-tuning": "AI・モデル構成管理",
  "lora": "AI・モデル構成管理",
  "inference": "AI・モデル構成管理",
  "aivss": "AI品質・セキュリティ",
  "aisvs": "AI品質・セキュリティ",
  "mitre-atlas": "AI品質・セキュリティ",
  "ai-rmf": "AI品質・セキュリティ",
  "prompt-injection": "AI品質・セキュリティ",
  "data-poisoning": "AI品質・セキュリティ",
  "model-poisoning": "AI品質・セキュリティ",
  "hallucination": "AI品質・セキュリティ",
  "benchmark": "AI品質・セキュリティ",
  "accuracy": "AI品質・セキュリティ",
  "precision": "AI品質・セキュリティ",
  "recall": "AI品質・セキュリティ",
  "f1-score": "AI品質・セキュリティ",
  "perplexity": "AI品質・セキュリティ",
  "robustness": "AI品質・セキュリティ",
  "asr": "AI品質・セキュリティ",
  "venv": "実行環境・性能・閉域網",
  "cache": "実行環境・性能・閉域網",
  "offline": "実行環境・性能・閉域網",
  "restore": "実行環境・性能・閉域網",
  "cli": "実行環境・性能・閉域網",
  "exit-code": "実行環境・性能・閉域網",
  "exception": "実行環境・性能・閉域網",
  "timeout": "実行環境・性能・閉域網",
  "strace": "実行環境・性能・閉域網",
  "cpu": "実行環境・性能・閉域網",
  "rss": "実行環境・性能・閉域網",
  "elapsed": "実行環境・性能・閉域網",
  "throughput": "実行環境・性能・閉域網",
  "warmup": "実行環境・性能・閉域網",
  "gnu-time": "実行環境・性能・閉域網",
  "monotonic": "実行環境・性能・閉域網",
  "statistics": "実行環境・性能・閉域網",
  "wsl": "実行環境・性能・閉域網",
  "ttft": "実行環境・性能・閉域網",
  "tpot": "実行環境・性能・閉域網",
  "sha256": "検証・品質保証",
  "false-positive": "検証・品質保証",
  "false-negative": "検証・品質保証",
  "oracle": "検証・品質保証",
  "negative-test": "検証・品質保証",
  "normalization": "検証・品質保証",
  "reproducibility": "検証・品質保証",
  "tp-tn": "検証・品質保証",
  "compatibility": "検証・品質保証",
  "unit-test": "検証・品質保証",
  "integration-test": "検証・品質保証",
  "fixture": "検証・品質保証",
  "evidence": "検証・品質保証",
  "e2e": "検証・品質保証"
}
const glossaryCategories = [
  'すべて',
  ...new Set(Object.values(glossaryCategoryMap))
]
const selectedCategory = ref('すべて')
const glossaryQuery = ref('')

const glossaryCounts = computed(() => {
  const counts = { 'すべて': props.learning.glossary.length }
  for (const term of props.learning.glossary) {
    const category = glossaryCategoryMap[term.id]
    counts[category] = (counts[category] || 0) + 1
  }
  return counts
})

const filteredGlossary = computed(() => {
  const query = glossaryQuery.value
    .normalize('NFKC').toLowerCase().trim()

  return props.learning.glossary.filter(term => {
    const category = glossaryCategoryMap[term.id]
    const categoryMatch =
      selectedCategory.value === 'すべて' ||
      selectedCategory.value === category

    const text = [
      term.label,
      term.english_name,
      term.japanese_name,
      term.explanation,
      ...(term.aliases || [])
    ].filter(Boolean).join(' ')
      .normalize('NFKC').toLowerCase()

    return categoryMatch && text.includes(query)
  })
})

const resetGlossary = () => {
  selectedCategory.value = 'すべて'
  glossaryQuery.value = ''
}


const groupedGlossary = computed(() =>
  glossaryCategories.slice(1).map(category => ({
    category,
    terms: filteredGlossary.value
      .filter(t => glossaryCategoryMap[t.id] === category)
      .sort((a, b) => a.label.localeCompare(
        b.label, 'en', { sensitivity: 'base', numeric: true }
      ))
  })).filter(group => group.terms.length)
)

async function revealTerm() {
  if (!window.location.hash.startsWith('#term-')) return
  resetGlossary()
  await nextTick()
  const target = document.getElementById(
    window.location.hash.slice(1)
  )
  target?.scrollIntoView({ block: 'start' })
}

onMounted(() => {
  revealTerm()
  window.addEventListener('hashchange', revealTerm)
})

onUnmounted(() => {
  window.removeEventListener('hashchange', revealTerm)
})

</script>
<template>
<div>


<div class="glossary-controls">
  <label for="glossary-search">キーワード検索</label>
  <div class="glossary-search-row">
    <input
      id="glossary-search"
      v-model="glossaryQuery"
      type="search"
      placeholder="用語名・英語・日本語・説明文"
    />
    <button type="button" @click="resetGlossary">
      クリア
    </button>
  </div>

  <div class="glossary-categories"
       role="group" aria-label="用語カテゴリー">
    <button
      v-for="category in glossaryCategories"
      :key="category"
      type="button"
      :aria-pressed="selectedCategory === category"
      :class="{ active: selectedCategory === category }"
      @click="selectedCategory = category"
    >
      {{ category }}（{{ glossaryCounts[category] || 0 }}）
    </button>
  </div>

  <p class="glossary-count" aria-live="polite">
    {{ filteredGlossary.length }} /
    {{ learning.glossary.length }} 件表示
  </p>
</div>

<p v-if="!filteredGlossary.length">
  該当する用語がありません。
</p>

<section v-for="group in groupedGlossary"
         :key="group.category" class="glossary-group">
  <h2>{{ group.category }}（{{ group.terms.length }}件）</h2>
  <dl class="glossary-list">
<template v-for="t in group.terms" :key="t.id">
<dt :id="'term-'+t.id" class="glossary-term">
  {{ t.label }}
</dt>
<dd class="glossary-detail">
  <span class="glossary-category">
    {{ glossaryCategoryMap[t.id] }}
  </span>
  <div v-if="t.english_name" class="glossary-name">
    <b>英語名称：</b>{{ t.english_name }}
  </div>
  <div v-if="t.japanese_name" class="glossary-name">
    <b>日本語名称：</b>{{ t.japanese_name }}
  </div>
  <div class="glossary-explanation">
    {{ t.explanation }}
  </div>
</dd></template></dl>
</section>

</div>
</template>
<style scoped>
.glossary-controls {
  margin: 1rem 0;
  padding: 1rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 10px;
  background: var(--vp-c-bg-soft);
}

.glossary-controls label {
  display: block;
  font-weight: 600;
  margin-bottom: 8px;
}

.glossary-search-row {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.glossary-search-row input {
  flex: 1 1 200px;
  min-width: 0;
  width: 100%;
  padding: 10px 12px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
}

.glossary-categories {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 14px;
}

.glossary-controls button {
  padding: 7px 12px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: .85rem;
  cursor: pointer;
}

.glossary-controls button.active {
  background: var(--vp-c-brand-soft);
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
  font-weight: 700;
}

.glossary-controls button:focus-visible,
.glossary-controls input:focus-visible {
  outline: 2px solid var(--vp-c-brand-1);
  outline-offset: 2px;
}

.glossary-count {
  color: var(--vp-c-text-2);
  font-size: .85rem;
}

.glossary-list .glossary-term {
  font-size: 22px;
  line-height: 1.5;
  font-weight: 700;
  color: var(--vp-c-brand-1);
  margin-top: 20px;
  overflow-wrap: anywhere;
  scroll-margin-top: 100px;
}

.glossary-list .glossary-detail {
  margin-left: 0;
  padding-bottom: 20px;
  border-bottom: 1px solid var(--vp-c-divider);
}

.glossary-category {
  display: inline-block;
  margin: 4px 0 10px;
  padding: 2px 8px;
  border-radius: 4px;
  background: var(--vp-c-bg-soft);
  color: var(--vp-c-text-2);
  font-size: .75rem;
}

@media (max-width: 640px) {
  .glossary-list .glossary-term {
    font-size: 20px;
  }
  .glossary-controls {
    padding: 12px;
  }
}

.glossary-name {
  font-size: .9rem;
  line-height: 1.6;
  overflow-wrap: anywhere;
}
.glossary-explanation {
  margin-top: .5rem;
}


.glossary-group {
  margin-top: 2rem;
}

.glossary-group h2 {
  padding: 12px 16px;
  border-left: 4px solid var(--vp-c-brand-1);
  background: var(--vp-c-bg-soft);
  font-size: 1.25rem;
}

</style>
