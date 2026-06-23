# SISTEMA DE TUTORÍA UNIVERSITARIA UPT — ESPECIFICACIÓN COMPLETA

> Documento lenguaje-agnóstico para recrear el sistema en cualquier stack tecnológico.

---

## 1. VISIÓN GENERAL

Sistema de escritorio para tutores universitarios de la Universidad Privada de Tacna (UPT). Permite gestionar estudiantes, cursos, notas por unidad con sub-notas ponderadas, navegación académica entre docentes y cursos, y un dashboard de resumen ejecutivo.

**Flujo principal:**
```
Login → CAPTCHA → Verificación de correo → Dashboard (ventana principal)
                                                ├── Estudiantes
                                                ├── Detalle Estudiante
                                                ├── Módulo Académico
                                                └── Desarrollador
```

---

## 2. ARQUITECTURA

### 2.1 Componentes

| Componente | Descripción |
|------------|-------------|
| **Login** | Ventana de autenticación con CAPTCHA matemático |
| **VerificationDialog** | Diálogo modal de verificación por código de 6 dígitos |
| **DashboardWindow** | Ventana principal (Tk root). Header + Sidebar + Content |
| **EstudiantesWindow** | Listado de estudiantes con filtros en cascada y Treeview |
| **DetalleEstudiante** | Ficha individual del estudiante con notas por unidad |
| **AcademicoWindow** | Consulta académica por curso o por docente |
| **DesarrolladorWindow** | Selector de unidad de simulación |

### 2.2 Patrón de navegación

- `DashboardWindow` es la ventana raíz (extiende Tk).
- Los demás módulos se abren como `Toplevel` (ventanas hijas).
- Cada `Toplevel` recibe `parent` (que es `DashboardWindow`) y almacena `self.main = parent`.
- `self.main.sim_unidad` es la unidad de simulación global (1, 2 o 3).
- Para cerrar sesión: destruir DashboardWindow, volver a crear Login.

### 2.3 Base de datos

- SQLite (archivo local `sistema.db` junto al script).
- Migraciones automáticas al inicio: si faltan columnas, se agregan con `ALTER TABLE ADD COLUMN`.
- Si la tabla `unidades` no existe, se eliminan y recrean las tablas dependientes.
- Si no hay datos de estudiantes o usuarios, se ejecuta seed automático.

---

## 3. ESQUEMA DE BASE DE DATOS

### 3.1 Tabla `usuarios`

```sql
CREATE TABLE usuarios (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    email      TEXT UNIQUE NOT NULL,
    password   TEXT NOT NULL,              -- SHA-256 hash
    nombre     TEXT NOT NULL DEFAULT '',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Usuario por defecto:**
- email: `navi@virtual.upt.pe`
- password: `123` (almacenado como hash SHA-256)
- nombre: `Navi`

### 3.2 Tabla `estudiantes`

```sql
CREATE TABLE estudiantes (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    codigo TEXT UNIQUE NOT NULL,           -- Formato: E1001, E1002, ...
    ciclo  INTEGER NOT NULL DEFAULT 1     -- 1-10
);
```

**Regla:** Cada estudiante pertenece a un solo ciclo y solo cursa materias de ese ciclo.

### 3.3 Tabla `cursos`

```sql
CREATE TABLE cursos (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    ciclo  INTEGER NOT NULL               -- 1-10
);
```

**Regla:** 6 cursos por ciclo, 10 ciclos = 60 cursos totales.

### 3.4 Tabla `secciones`

```sql
CREATE TABLE secciones (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    curso_id  INTEGER NOT NULL,           -- FK → cursos.id
    seccion   TEXT NOT NULL,              -- "A" o "B"
    profesor  TEXT NOT NULL,
    FOREIGN KEY (curso_id) REFERENCES cursos(id)
);
```

**Regla:** Cada curso tiene 1 o 2 secciones (A y/o B), cada sección con 1 profesor.

### 3.5 Tabla `notas`

```sql
CREATE TABLE notas (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    estudiante_id  INTEGER NOT NULL,      -- FK → estudiantes.id
    seccion_id     INTEGER NOT NULL,      -- FK → secciones.id
    FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
    FOREIGN KEY (seccion_id) REFERENCES secciones(id)
);
```

**Regla:** Cada fila representa la inscripción de un estudiante en un curso (sección). Un estudiante tiene 6 filas (uno por cada curso de su ciclo).

### 3.6 Tabla `unidades`

```sql
CREATE TABLE unidades (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    nota_id        INTEGER NOT NULL,      -- FK → notas.id
    unidad         INTEGER NOT NULL CHECK(unidad IN (1,2,3)),
    actitudinal    REAL NOT NULL DEFAULT 0,
    procedimental  REAL NOT NULL DEFAULT 0,
    examen         REAL NOT NULL DEFAULT 0,
    promedio       REAL NOT NULL DEFAULT 0,  -- Calculado
    FOREIGN KEY (nota_id) REFERENCES notas(id)
);
```

**Regla:** Cada nota tiene 3 unidades. Cada unidad tiene 3 sub-notas y un promedio ponderado.

### 3.7 Fórmula de promedio

```
promedio = actitudinal × 0.10 + procedimental × 0.30 + examen × 0.50
```

- actitudinal: 10% del promedio
- procedimental: 30% del promedio
- examen: 50% del promedio
- Todos los valores en escala 0-20

### 3.8 Diagrama relacional

```
usuarios (1) ── (N) [no hay relación directa, es tabla de login]

