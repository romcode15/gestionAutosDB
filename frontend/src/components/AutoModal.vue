<script setup>
import { ref, watch, computed } from 'vue'

const props = defineProps({
  show:      { type: Boolean, default: false },
  auto:      { type: Object,  default: null  },   // null = crear, objeto = editar
  catalogs:  { type: Object,  default: () => ({}) },
  loading:   { type: Boolean, default: false },
})
const emit = defineEmits(['save', 'close'])

// ── Formulario ────────────────────────────────────────────────────────────────
const empty = () => ({
  numero_motor_serie: '',
  price:          '',
  horsepower:     '',
  city_mpg:       '',
  highway_mpg:    '',
  num_doors:      '',
  id_marca:       '',
  id_carroceria:  '',
  id_combustible: '',
  id_motor:       '',
  id_riesgo:      '',
  id_perdida:     '',
})

const form   = ref(empty())
const errors = ref({})

const isEdit = computed(() => !!props.auto)
const title  = computed(() => isEdit.value ? '✏️  Editar Automóvil' : '🚗  Agregar Automóvil')

// Rellena el form cuando se abre en modo edición
watch(() => props.show, (val) => {
  errors.value = {}
  if (val && props.auto) {
    form.value = {
      numero_motor_serie: props.auto.numero_motor_serie ?? '',
      price:          props.auto.price          ?? '',
      horsepower:     props.auto.horsepower     ?? '',
      city_mpg:       props.auto.city_mpg       ?? '',
      highway_mpg:    props.auto.highway_mpg    ?? '',
      num_doors:      props.auto.num_doors      ?? '',
      id_marca:       props.auto.id_marca       ?? '',
      id_carroceria:  props.auto.id_carroceria  ?? '',
      id_combustible: props.auto.id_combustible ?? '',
      id_motor:       props.auto.id_motor       ?? '',
      id_riesgo:      props.auto.id_riesgo      ?? '',
      id_perdida:     props.auto.id_perdida     ?? '',
    }
  } else if (val) {
    form.value = empty()
  }
})

// ── Validación ────────────────────────────────────────────────────────────────
function validate() {
  const e = {}
  const serie = form.value.numero_motor_serie.trim()
  if (!serie)
    e.numero_motor_serie = 'El número de serie es obligatorio'
  else if (serie.length > 50)
    e.numero_motor_serie = 'Máximo 50 caracteres'
  else if (!/^[A-Za-z0-9\-_]+$/.test(serie))
    e.numero_motor_serie = 'Solo letras, números, guiones y guiones bajos'
  if (form.value.price !== '' && (isNaN(form.value.price) || Number(form.value.price) < 0))
    e.price = 'Debe ser un número positivo'
  if (form.value.horsepower !== '' && (isNaN(form.value.horsepower) || Number(form.value.horsepower) < 0))
    e.horsepower = 'Debe ser un número positivo'
  if (form.value.city_mpg !== '' && (isNaN(form.value.city_mpg) || Number(form.value.city_mpg) < 0))
    e.city_mpg = 'Debe ser un número positivo'
  if (form.value.highway_mpg !== '' && (isNaN(form.value.highway_mpg) || Number(form.value.highway_mpg) < 0))
    e.highway_mpg = 'Debe ser un número positivo'
  if (form.value.num_doors !== '' && (isNaN(form.value.num_doors) || ![2,3,4,5].includes(Number(form.value.num_doors))))
    e.num_doors = 'Valor válido: 2, 3, 4 o 5'
  errors.value = e
  return Object.keys(e).length === 0
}

function toNullable(v) {
  return v === '' || v === null || v === undefined ? null : Number(v)
}

function submit() {
  if (!validate()) return
  const payload = {
    numero_motor_serie: form.value.numero_motor_serie.trim(),
    price:          toNullable(form.value.price),
    horsepower:     toNullable(form.value.horsepower),
    city_mpg:       toNullable(form.value.city_mpg),
    highway_mpg:    toNullable(form.value.highway_mpg),
    num_doors:      toNullable(form.value.num_doors),
    id_marca:       toNullable(form.value.id_marca),
    id_carroceria:  toNullable(form.value.id_carroceria),
    id_combustible: toNullable(form.value.id_combustible),
    id_motor:       toNullable(form.value.id_motor),
    id_riesgo:      toNullable(form.value.id_riesgo),
    id_perdida:     toNullable(form.value.id_perdida),
  }
  emit('save', payload)
}
</script>

