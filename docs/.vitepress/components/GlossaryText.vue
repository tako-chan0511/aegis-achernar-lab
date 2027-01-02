<script setup>
import { computed } from 'vue'
const props=defineProps({text:{type:String,default:''},terms:{type:Array,default:()=>[]}})
const emit=defineEmits(['term'])
const parts=computed(()=>{
  const aliases=props.terms.flatMap(t=>t.aliases.map(alias=>({alias,id:t.id}))).sort((a,b)=>b.alias.length-a.alias.length)
  if(!aliases.length)return [{text:props.text}]
  const escape=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')
  const pattern=new RegExp(aliases.map(t=>escape(t.alias)).join('|'),'g'), result=[],seen=new Set()
  let cursor=0
  for(const m of props.text.matchAll(pattern)){
    if(m.index>cursor)result.push({text:props.text.slice(cursor,m.index)})
    const term=aliases.find(t=>t.alias===m[0]);result.push({text:m[0],id:seen.has(term.id)?null:term.id});seen.add(term.id);cursor=m.index+m[0].length
  }
  if(cursor<props.text.length)result.push({text:props.text.slice(cursor)})
  return result
})
</script>
<template><template v-for="(part,i) in parts" :key="i"><a v-if="part.id" class="term-link" :href="'../glossary.html#term-'+part.id" :title="part.text+'の用語解説'" @click.prevent="emit('term',part.id)">{{ part.text }}</a><template v-else>{{ part.text }}</template></template></template>
