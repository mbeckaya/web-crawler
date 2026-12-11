<script setup lang="ts">
import { ref, computed } from "vue";
import type { Task } from "../types/task.ts";
import FormLabel from "./FormLabel.vue";
import ActionButton from "./ActionButton.vue";

const MAX_TASKS = 5;
const MAX_PATHS = 10;

const tasks = ref<Task[]>([{ domain: "", paths: ["/"] }]);

const isAddTaskDisabled = computed(() => tasks.value.length >= MAX_TASKS);

const isAddPathDisabled = computed(() =>
  tasks.value.map((task) => task.paths.length >= MAX_PATHS),
);

function addTask() {
  tasks.value.push({ domain: "", paths: ["/"] });
}

function addPath(taskIndex: number) {
  tasks.value[taskIndex].paths.push("/");
}
</script>

<template>
  <div>
    <fieldset v-for="(task, taskIndex) in tasks" :key="taskIndex">
      <legend>Task {{ task.domain }}</legend>

      <FormLabel
        :html-id="`domain-${taskIndex}`"
        caption="Domain"
        :is-required="true"
      />
      <input
        :id="`domain-${taskIndex}`"
        v-model="task.domain"
        type="text"
        class="border border-slate-200 rounded-md px-3 py-2"
      />

      <FormLabel
        :html-id="`path-${taskIndex}`"
        caption="Paths"
        :is-required="true"
      />
      <input
        v-for="(_, pathIndex) in task.paths"
        :key="pathIndex"
        v-model="task.paths[pathIndex]"
        :id="`path-${taskIndex}-${pathIndex}`"
        type="text"
        class="border border-slate-200 rounded-md px-3 py-2"
      />
      <ActionButton
        @click="addPath(taskIndex)"
        :disabled="isAddPathDisabled[taskIndex]"
        >Add path</ActionButton
      >
    </fieldset>

    <ActionButton @click="addTask" :disabled="isAddTaskDisabled"
      >Add task</ActionButton
    >
  </div>
</template>
