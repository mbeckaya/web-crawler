<script setup lang="ts">
import { computed } from "vue";
import { Field, FieldArray, useFieldArray, useForm } from "vee-validate";
import type { Task } from "../types/task.ts";
import FormLabel from "./FormLabel.vue";
import FormInput from "./FormInput.vue";
import ActionButton from "./ActionButton.vue";

const MAX_TASKS = 5;
const MAX_PATHS = 10;

type TaskFormValues = {
  tasks: Task[];
};

const { handleSubmit } = useForm<TaskFormValues>({
  initialValues: {
    tasks: [{ domain: "", paths: ["/"] }],
  },
});
const { fields: taskFields, push: pushTask } = useFieldArray<Task>("tasks");

const isAddTaskDisabled = computed(
  () => taskFields.value.length >= MAX_TASKS,
);

const validateDomain = (value: unknown) =>
  (typeof value === "string" && Boolean(value.trim())) ||
  "Domain is required.";
const validatePath = (value: unknown) =>
  (typeof value === "string" && Boolean(value.trim())) || "Path is required.";

function addTask() {
  pushTask({ domain: "", paths: ["/"] });
}

const crawlNow = handleSubmit((values) => {
  console.log("crawlNow");
  console.log(values.tasks);
});
</script>

<template>
  <form @submit="crawlNow">
    <fieldset v-for="(task, taskIndex) in taskFields" :key="task.key">
      <legend>Task: {{ taskIndex + 1 }}</legend>

      <FormLabel
        :html-id="`domain-${taskIndex}`"
        caption="Domain"
        :is-required="true"
      />
      <Field
        :name="`tasks[${taskIndex}].domain`"
        :rules="validateDomain"
        v-slot="{ componentField, errorMessage }"
      >
        <FormInput
          v-bind="componentField"
          :id="`domain-${taskIndex}`"
          :aria-invalid="Boolean(errorMessage)"
          :aria-describedby="
            errorMessage ? `domain-error-${taskIndex}` : undefined
          "
        />
        <p
          v-if="errorMessage"
          :id="`domain-error-${taskIndex}`"
          class="text-red-600"
        >
          {{ errorMessage }}
        </p>
      </Field>

      <FormLabel
        :html-id="`path-${taskIndex}`"
        caption="Paths"
        :is-required="true"
      />
      <FieldArray
        :name="`tasks[${taskIndex}].paths`"
        v-slot="{ fields: paths, push: pushPath }"
      >
        <div v-for="(_, pathIndex) in paths" :key="paths[pathIndex].key">
          <Field
            :name="`tasks[${taskIndex}].paths[${pathIndex}]`"
            :rules="validatePath"
            v-slot="{ componentField, errorMessage }"
          >
            <FormInput
              v-bind="componentField"
              :id="`path-${taskIndex}-${pathIndex}`"
              :aria-invalid="Boolean(errorMessage)"
              :aria-describedby="
                errorMessage
                  ? `path-error-${taskIndex}-${pathIndex}`
                  : undefined
              "
            />
            <p
              v-if="errorMessage"
              :id="`path-error-${taskIndex}-${pathIndex}`"
              class="text-red-600"
            >
              {{ errorMessage }}
            </p>
          </Field>
        </div>
        <ActionButton
          @click="pushPath('/')"
          :disabled="paths.length >= MAX_PATHS"
        >
          Add path
        </ActionButton>
      </FieldArray>
    </fieldset>
    <ActionButton @click="addTask" :disabled="isAddTaskDisabled">
      Add task
    </ActionButton>

    <ActionButton type="submit">Crawl now</ActionButton>
  </form>
</template>