<template>
  <Teleport to="body">
    <div v-if="show" class="modal-backdrop-custom" @click.self="emit('close')">
      <div class="modal-box">

        <!-- Header -->
        <div class="modal-header-classic">
          <h5>{{ title }}</h5>
          <button class="modal-close" @click="emit('close')" :disabled="loading">✕</button>
        </div>

        <!-- Body -->
        <div class="modal-body-classic">

          <!-- Sección: Datos generales -->
          <p class="form-section-title">📋 Datos generales</p>

          <!-- Número de serie — campo completo, destacado -->
          <div class="mb-3">
            <label class="form-label-classic">
              🔑 Número de serie del motor
              <span style="color:var(--rust)">*</span>
            </label>
            <input
              v-model="form.numero_motor_serie"
              type="text"
              maxlength="50"
              :class="['form-control-classic', errors.numero_motor_serie ? 'is-invalid' : '']"
              placeholder="Ej: MOTOR-2024-ABC123"
              style="font-family: 'Courier New', monospace; letter-spacing: 1px; text-transform: uppercase"
              @input="form.numero_motor_serie = form.numero_motor_serie.toUpperCase()"
            />
            <p v-if="errors.numero_motor_serie" class="invalid-feedback-classic">{{ errors.numero_motor_serie }}</p>
            <p v-else style="font-size:.75rem;color:var(--chrome-dark);margin-top:.25rem">
              Identificador único del vehículo · Solo letras, números, guiones y guiones bajos
            </p>
          </div>

          <div class="form-grid">
            <!-- Marca -->
            <div>
              <label class="form-label-classic">Marca</label>
              <select v-model="form.id_marca" class="form-select-classic">
                <option value="">— Seleccionar —</option>
                <option v-for="m in catalogs.marcas" :key="m.id_marca" :value="m.id_marca">
                  {{ m.nombre }}
                </option>
              </select>
            </div>
            <!-- Carrocería -->
            <div>
              <label class="form-label-classic">Carrocería</label>
              <select v-model="form.id_carroceria" class="form-select-classic">
                <option value="">— Seleccionar —</option>
                <option v-for="c in catalogs.carrocerias" :key="c.id_carroceria" :value="c.id_carroceria">
                  {{ c.tipo }}
                </option>
              </select>
            </div>
            <!-- Combustible -->
            <div>
              <label class="form-label-classic">Combustible</label>
              <select v-model="form.id_combustible" class="form-select-classic">
                <option value="">— Seleccionar —</option>
                <option v-for="c in catalogs.combustibles" :key="c.id_combustible" :value="c.id_combustible">
                  {{ c.tipo }}
                </option>
              </select>
            </div>
            <!-- Puertas -->
            <div>
              <label class="form-label-classic">N° de puertas</label>
              <input
                v-model="form.num_doors"
                type="number" min="2" max="5"
                :class="['form-control-classic', errors.num_doors ? 'is-invalid' : '']"
                placeholder="2 – 5"
              />
              <p v-if="errors.num_doors" class="invalid-feedback-classic">{{ errors.num_doors }}</p>
            </div>
          </div>

          <!-- Sección: Rendimiento -->
          <p class="form-section-title">⚡ Rendimiento</p>
          <div class="form-grid">
            <!-- Precio -->
            <div>
              <label class="form-label-classic">Precio (USD)</label>
              <input
                v-model="form.price"
                type="number" min="0" step="0.01"
                :class="['form-control-classic', errors.price ? 'is-invalid' : '']"
                placeholder="Ej: 15000"
              />
              <p v-if="errors.price" class="invalid-feedback-classic">{{ errors.price }}</p>
            </div>
            <!-- Caballos de fuerza -->
            <div>
              <label class="form-label-classic">Caballos de fuerza (HP)</label>
              <input
                v-model="form.horsepower"
                type="number" min="0"
                :class="['form-control-classic', errors.horsepower ? 'is-invalid' : '']"
                placeholder="Ej: 110"
              />
              <p v-if="errors.horsepower" class="invalid-feedback-classic">{{ errors.horsepower }}</p>
            </div>
            <!-- City MPG -->
            <div>
              <label class="form-label-classic">Consumo ciudad (MPG)</label>
              <input
                v-model="form.city_mpg"
                type="number" min="0"
                :class="['form-control-classic', errors.city_mpg ? 'is-invalid' : '']"
                placeholder="Ej: 21"
              />
              <p v-if="errors.city_mpg" class="invalid-feedback-classic">{{ errors.city_mpg }}</p>
            </div>
            <!-- Highway MPG -->
            <div>
              <label class="form-label-classic">Consumo carretera (MPG)</label>
              <input
                v-model="form.highway_mpg"
                type="number" min="0"
                :class="['form-control-classic', errors.highway_mpg ? 'is-invalid' : '']"
                placeholder="Ej: 27"
              />
              <p v-if="errors.highway_mpg" class="invalid-feedback-classic">{{ errors.highway_mpg }}</p>
            </div>
          </div>

          <!-- Sección: Motor y riesgo -->
          <p class="form-section-title">🔧 Motor y clasificación</p>
          <div class="form-grid">
            <!-- Motor -->
            <div>
              <label class="form-label-classic">Motor</label>
              <select v-model="form.id_motor" class="form-select-classic">
                <option value="">— Seleccionar —</option>
                <option v-for="m in catalogs.motores" :key="m.id_motor" :value="m.id_motor">
                  {{ m.engine_type }} – {{ m.num_cylinders }} cil. ({{ m.engine_size }} cc)
                </option>
              </select>
            </div>
            <!-- Riesgo -->
            <div>
              <label class="form-label-classic">Nivel de riesgo</label>
              <select v-model="form.id_riesgo" class="form-select-classic">
                <option value="">— Seleccionar —</option>
                <option v-for="r in catalogs.riesgos" :key="r.id_riesgo" :value="r.id_riesgo">
                  Nivel {{ r.nivel }}
                </option>
              </select>
            </div>
            <!-- Pérdida -->
            <div>
              <label class="form-label-classic">Pérdida normalizada</label>
              <select v-model="form.id_perdida" class="form-select-classic">
                <option value="">— Seleccionar —</option>
                <option v-for="p in catalogs.perdidas" :key="p.id_perdida" :value="p.id_perdida">
                  {{ p.valor }}
                </option>
              </select>
            </div>
          </div>

        </div><!-- /body -->

        <!-- Footer -->
        <div class="modal-footer-classic">
          <button class="btn-classic btn-classic-sm" style="background:var(--chrome-dark)" @click="emit('close')" :disabled="loading">
            Cancelar
          </button>
          <button class="btn-classic btn-classic-sm" @click="submit" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-1"></span>
            {{ loading ? 'Guardando…' : (isEdit ? '💾 Guardar cambios' : '➕ Agregar auto') }}
          </button>
        </div>

      </div>
    </div>
  </Teleport>
</template>
