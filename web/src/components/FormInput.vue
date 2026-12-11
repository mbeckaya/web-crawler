<script setup lang="ts">
withDefaults(
  defineProps<{
    id: string;
    type?: string;
  }>(),
  {
    type: "text",
  },
);

const model = defineModel<string>();
</script>

<template>
  <input
    v-model="model"
    :id="id"
    :type="type"
    class="border border-slate-200 rounded-md px-3 py-2"
  />
</template>