estudiantes (1) ── (N) notas
secciones   (1) ── (N) notas
cursos      (1) ── (N) secciones
notas       (1) ── (N) unidades
```

---

## 4. DATOS SEMILLA (SEED DATA)

### 4.1 Profesores (11 total)

| Profesor | Secciones |
|----------|-----------|
| Juan Pérez | Ciclos 1-3 (Matemática) |
| María López | Ciclos 1-2 (Comunicación) |
| Carlos Ruiz | Ciclos 1-5, 9 (Programación) |
| Pedro Gómez | Ciclos 1, 3, 5, 7, 8, 9, 10 |
| Ana Torres | Ciclos 1, 3, 4, 6, 7, 10 |
| Laura Méndez | Ciclos 1-10 (Inglés) |
| Luis Vega | Ciclos 2-4, 7, 9 |
| Diego Silva | Ciclos 2, 4, 5, 6, 8, 9 |
| Rosa Medina | Ciclos 4-10 |
| Mario López | Ciclos 5-10 |
| Sofía Rivas | Ciclos 7-10 |

### 4.2 Cursos por ciclo (60 cursos total, 6 por ciclo)

| Ciclo | Cursos |
|-------|--------|
| 1 | Matemática Básica, Comunicación I, Introducción a la Programación, Metodología del Estudio, Fundamentos de Ingeniería, Inglés I |
| 2 | Matemática I, Comunicación II, Programación I, Física General, Estadística Descriptiva, Inglés II |
| 3 | Matemática II, Base de Datos I, Programación II, Estructuras de Datos, Física Aplicada, Inglés III |
| 4 | Base de Datos II, Programación III, Sistemas Operativos, Redes I, Investigación Operativa, Inglés IV |
| 5 | Ingeniería de Software I, Programación Web, Redes II, Arquitectura de Computadoras, Estadística Inferencial, Inglés V |
| 6 | Ingeniería de Software II, Desarrollo Móvil, Inteligencia de Negocios, Seguridad Informática, Gestión de TI, Ética Profesional |
| 7 | Inteligencia Artificial, Desarrollo Cloud, Auditoría de Sistemas, Calidad de Software, Formulación de Proyectos, Inglés VI |
| 8 | Compiladores, Big Data, Machine Learning, Desarrollo DevOps, Gestión de Proyectos TI, Legislación Informática |
| 9 | Taller de Proyectos I, Robótica, Ciberseguridad Avanzada, Sistemas Distribuidos, Visión por Computadora, Desarrollo Ágil |
| 10 | Taller de Proyectos II, Blockchain, Computación Cuántica, Proyecto de Tesis, Dirección de TI, Prácticas Preprofesionales |

### 4.3 Estudiantes (100 total, 10 por ciclo)

- Codificación: `E1001` a `E1100`
- Distribución: 10 estudiantes por ciclo (ciclo = `indice // 10 + 1`)
- Cada estudiante cursa los 6 cursos de su ciclo (inscripción completa)
- Notas generadas aleatoriamente con semilla fija (`seed = 42`) para datos reproducibles
- Rango de notas: 5.0 a 20.0 para actitudinal, procedimental y examen

### 4.4 Secciones

