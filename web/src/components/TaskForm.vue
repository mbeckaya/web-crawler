<script setup lang="ts">
import { useId } from "vue";
import FormLabel from "./FormLabel.vue";
import FormInput from "./FormInput.vue";
import ActionButton from "./ActionButton.vue";

const props = defineProps<{
  taskName: string;
}>();

const domainId = useId();
const pathId = useId();
</script>

<template>
  <form>
    <fieldset>
      <legend>Task {{ props.taskName }}</legend>

      <FormLabel :html-id="domainId" caption="Domain" :is-required="true" />
      <FormInput :html-id="domainId" />

      <FormLabel :html-id="pathId" caption="Paths" :is-required="true" />
      <FormInput :html-id="pathId" />

      <ActionButton caption="Add" />

      <ActionButton caption="Save" />
    </fieldset>
  </form>
</template>
