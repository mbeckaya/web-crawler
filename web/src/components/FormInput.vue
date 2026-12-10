<script setup lang="ts">
const props = withDefaults(
  defineProps<{
    htmlId: string;
    inputType?: string;
  }>(),
  {
    inputType: "text",
  },
);
</script>

<template>
  <input
    :id="props.htmlId"
    :type="props.inputType"
    class="border border-slate-200 rounded-md px-3 py-2"
  />
</template>