- Si un curso tiene 1 profesor → Sección A
- Si un curso tiene 2 profesores → Secciones A y B
- Cada estudiante se asigna a una sección aleatoria por curso

---

## 5. MÓDULO: LOGIN

### 5.1 Ventana

- Tamaño fijo: 420×370
- Título: "Sistema - Iniciar Sesión"
- No redimensionable

### 5.2 Campos

| Campo | Tipo | Descripción |
|-------|------|-------------|
| Correo electrónico | Entry (texto) | Default: `navi@virtual.upt.pe` |
| Contraseña | Entry (password) | Default: `123`, show=`*` |
| CAPTCHA | Entry (numérico) | Respuesta a suma de dos números |

### 5.3 CAPTCHA

- Genera dos números aleatorios entre 1 y 20
- Muestra pregunta: "¿Cuánto es {a} + {b}?"
- Botón ↻ para regenerar CAPTCHA
- Se regenera automáticamente tras error

### 5.4 Validación

1. Campos vacíos → error "Completa todos los campos"
2. CAPTCHA no numérico → error "CAPTCHA inválido"
3. CAPTCHA incorrecto → error "CAPTCHA incorrecto" + regenerar
4. Credenciales incorrectas → error "Credenciales incorrectas" + regenerar CAPTCHA
5. Todo correcto → ocultar login, mostrar VerificationDialog

### 5.5 Autenticación

- Hash SHA-256 de la contraseña ingresada
- Comparar con hash almacenado en BD
- Si coincide: retornar `(id, email, nombre)` del usuario

---

## 6. MÓDULO: VERIFICACIÓN DE CORREO

### 6.1 Diálogo modal

- Tamaño: 380×200
- Centrado en pantalla
- Siempre visible (topmost)
- No redimensionable
- Título: "Verificación de Correo"

### 6.2 Flujo

1. Generar código aleatorio de 6 dígitos (100000-999999)
2. Mostrar en consola: `[SIMULACIÓN] Código enviado a {email}: {code}`
3. Mostrar mensaje: "Se ha enviado un código de 6 dígitos a: {email}"
4. Campo de entrada para el código
5. Botón "Verificar"
6. Enter en el campo ejecuta verificación

### 6.3 Validación

- Código correcto → destruir diálogo, destruir login, crear DashboardWindow
- Código incorrecto → error, limpiar campo, reenfocar
- Cerrar ventana → destruir diálogo y login (cancelar)

---

## 7. MÓDULO: DASHBOARD (VENTANA PRINCIPAL)

### 7.1 Estructura

```
┌─────────────────────────────────────────────────────────┐
│  Header: "Sistema de Tutoría UPT" | Nombre (correo) | [Cerrar Sesión] │
├───────────┬─────────────────────────────────────────────┤
│  Sidebar  │  Content Area                               │
│           │                                             │
│ Dashboard │  ┌─────────────────────────────────────┐    │
│ Estudiantes│ │ Alerta (si hay críticos)             │    │
│ Académico │ ├─────────────────────────────────────┤    │
│ Desarroll.│ │ Stats: Total | Riesgo | Crítico | Cursos│   │
│           │ ├─────────────────────────────────────┤    │
│ Simulación│ │ Estudiantes en Riesgo  │ Actividad   │    │
│ [U1/U2/U3]│ │ (Tabla Top 10)         │ Reciente    │    │
│           │ └─────────────────────────────────────┘    │
└───────────┴─────────────────────────────────────────────┘
```

### 7.2 Header

- Título del sistema a la izquierda
- Nombre y correo del usuario autenticado
- Botón "Cerrar Sesión" a la derecha
- Separador horizontal debajo

### 7.3 Sidebar

- Ancho fijo: 180px
- Botones de navegación (abren Toplevel):
  - **Dashboard** → refresca el contenido del area principal
  - **Estudiantes** → abre EstudiantesWindow
  - **Módulo Académico** → abre AcademicoWindow
  - **Desarrollador** → abre DesarrolladorWindow
- Separador horizontal
- Sección "Simulación":
  - Label "Simulación"
  - Combobox con opciones: Unidad 1, Unidad 2, Unidad 3
  - Cambia `self.sim_unidad` (afecta qué unidad se muestra)

### 7.4 Content: Alerta

