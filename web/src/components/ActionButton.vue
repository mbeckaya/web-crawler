<script setup lang="ts">
withDefaults(
  defineProps<{
    disabled?: boolean;
    type?: "button" | "submit";
  }>(),
  {
    type: "button",
  },
);

defineEmits(["click"]);
</script>

<template>
  <button
    :type="type"
    :disabled="disabled"
    @click="$emit('click')"
    class="bg-blue-500 text-white border border-blue-400 cursor-pointer rounded-md px-2 py-2 disabled:opacity-50 disabled:cursor-not-allowed"
  >
    <slot />
  </button>
</template>
