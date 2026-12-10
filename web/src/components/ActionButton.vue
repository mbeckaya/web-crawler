<script setup lang="ts">
const props = defineProps<{
  caption: string;
}>();
</script>

<template>
  <button
    class="bg-blue-500 text-white border border-blue-400 rounded-md px-2 py-2"
  >
    {{ props.caption }}
  </button>
</template>
