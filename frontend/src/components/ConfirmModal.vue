<script setup>
defineProps({
  show:    { type: Boolean, default: false },
  message: { type: String,  default: '¿Estás seguro de que deseas eliminar este registro?' },
  loading: { type: Boolean, default: false },
})
const emit = defineEmits(['confirm', 'cancel'])
</script>

<template>
  <Teleport to="body">
    <div v-if="show" class="modal-backdrop-custom" @click.self="emit('cancel')">
      <div class="confirm-box">
        <div class="modal-body-classic text-center py-4">
          <div class="confirm-icon">🗑️</div>
          <h5 class="fw-bold mb-2" style="color:var(--charcoal)">Confirmar eliminación</h5>
          <p class="text-muted mb-0" style="font-size:.92rem">{{ message }}</p>
        </div>
        <div class="modal-footer-classic justify-content-center">
          <button class="btn-classic btn-delete btn-classic-sm" :disabled="loading" @click="emit('confirm')">
            <span v-if="loading" class="spinner-border spinner-border-sm me-1"></span>
            {{ loading ? 'Eliminando…' : '🗑 Eliminar' }}
          </button>
          <button class="btn-classic btn-classic-sm" style="background:var(--chrome-dark)" :disabled="loading" @click="emit('cancel')">
            Cancelar
          </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>
