<script setup>
defineProps({
  toasts: { type: Array, default: () => [] },
})
</script>

<template>
  <div class="toast-container-custom">
    <div
      v-for="t in toasts"
      :key="t.id"
      :class="['toast-classic', t.type]"
    >
      <span class="toast-icon">{{ t.type === 'success' ? '✔' : '✖' }}</span>
      {{ t.message }}
    </div>
  </div>
</template>
