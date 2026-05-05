<script setup>
import { ref, computed, onMounted } from 'vue'
import api from './api.js'
import ToastContainer from './components/ToastContainer.vue'
import AutoModal      from './components/AutoModal.vue'
import ConfirmModal   from './components/ConfirmModal.vue'

// ── Estado principal ──────────────────────────────────────────────────────────
const autos    = ref([])
const loading  = ref(true)
const search   = ref('')

// Catálogos
const catalogs = ref({ marcas: [], carrocerias: [], combustibles: [], motores: [], riesgos: [], perdidas: [] })

// Modal auto
const showModal   = ref(false)
const editingAuto = ref(null)
const savingAuto  = ref(false)

// Modal confirmación
const showConfirm   = ref(false)
const deletingId    = ref(null)
const deletingAuto  = ref(null)
const deletingLoad  = ref(false)

// Toasts
const toasts = ref([])
let toastId  = 0

// Paginación
const page     = ref(1)
const pageSize = 15

// ── Helpers ───────────────────────────────────────────────────────────────────
function toast(message, type = 'success') {
  const id = ++toastId
  toasts.value.push({ id, message, type })
  setTimeout(() => { toasts.value = toasts.value.filter(t => t.id !== id) }, 3500)
}

function fmt(val, prefix = '') {
  if (val === null || val === undefined) return '—'
  return prefix + Number(val).toLocaleString('es-MX')
}

// ── Carga de datos ────────────────────────────────────────────────────────────
async function loadAll() {
  loading.value = true
  try {
    const [
      autosRes, marcasRes, carroceriasRes,
      combustiblesRes, motoresRes, riesgosRes, perdidasRes
    ] = await Promise.all([
      api.getAutos(),
      api.getMarcas(),
      api.getCarrocerias(),
      api.getCombustibles(),
      api.getMotores(),
      api.getRiesgos(),
      api.getPerdidas(),
    ])
    autos.value    = autosRes.data
    catalogs.value = {
      marcas:       marcasRes.data,
      carrocerias:  carroceriasRes.data,
      combustibles: combustiblesRes.data,
      motores:      motoresRes.data,
      riesgos:      riesgosRes.data,
      perdidas:     perdidasRes.data,
    }
  } catch {
    toast('Error al cargar los datos del servidor', 'error')
  } finally {
    loading.value = false
  }
}

onMounted(loadAll)

// ── Filtro y paginación ───────────────────────────────────────────────────────
const filtered = computed(() => {
  const q = search.value.toLowerCase().trim()
  if (!q) return autos.value
  return autos.value.filter(a => {
    const marca  = a.marca?.nombre?.toLowerCase() ?? ''
    const tipo   = a.carroceria?.tipo?.toLowerCase() ?? ''
    const comb   = a.combustible?.tipo?.toLowerCase() ?? ''
    const price  = String(a.price ?? '')
    const serie  = a.numero_motor_serie?.toLowerCase() ?? ''
    return marca.includes(q) || tipo.includes(q) || comb.includes(q) || price.includes(q) || serie.includes(q)
  })
})

const totalPages = computed(() => Math.max(1, Math.ceil(filtered.value.length / pageSize)))

const paginated = computed(() => {
  const start = (page.value - 1) * pageSize
  return filtered.value.slice(start, start + pageSize)
})

const pageNumbers = computed(() => {
  const total = totalPages.value
  const cur   = page.value
  const delta = 2
  const range = []
  for (let i = Math.max(1, cur - delta); i <= Math.min(total, cur + delta); i++) range.push(i)
  return range
})

function goPage(p) {
  if (p >= 1 && p <= totalPages.value) page.value = p
}

// Resetear página al buscar
function onSearch() { page.value = 1 }

// ── CRUD ──────────────────────────────────────────────────────────────────────
function openCreate() {
  editingAuto.value = null
  showModal.value   = true
}

function openEdit(auto) {
  editingAuto.value = auto
  showModal.value   = true
}

async function saveAuto(payload) {
  savingAuto.value = true
  try {
    if (editingAuto.value) {
      await api.updateAuto(editingAuto.value.id_auto, payload)
      toast('✔ Auto actualizado correctamente')
    } else {
      await api.createAuto(payload)
      toast('✔ Auto registrado correctamente')
    }
    showModal.value = false
    await loadAll()
  } catch (err) {
    const msg = err.response?.data?.detail ?? 'Error al guardar el auto'
    toast(msg, 'error')
  } finally {
    savingAuto.value = false
  }
}

function askDelete(auto) {
  deletingId.value   = auto.id_auto
  deletingAuto.value = auto
  showConfirm.value  = true
}

async function confirmDelete() {
  deletingLoad.value = true
  try {
    await api.deleteAuto(deletingId.value)
    toast('🗑 Auto eliminado correctamente')
    showConfirm.value = false
    await loadAll()
  } catch {
    toast('Error al eliminar el auto', 'error')
  } finally {
    deletingLoad.value = false
  }
}

// ── Helpers de display ────────────────────────────────────────────────────────
function riesgoLabel(nivel) {
  if (nivel === null || nivel === undefined) return { text: '—', cls: '' }
  const n = Number(nivel)
  if (n <= -2) return { text: `${n} ⬇`, cls: 'text-success fw-bold' }
  if (n >= 2)  return { text: `${n} ⬆`, cls: 'text-danger fw-bold' }
  return { text: String(n), cls: 'text-warning fw-bold' }
}
</script>