- Solo se muestra si hay estudiantes con promedio < 10
- Fondo rojo claro (#FEE2E2), texto rojo oscuro (#991B1B)
- Mensaje: "Tienes {N} estudiante(s) en situación crítica que requieren atención inmediata."

### 7.5 Content: Stats Cards

4 tarjetas en fila:

| Tarjeta | Fórmula | Color |
|---------|---------|-------|
| Total Estudiantes | `COUNT(estudiantes)` | Azul |
| En Riesgo (<12) | `COUNT(DISTINCT estudiantes con any promedio < 12)` | Naranja |
| Crítico (<10) | `COUNT(DISTINCT estudiantes con any promedio < 10)` | Rojo |
| Cursos Activos | `COUNT(cursos)` | Verde |

### 7.6 Content: Estudiantes en Riesgo

- Tabla Treeview con columnas:
  - Código | Nombre | Ciclo | Curso con menor promedio | Promedio | Riesgo
- Datos: Top 10 estudiantes con el promedio más bajo
- Query: Buscar el promedio mínimo por estudiante por curso, filtrar `< 14`, ordenar ascendente
- Coloreado de filas por nivel de riesgo:
  - Crítico (promedio < 10): fondo rojo claro #FEE2E2
  - Alto (promedio 10-12): fondo naranja claro #FFEDD5
  - Moderado (promedio 12-14): fondo amarillo claro #FEF3C7
- Botón "Ver Ficha del Estudiante" → abre DetalleEstudiante con el estudiante seleccionado

### 7.7 Content: Actividad Reciente

- Lista simulada (datos hardcodeados para demostración):
  - "Entrevista completada - Ana Lopez (Matematica Basica)"
  - "Justificacion revisada - Carlos Mendoza (Comunicacion I)"
  - "Seguimiento registrado - Maria Garcia (Programacion I)"
  - "Entrevista programada - Jose Torres (Fisica General)"
  - "Acuerdo de seguimiento - Lucia Fernandez (Redes I)"

### 7.8 Cerrar Sesión

- Destruye DashboardWindow
- Ejecuta `init_db()` (asegura datos frescos)
- Crea nueva ventana Login

---

## 8. MÓDULO: ESTUDIANTES

### 8.1 Ventana

- Tamaño: 1200×700, mínimo 1000×550
- Título: "Estudiantes - Promedios"

### 8.2 Filtros (toolbar superior, todos en una fila)

| Filtro | Tipo | Comportamiento |
|--------|------|----------------|
| Ciclo | Combobox readonly | "Todos" + 1-10. Seleccionar habilita Curso |
| Curso | Combobox readonly | "Todos" + nombres del ciclo seleccionado. Seleccionar habilita Profesor |
| Profesor | Combobox readonly | "Todos" + profesores del curso seleccionado |
| Limpiar | Botón | Resetea todos los filtros a "Todos" |
| Ver Unidad | Combobox readonly | "Unidad 1", "Unidad 2", etc. según sim_unidad actual |

**Cascada:** Ciclo → Curso → Profesor. Si se selecciona "Todos" en Ciclo, Curso y Profesor se deshabilitan.

### 8.3 Tabla Treeview

Columnas:
| Columna | Ancho | Descripción |
|---------|-------|-------------|
| Estudiante | 200px | Nombre completo |
| Código | 90px | E1001, E1002, etc. |
| Curso | 270px | Nombre del curso |
| Ciclo | 60px | 1-10 |
| Sección | 70px | A o B |
| Profesor | 200px | Nombre del profesor |
| Promedio U{x} | 120px | Promedio de la unidad seleccionada |

**Coloreado de filas:**
- Promedio < 12: fondo rojo (#FCC)
- Promedio > 16: fondo verde (#CFC)

**Ordenamiento:** Clic en cabecera de columna alterna entre ascendente y descendente.

### 8.4 Botones inferiores

- "Ver detalle del estudiante" → abre DetalleEstudiante
- "Volver" → cierra la ventana

### 8.5 Query principal

```sql
SELECT e.nombre, e.codigo, cu.nombre, cu.ciclo,
       s.seccion, s.profesor, u.promedio
FROM notas n
JOIN estudiantes e ON e.id = n.estudiante_id
JOIN secciones s ON s.id = n.seccion_id
JOIN cursos cu ON cu.id = s.curso_id
LEFT JOIN unidades u ON u.nota_id = n.id AND u.unidad = ?
WHERE [filtros dinámicos]
ORDER BY u.promedio ASC
```

---

## 9. MÓDULO: DETALLE ESTUDIANTE

### 9.1 Ventana

- Tamaño: 800×500, mínimo 700×400
- Título: "Detalle - {nombre}"
- Recibe: `parent`, `codigo`, `nombre`, `sim_unidad`

### 9.2 Sección: Ficha del Estudiante

- Título: "Ficha del Estudiante"
- Info: `{nombre} | {codigo} | Ciclo {ciclo}`

### 9.3 Sección: Lista de Cursos

- Listbox con los cursos del estudiante
- Formato: `{nombrecurso} (Ciclo {ciclo}, Sec. {seccion} - {profesor})`
- Seleccionar un curso carga sus notas abajo
- El nombre del profesor es un enlace clickable (azul, subrayado, cursor mano):
  - Al hacer clic → abre AcademicoWindow con ese profesor pre-seleccionado

### 9.4 Sección: Detalle del Curso (sub-notas por unidad)

- LabelFrame "Detalle del Curso"
- Tabla Treeview con columnas:
  - Unidad | Actitudinal (10%) | Procedimental (30%) | Examen (50%) | Promedio
- 3 filas (Unidad 1, Unidad 2, Unidad 3)
- Coloreado de filas: <12 rojo, >16 verde

### 9.5 Queries

**Cursos del estudiante:**
```sql
SELECT cu.nombre, cu.ciclo, s.seccion, s.profesor, n.id
FROM notas n
JOIN secciones s ON s.id = n.seccion_id
JOIN cursos cu ON cu.id = s.curso_id
WHERE n.estudiante_id = ?
ORDER BY cu.ciclo, cu.nombre
```

**Notas de un curso:**
```sql
SELECT unidad, actitudinal, procedimental, examen, promedio
FROM unidades WHERE nota_id = ? ORDER BY unidad
```

---

## 10. MÓDULO: CONSULTA ACADÉMICA

### 10.1 Ventana

- Tamaño: 1100×600, mínimo 900×450
- Título: "Módulo de Consulta Académica"
- Recibe parámetro opcional: `profesor_seleccionado`

### 10.2 Layout

```
┌──────────────┬────────────────────────────────────┐
│ Sintonizador │  Panel de información              │
│              │                                    │
│ [▸ Ver por   │  (contenido dinámico)              │
│    Curso]    │                                    │
│ [  Ver por   │                                    │
│    Docente]  │                                    │
│              │                                    │
│ Buscar:      │                                    │
│ [________]   │                                    │
│              │                                    │
│ Resultados:  │                                    │
│ [Listbox]    │                                    │
└──────────────┴────────────────────────────────────┘
```

### 10.3 Sintonizador (panel izquierdo)

- Ancho fijo: 290px
- Dos botones de modo: "Ver por Curso" / "Ver por Docente"
  - El modo activo tiene prefijo "▸"
- Campo de búsqueda (filtro en tiempo real por teclado)
- Listbox de resultados

### 10.4 Modo: Ver por Curso

**Lista de resultados:** `{nombrecurso} (Ciclo {ciclo})`

**Panel derecho al seleccionar:**
- Nombre del curso (título grande)
- Ciclo
- Secciones con profesores (cada profesor es un enlace clickable):
  - `Sección A: [Juan Pérez]` (click → ir a modo docente)
- Separador
- "Alumnos inscritos ({count})"
- Tabla Treeview: Nombre | Código | Promedio U{sim_unidad}
  - Si no hay promedio para la unidad seleccionada, mostrar "—"

### 10.5 Modo: Ver por Docente

**Lista de resultados:** Nombre del profesor

**Panel derecho al seleccionar:**
- Nombre del docente (título grande)
- "Total de alumnos: {count}"
- "Cursos asignados ({count})"
- Tarjetas de cursos (cada una es clickeable):
  - `{nombrecurso} (Ciclo {ciclo}, Sec. {seccion})`
  - Click → ir a modo curso
- Separador
- "Todos los alumnos ({count})"
- Tabla Treeview: Curso | Nombre | Código

### 10.6 Navegación cruzada

- En modo Curso: clic en profesor → cambia a modo Docente, muestra ese profesor
- En modo Docente: clic en tarjeta de curso → cambia a modo Curso, muestra ese curso
- Al cambiar de modo: se actualizan los botones, se refiltra la lista, se selecciona el item

### 10.7 Parámetro `profesor_seleccionado`

- Si se proporciona al crear la ventana:
  1. Cambiar a modo "docente"
  2. Insertar nombre del profesor en campo de búsqueda
  3. Filtrar resultados
  4. Mostrar datos del profesor
  5. Seleccionar en la listbox

---

## 11. MÓDULO: DESARROLLADOR

### 11.1 Ventana

- Tamaño: 350×150, no redimensionable
- Título: "Módulo de Desarrollador"

### 11.2 Contenido

- Título: "Módulo de Desarrollador"
- Label "Unidad de simulación:"
- Combobox readonly: "Unidad 1", "Unidad 2", "Unidad 3"
- Al cambiar: actualiza `self.main.sim_unidad` (afecta todo el sistema)

---

## 12. REGLAS DE NEGOCIO

### 12.1 Ciclos y cursos

- 10 ciclos (1-10)
- 6 cursos por ciclo
- Cada estudiante pertenece a 1 ciclo y cursa los 6 cursos de ese ciclo
- No hay cursos inter-ciclo

### 12.2 Secciones

- Cada curso tiene 1 o 2 secciones (A y B)
- Si 1 profesor → solo Sección A
- Si 2 profesores → Sección A (primero) y Sección B (segundo)

### 12.3 Notas y unidades

- Cada inscripción (estudiante-en-sección) tiene 3 unidades
- Cada unidad tiene 3 componentes: actitudinal, procedimental, examen
- Promedio calculado en inserción (no al consultar)
- Escala: 0-20

### 12.4 Simulación de unidad

- Variable global `sim_unidad` (1, 2 o 3)
- Determina qué columna de promedio se muestra en las tablas
- Se cambia desde el Sidebar del Dashboard o desde el DesarrolladorWindow
- Las ventanas abiertas no se actualizan automáticamente (deben cerrarse y reabrirse)

### 12.5 Umbrales de riesgo

| Nivel | Promedio | Color de fondo |
|-------|----------|----------------|
| Crítico | < 10 | #FEE2E2 (rojo claro) |
| Alto | 10-11.9 | #FFEDD5 (naranja claro) |
| Moderado | 12-13.9 | #FEF3C7 (amarillo claro) |
| Normal | ≥ 14 | Sin color |
| Bueno | > 16 | #D1FAE5 (verde claro, solo en EstudiantesWindow) |

---

## 13. SEGURIDAD

### 13.1 Autenticación

- Correo electrónico + contraseña
- Contraseña hasheada con SHA-256
- Consulta: `SELECT id, email, nombre FROM usuarios WHERE email = ? AND password = ?`

### 13.2 CAPTCHA

- Matemático: suma de dos números aleatorios (1-20)
- Se regenera tras cada intento fallido
- Se valida antes de consultar la BD

### 13.3 Verificación de correo

- Código de 6 dígitos generado aleatoriamente
- Simulado: se imprime en consola
- Se muestra en diálogo modal
- Sin timeout (el código queda válido hasta cerrar la ventana)

---

## 14. UI/UX

### 14.1 Estilo global

- Tema: `clam` (tkinter) o equivalente claro profesional
- Fuente base: Segoe UI 10pt
- Treeview rowheight: 28px
- Treeview heading: bold

### 14.2 Componentes

| Componente | Especificación |
|------------|---------------|
| Botones | padding (8,5), ipady=4 en módulos principales |
| Treeview | Altura de fila 28px, fuente Segoe UI 10 |
| Combobox | Readonly para filtros, width variable |
| LabelFrame | Para secciones con título |
| Separador | Horizontal, entre secciones |
| Scrollbar | Vertical en tablas con muchos datos |

### 14.3 Colores

| Uso | Claro | Hex |
|-----|-------|-----|
| Fondo general | Gris muy claro | #F8F9FA |
| Fondo tarjetas | Blanco | #FFFFFF |
| Texto principal | Gris oscuro | #1F2937 |
| Texto secundario | Gris medio | #6B7280 |
| Enlace clickable | Azul | #2563EB |
| Riesgo crítico | Rojo | #DC2626 |
| Riesgo alto | Naranja | #EA580C |
| Riesgo moderado | Amarillo | #CA8A04 |
| Promedio bueno | Verde | #059669 |

---

## 15. MIGRACIONES AUTOMÁTICAS

Al iniciar el sistema, se verifican y crean automáticamente:

1. Tablas si no existen (CREATE TABLE IF NOT EXISTS)
2. Columna `actitudinal` en `unidades` si falta
3. Columna `procedimental` en `unidades` si falta
4. Columna `examen` en `unidades` si falta
5. Columna `ciclo` en `estudiantes` si falta
6. Si la tabla `unidades` no existe en absoluto → dropear y recrear `notas`, `secciones`, `cursos`
7. Si no hay estudiantes → ejecutar seed data completo
8. Si no hay usuarios → crear usuario por defecto

---

## 16. DATA DE EJEMPLO RESUMEN

| Entidad | Cantidad |
|---------|----------|
| Usuarios | 1 (por defecto) |
| Profesores | 11 |
| Ciclos | 10 |
| Cursos | 60 (6 por ciclo) |
| Secciones | ~77 (A y B según profesores) |
| Estudiantes | 100 (10 por ciclo) |
| Notas (inscripciones) | 600 (6 por estudiante) |
| Unidades | 1800 (3 por nota) |

---

## 17. FLUJOS DE USO

### Flujo 1: Ver estudiantes de un ciclo

1. Login → CAPTCHA → Verificación → Dashboard
2. Clic "Estudiantes" en sidebar
3. Seleccionar ciclo en filtro
4. Seleccionar curso
5. Seleccionar profesor (opcional)
6. Ver tabla con promedios
7. Cambiar unidad con selector "Ver Unidad"

### Flujo 2: Ver detalle de un estudiante

1. En EstudiantesWindow, seleccionar fila
2. Clic "Ver detalle del estudiante"
3. Ver ficha con datos generales
4. Seleccionar curso de la lista
5. Ver tabla de sub-notas (actitudinal, procedimental, examen, promedio)
6. Clic en nombre del profesor → se abre AcadémicoWindow con ese profesor

### Flujo 3: Consultar por docente

1. Clic "Módulo Académico" en sidebar
2. Clic "Ver por Docente"
3. Buscar profesor
4. Ver cursos asignados y lista de alumnos
5. Clic en tarjeta de curso → ver ese curso
6. Clic en profesor del curso → volver a vista docente

### Flujo 4: Cambiar unidad de simulación

1. En sidebar del Dashboard, cambiar combobox de simulación
2. Clic "Dashboard" para refrescar
3. O abrir EstudiantesWindow → ahora muestra la nueva unidad

---

## 18. FUNCIONALIDADES FUTURAS (no implementadas)

1. **Módulo de Entrevistas:** CRUD de entrevistas, autocompletar por código, campos de motivo/temas/informe/acuerdos, derivación y seguimiento, generar PDF
2. **Módulo de Justificaciones:** Crear justificación, revisión de tutora, derivación al docente, historial con filtros, límite de 48h
3. **Calendario de citas:** Vista diaria, integración con entrevistas
4. **Dashboard expandido:** Estudiantes en riesgo con categorización de motivos, citas del día
5. **Reportes:** PDF de ficha del estudiante, reporte de rendimiento por curso/ciclo, estadísticas de aprobación/desaprobación
6. **Notificaciones:** Alerta de 3+ cursos reprobados, recordatorio de citas pendientes
7. **Modo oscuro:** Toggle claro/oscuro con persistencia
8. **Exportar a CSV:** Listado visible de estudiantes
9. **Búsqueda rápida:** Por nombre o código
10. **Historial de navegación:** Retroceder/avanzar entre ventanas

---

## 19. CONSTRAINTS PARA NUEVA IMPLEMENTACIÓN

### Requisitos mínimos

- Lenguaje con soporte de GUI (escritorio) O framework web
- Base de datos relacional (SQLite, MySQL, PostgreSQL, etc.)
- Hash SHA-256 para contraseñas
- Soporte de fechas y horas
- Almacenamiento persistente local

### Restricciones

- Sin dependencias externas premium (solo librerías estándar o open-source)
- Una sola base de datos local (archivo)
- Datos semilla generados al primer inicio
- Migraciones automáticas de esquema
- Un solo usuario de sesión simultánea (aplicación de escritorio)

---

*Documento generado desde la implementación Python/Tkinter del Sistema de Tutoría UPT.*
