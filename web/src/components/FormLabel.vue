<script setup lang="ts">
const props = withDefaults(
  defineProps<{
    htmlId: string;
    caption: string;
    isRequired?: boolean;
  }>(),
  {
    isRequired: false,
  },
);
</script>

<template>
  <label :for="props.htmlId">
    {{ props.caption }}
    <span v-if="props.isRequired" aria-hidden="true">*</span>
    <span v-if="props.isRequired" class="sr-only">(Required)</span>
  </label>
</template>
