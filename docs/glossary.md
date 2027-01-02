---
title: "専門用語集"
aside: false
---

<script setup>
import Glossary from './.vitepress/components/Glossary.vue'
import data from './.vitepress/components/evaluation-data.json'

const learning = data.plans.find(p => p.id === 'TP-A').learning
</script>

# 専門用語集

Project AEGISの研究活動で使用する技術用語を、
カテゴリー別・アルファベット昇順で解説します。

用語名、英語名称、日本語名称、説明文から検索できます。

<Glossary :learning="learning" />
