# 🏎 AutoClásicos — Sistema de Gestión de Automóviles

Aplicación web para registrar, consultar, editar y eliminar vehículos de una base de datos. Incluye frontend, backend y base de datos, todo listo para correr con un solo comando.

---

## ✅ ¿Qué necesito tener instalado?

Solo necesitas **una sola herramienta**: **Docker Desktop**.

> Docker es un programa que permite correr aplicaciones completas sin instalar nada más (ni Python, ni Node.js, ni MySQL). Todo viene incluido.

### Instalar Docker Desktop

1. Entra a 👉 https://www.docker.com/products/docker-desktop/
2. Descarga la versión para tu sistema operativo (Windows, Mac o Linux)
3. Instálalo como cualquier programa
4. Ábrelo y espera a que el ícono de la ballena 🐳 en la barra de tareas deje de moverse — eso significa que está listo

---

## 🚀 Pasos para correr la aplicación

### Paso 1 — Descarga el proyecto

Tienes dos opciones:

**Opción A — Con Git (si lo tienes instalado):**
Abre una terminal (en Windows: busca "PowerShell" o "CMD") y escribe:
```bash
git clone https://github.com/romcode15/gestionAutosDB.git
cd gestionAutosDB
```

**Opción B — Sin Git:**
1. Ve a https://github.com/romcode15/gestionAutosDB
2. Haz clic en el botón verde **"Code"**
3. Selecciona **"Download ZIP"**
4. Descomprime el ZIP en una carpeta de tu computadora
5. Abre una terminal dentro de esa carpeta

---

### Paso 2 — Crea el archivo de configuración

Dentro de la carpeta del proyecto, crea un archivo llamado `.env` copiando el archivo de ejemplo.

**En Windows (PowerShell):**
```powershell
copy .env.example .env
```

**En Mac / Linux:**
```bash
cp .env.example .env
```

> No necesitas modificar nada en ese archivo. Los valores por defecto funcionan directamente.

---

### Paso 3 — Levanta la aplicación

Con Docker Desktop abierto y corriendo, ejecuta en la terminal:

```bash
docker compose up --build
```

Este comando va a:
- Descargar todo lo necesario automáticamente
- Construir el frontend y el backend
- Levantar la base de datos MySQL
- Conectar todo entre sí

⏳ **La primera vez tarda entre 3 y 5 minutos** dependiendo de tu conexión a internet. Las veces siguientes es mucho más rápido.

Cuando veas en la terminal algo como esto, ya está listo:

```
autosdb_backend   | INFO:     Application startup complete.
autosdb_frontend  | ... nginx started
```

---

### Paso 4 — Abre la aplicación

Abre tu navegador y entra a:

## 👉 http://localhost

Verás la aplicación con la lista de automóviles cargada desde la base de datos.

| ¿Qué quieres ver?        | URL                          |
|--------------------------|------------------------------|
| La aplicación web        | http://localhost             |
| La API del backend       | http://localhost:8000        |
| Documentación de la API  | http://localhost:8000/docs   |

---

## ⏹ ¿Cómo apago la aplicación?

En la misma terminal donde la levantaste, presiona:

```
Ctrl + C
```

Y luego ejecuta:

```bash
docker compose down
```

La próxima vez que quieras volver a usarla, solo ejecuta:

```bash
docker compose up
```

(sin `--build`, ya que solo se necesita la primera vez)

---

## ❓ Preguntas frecuentes

**¿Se pierden los datos al apagar?**
No. Los datos de la base de datos se guardan en un volumen de Docker y persisten entre reinicios. Solo se borran si ejecutas `docker compose down -v`.

**Me aparece un error que dice "port is already in use" en el puerto 3306**
Significa que tienes MySQL Server instalado localmente (por ejemplo con MySQL Workbench). No hay problema — el contenedor de Docker usa el puerto **3307** externamente para evitar ese conflicto. La aplicación funciona igual.

**Me aparece un error que dice "port is already in use" en el puerto 80**
Significa que tienes otro servidor web corriendo (IIS, Apache, otro Nginx). Ciérralo antes de levantar la aplicación.

**La terminal se quedó "colgada" mostrando logs**
Es normal, significa que la aplicación está corriendo. No cierres esa terminal mientras quieras usar la app.

**¿Necesito internet para usarla después de la primera vez?**
No. Una vez construida, la aplicación corre completamente sin internet.

**¿Los datos ya vienen cargados?**
Sí. El repositorio incluye un archivo `database/init.sql` con todos los datos. Docker lo importa automáticamente la primera vez que arranca.

---

## 🛠 Tecnologías utilizadas

| Capa       | Tecnología          |
|------------|---------------------|
| Frontend   | Vue 3 + Bootstrap 5 |
| Backend    | FastAPI (Python)    |
| Base de datos | MySQL 8.0        |
| Servidor web | Nginx             |
| Contenedores | Docker Compose   |