<template>
  <!-- Toasts -->
  <ToastContainer :toasts="toasts" />

  <!-- Modal auto -->
  <AutoModal
    :show="showModal"
    :auto="editingAuto"
    :catalogs="catalogs"
    :loading="savingAuto"
    @save="saveAuto"
    @close="showModal = false"
  />

  <!-- Modal confirmación -->
  <ConfirmModal
    :show="showConfirm"
    :message="`¿Eliminar el auto #${deletingId} (${deletingAuto?.marca?.nombre ?? 'Sin marca'})?  Esta acción no se puede deshacer.`"
    :loading="deletingLoad"
    @confirm="confirmDelete"
    @cancel="showConfirm = false"
  />

  <!-- ── Navbar ── -->
  <nav class="navbar-classic">
    <div class="d-flex align-items-center gap-3">
      <span class="navbar-brand">
        <span class="brand-icon">🏎</span>
        AutoClásicos
      </span>
      <span class="nav-subtitle d-none d-md-block">Sistema de gestión</span>
    </div>
  </nav>

  <!-- ── Hero ── -->
  <div class="hero-banner">
    <h1>Colección de Automóviles</h1>
    <div class="hero-divider"></div>
    <p>Gestión de flota de Autos clásicos</p>
  </div>

  <!-- ── Contenido principal ── -->
  <main class="main-content">

    <!-- Toolbar -->
    <div class="toolbar">
      <div class="search-wrap">
        <span class="search-icon">🔍</span>
        <input
          v-model="search"
          @input="onSearch"
          type="text"
          placeholder="Buscar por serie, marca, carrocería, combustible…"
        />
      </div>
      <span class="record-count">
        {{ filtered.length }} registro{{ filtered.length !== 1 ? 's' : '' }} encontrado{{ filtered.length !== 1 ? 's' : '' }}
      </span>
      <button class="btn-classic" @click="openCreate">
        ➕ Agregar Auto
      </button>
    </div>

    <!-- Loading -->
    <div v-if="loading" class="loading-overlay">
      <div class="spinner-classic"></div>
      <p>Cargando colección…</p>
    </div>

    <!-- Tabla -->
    <div v-else-if="filtered.length > 0" class="table-wrapper">
      <table class="table-classic">
        <thead>
          <tr>
            <th>#</th>
            <th>N° Serie</th>
            <th>Marca</th>
            <th>Carrocería</th>
            <th>Combustible</th>
            <th>Puertas</th>
            <th>HP</th>
            <th>Ciudad MPG</th>
            <th>Carretera MPG</th>
            <th>Riesgo</th>
            <th>Precio</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="a in paginated" :key="a.id_auto">
            <td style="color:var(--chrome-dark);font-size:.8rem">{{ a.id_auto }}</td>
            <td>
              <span style="font-family:'Courier New',monospace;font-size:.78rem;background:var(--parchment);padding:.15rem .5rem;border-radius:4px;letter-spacing:.5px;color:var(--charcoal-2)">
                {{ a.numero_motor_serie }}
              </span>
            </td>
            <td>
              <span v-if="a.marca" class="badge-marca">{{ a.marca.nombre }}</span>
              <span v-else style="color:var(--chrome-dark)">—</span>
            </td>
            <td>
              <span v-if="a.carroceria" class="badge-tipo">{{ a.carroceria.tipo }}</span>
              <span v-else>—</span>
            </td>
            <td>{{ a.combustible?.tipo ?? '—' }}</td>
            <td style="text-align:center">{{ a.num_doors ?? '—' }}</td>
            <td style="text-align:center">{{ a.horsepower ?? '—' }}</td>
            <td style="text-align:center">{{ a.city_mpg ?? '—' }}</td>
            <td style="text-align:center">{{ a.highway_mpg ?? '—' }}</td>
            <td>
              <span :class="riesgoLabel(a.riesgo?.nivel).cls">
                {{ riesgoLabel(a.riesgo?.nivel).text }}
              </span>
            </td>
            <td class="price-cell">{{ a.price != null ? '$' + fmt(a.price) : '—' }}</td>
            <td>
              <div class="actions-cell">
                <button class="btn-classic btn-edit btn-classic-sm" @click="openEdit(a)" title="Editar">
                  ✏️ Editar
                </button>
                <button class="btn-classic btn-delete btn-classic-sm" @click="askDelete(a)" title="Eliminar">
                  🗑
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Empty state -->
    <div v-else class="empty-state">
      <div class="empty-icon">🚗</div>
      <p>No se encontraron automóviles{{ search ? ' con ese criterio de búsqueda' : '' }}.</p>
      <button v-if="!search" class="btn-classic mt-3" @click="openCreate">➕ Agregar el primero</button>
    </div>

    <!-- Paginación -->
    <div v-if="!loading && totalPages > 1" class="pagination-classic">
      <button class="page-btn" :disabled="page === 1" @click="goPage(1)">«</button>
      <button class="page-btn" :disabled="page === 1" @click="goPage(page - 1)">‹</button>
      <button
        v-for="n in pageNumbers" :key="n"
        :class="['page-btn', n === page ? 'active' : '']"
        @click="goPage(n)"
      >{{ n }}</button>
      <button class="page-btn" :disabled="page === totalPages" @click="goPage(page + 1)">›</button>
      <button class="page-btn" :disabled="page === totalPages" @click="goPage(totalPages)">»</button>
    </div>

  </main>

  <!-- ── Footer ── -->
  <footer class="footer-classic">
    <div class="ornament">✦ ✦ ✦</div>
    AutoClásicos &copy; {{ new Date().getFullYear() }} · Desarrollado con
    <span>Vue 3</span> + <span>FastAPI</span>
  </footer>
</template>
