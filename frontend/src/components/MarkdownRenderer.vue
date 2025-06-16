<script setup>
import { computed } from 'vue';
import MarkdownIt from 'markdown-it';

const props = defineProps({
  content: {
    type: String,
    required: true
  }
});
const md = new MarkdownIt({
  breaks: true,
  linkify: true,
}
);
 const compiledMarkdown = computed(()=> md.render(props.content || ''));
</script>

<template>
  <div v-html="compiledMarkdown"></div>
</template>