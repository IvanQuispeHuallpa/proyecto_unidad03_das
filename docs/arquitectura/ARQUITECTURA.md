# Documento de Arquitectura de Software (DAS)

> **Proyecto:** SISTA — Sistema de Tutoría Académica UPT
> **Curso:** SI-685 Diseño y Arquitectura de Software
> **Docente:** Mtro. Alberto Johnatan Flor Rodríguez
> **Versión:** 1.0

---

## CONTROL DE VERSIONES

| Versión | Hecha por | Revisada por | Aprobada por | Fecha | Motivo |
|---------|-----------|--------------|--------------|-------|--------|
| 1.0 | Equipo SISTA | Mtro. Flor Rodríguez | — | 2026-I | Versión original |

---

## ÍNDICE GENERAL

1. [Introducción](#1-introducción)
   - 1.1 Propósito (Diagrama 4+1)
   - 1.2 Alcance
   - 1.3 Definición, siglas y abreviaturas
   - 1.4 Referencias
   - 1.5 Visión General

2. [Representación Arquitectónica](#2-representación-arquitectónica)
   - 2.1 Escenarios
   - 2.2 Vista Lógica
   - 2.3 Vista del Proceso
   - 2.4 Vista del Desarrollo
   - 2.5 Vista Física

3. [Objetivos y Limitaciones Arquitectónicas](#3-objetivos-y-limitaciones-arquitectónicas)
   - 3.1 Disponibilidad
   - 3.2 Seguridad
   - 3.3 Adaptabilidad
   - 3.4 Rendimiento

4. [Análisis de Requerimientos](#4-análisis-de-requerimientos)
   - 4.1 Requerimientos funcionales
   - 4.2 Requerimientos no funcionales

5. [Vistas de Caso de Uso](#5-vistas-de-caso-de-uso)
   - CU-01 Iniciar sesión
   - CU-02 Consultar información académica
   - CU-03 Gestionar entrevistas
   - CU-04 Justificar inasistencia
   - CU-05 Evaluar justificaciones de inasistencias
   - CU-06 Consultar calendario de entrevistas
   - CU-07 Gestionar usuarios del sistema
   - CU-08 Visualizar bitácora del sistema

6. [Vista Lógica](#6-vista-lógica)
   - 6.1 Diagrama Contextual
   - 6.2 Principios de Diseño (SOLID)
   - 6.3 Patrones de Diseño
   - 6.4 Diseño Guiado por el Dominio (DDD)

7. [Vista de Procesos](#7-vista-de-procesos)
   - 7.1 Diagrama de Proceso Actual
   - 7.2 Diagrama de Proceso Propuesto

8. [Vista de Despliegue](#8-vista-de-despliegue)
   - 8.1 Diagrama de Contenedor (C4 Nivel 2)

9. [Vista de Implementación](#9-vista-de-implementación)
   - 9.1 Diagrama de Componentes (C4 Nivel 3)
   - 9.2 Estructura del Proyecto

10. [Vista de Datos](#10-vista-de-datos)
    - 10.1 Diagrama Entidad Relación
    - 10.2 Estrategia de Cache

11. [Calidad](#11-calidad)
    - 11.1 Escenario de Seguridad
    - 11.2 Escenario de Usabilidad
    - 11.3 Escenario de Adaptabilidad
    - 11.4 Escenario de Disponibilidad
    - 11.5 Escenario de Rendimiento

---

## 1. Introducción

### 1.1 Propósito (Diagrama 4+1)

El presente Documento de Arquitectura de Software (DAS) describe la arquitectura del **SISTA — Sistema de Tutoría Académica UPT**, un sistema web para que tutores universitarios gestionen el rendimiento académico de sus estudiantes.

El documento sigue el **modelo 4+1** de Kruchten para representar la arquitectura desde cinco perspectivas:
- **Vista Lógica** — estructura del sistema en términos de componentes y relaciones
- **Vista de Procesos** — flujos de interacción y concurrencia
- **Vista de Desarrollo** — organización del código fuente y módulos
- **Vista Física** — despliegue en infraestructura
- **Vista de Casos de Uso** — escenarios funcionales que validan las vistas anteriores

Cada vista responde a los intereses de distintos stakeholders: desarrolladores, analistas, administradores y usuarios finales.

### 1.2 Alcance

Este documento abarca la arquitectura completa de SISTA, incluyendo:
- Estilo arquitectónico y decisiones fundamentales (ADRs)
- Componentes del sistema, sus responsabilidades e interacciones
- Integración con sistemas externos (API universitaria, servicio de correo)
- Modelo de datos y estrategia de almacenamiento
- Atributos de calidad y escenarios de validación

Quedan fuera del alcance: manuales de usuario, planes de prueba detallados, cronogramas de proyecto y documentación operativa de infraestructura.

### 1.3 Definición, siglas y abreviaturas

| Término | Significado |
|---------|-------------|
| SISTA | Sistema de Tutoría Académica |
| UPT | Universidad Privada de Tacna |
| BFF | Backend for Frontend — patrón donde el backend sirve específicamente al frontend |
| DDD | Domain-Driven Design — diseño guiado por el dominio |
| ADR | Architecture Decision Record — registro de decisiones arquitectónicas |
| C4 | Modelo de documentación arquitectónica en 4 niveles (Contexto, Contenedores, Componentes, Código) |
| API | Application Programming Interface |
| JWT | JSON Web Token |
| 2FA | Two-Factor Authentication — autenticación de dos factores |
| BCP | Business Continuity Plan |
| SLA | Service Level Agreement |
| ER | Entidad-Relación |
| CU | Caso de Uso |
| RF | Requerimiento Funcional |
| RNF | Requerimiento No Funcional |

### 1.4 Referencias

- **FD04-EPIS-Informe SAD de Proyecto-FORMATO.docx** — Formato oficial EPIS para el Documento de Arquitectura de Software
- **FD03-EPIS-Informe SRS_Proyecto-EPIS.pdf** — Especificación de Requerimientos de Software (proyecto base)
- **Ejemplo SAD 1.pdf** — Sistema de ventas "La Cascada" (SIVETC), referencia de estructura SAD
- **Ejemplo SAD 2.pdf** — Sistema de inventario "La Genovesa" (SOMVISTG), referencia de estructura SAD
- **SI-685 Sílabo** — Diseño y Arquitectura de Software, Unidades I y II
- **C4 Model** — Simon Brown, "Software Architecture for Developers"

### 1.5 Visión General

SISTA es una aplicación web de 3 capas que reemplaza el proceso manual de tutoría:

| Capa | Tecnología | Función |
|------|-----------|---------|
| **Frontend** | React + Vite (SPA) | Interfaz de usuario para estudiantes, tutores y administradores |
| **Backend** | Python FastAPI (REST) | Lógica de negocio, autenticación, integración con sistemas externos |
| **Datos** | PostgreSQL + Redis | Datos propios de tutoría (PostgreSQL) + cache de API universitaria (Redis) |

El sistema se integra con dos sistemas externos: la **API de la Universidad** (datos académicos: estudiantes, cursos, notas, docentes) y un **Servicio de Correo** (notificaciones 2FA y derivación de justificaciones).

No se requieren microservicios ni infraestructura compleja: un solo servidor Docker con tres contenedores basta para el caso de uso.

---

## 2. Representación Arquitectónica

### 2.1 Escenarios

La arquitectura de SISTA responde a los siguientes escenarios representativos:

| # | Escenario | Atributo | Respuesta Arquitectónica |
|---|-----------|----------|--------------------------|
| E01 | Acceso no autorizado al sistema | Seguridad | JWT + bcrypt + CAPTCHA + 2FA + rate limiting por IP |
| E02 | Consulta de listado de estudiantes | Rendimiento | Cache Redis con TTL 5 min, resultados < 1s |
| E03 | API universitaria fuera de servicio | Disponibilidad | Circuit breaker + cache como fallback + mensaje amigable |
| E04 | Nuevo tutor usando el sistema por primera vez | Usabilidad | Dashboard guiado, tooltips, diseño consistente (Segoe UI, tema claro/oscuro) |
| E05 | Agregar un nuevo proveedor de correo | Mantenibilidad | Strategy pattern: nuevo provider sin modificar código existente |
| E06 | Crecimiento a 1000+ estudiantes | Escalabilidad | Escalamiento vertical + cache distribuible + consultas paginadas |

### 2.2 Vista Lógica

SISTA sigue una **arquitectura de 3 capas** simple:

```
┌─────────────────────────────────────────────────┐
│           CAPA DE PRESENTACIÓN                   │
│      React SPA (Vite) — 8 páginas               │
│  Login | Dashboard | Académico | Detalle        │
│  Entrevistas | Justificaciones | Calendario | Admin │
├─────────────────────────────────────────────────┤
│           CAPA DE NEGOCIO (API REST)            │
│  ┌─────────┐ ┌──────────┐ ┌──────────┐        │
│  │ Routes  │→│ Services │→│ Repos    │        │
│  └─────────┘ └──────────┘ └──────────┘        │
│                    ↓          ↓                  │
│              ┌──────────┐ ┌────────┐           │
│              │ Clients  │ │ Email  │           │
│              │(API UPT) │ │Providers│           │
│              └──────────┘ └────────┘           │
├─────────────────────────────────────────────────┤
│           CAPA DE DATOS                         │
│  ┌────────────┐  ┌──────────┐  ┌────────────┐ │
│  │ PostgreSQL │  │  Redis   │  │ API UPT    │ │
│  │ (tutoría)  │  │ (cache)  │  │ (externa)  │ │
│  └────────────┘  └──────────┘  └────────────┘ │
└─────────────────────────────────────────────────┘
```

**Principios aplicados:**
- **Cada capa solo conoce a la inferior**: Routes → Services → Repositories
- **Clientes externos aislados**: Clients/ y Email/ son los únicos puntos de contacto con sistemas externos
- **Separación clara**: cambiar la API de la universidad o el proveedor de correo no afecta la lógica de negocio

### 2.3 Vista del Proceso

Todas las operaciones siguen un flujo **síncrono request-response**:

```
Navegador → API SISTA → [PostgreSQL | Redis | API UPT | Correo] → Respuesta JSON
```

1. El navegador envía una petición HTTP
2. El middleware de autenticación (JWT) valida la sesión
3. La ruta delega en el servicio correspondiente
4. El servicio orquesta: consulta repositorios locales, llama a API UPT, cachea en Redis
5. La respuesta JSON retorna al frontend

Las operaciones de envío de correo se ejecutan como **tareas en segundo plano** para no bloquear la respuesta.

### 2.4 Vista del Desarrollo (C4 Nivel 3)

Los diagramas de componentes de cada contenedor se encuentran en:

| Diagrama | Archivo | Descripción |
|----------|---------|-------------|
| Componentes del Backend | `diagramas/C4_Component_API.puml` | Routes, Services, Repositories, Clients, Email Providers |
| Componentes del Frontend | `diagramas/C4_Component_Web.puml` | Páginas, Auth Context, API Client |

### 2.5 Vista Física (C4 Nivel 2)

```
┌─────────────────────────────────────────────────┐
│            Navegador Web (cliente)               │
│              React SPA                           │
└─────────────────────┬───────────────────────────┘
                      │ HTTPS
┌─────────────────────▼───────────────────────────┐
│              Servidor (Docker)                   │
│  ┌────────────────┐  ┌──────────────────────┐  │
│  │  API SISTA     │  │      Redis           │  │
│  │  FastAPI       │◀─▶│      (cache)        │  │
│  └───────┬────────┘  └──────────────────────┘  │
│          │                                      │
│  ┌───────▼────────┐                             │
│  │   PostgreSQL   │                             │
│  │  (datos local) │                             │
│  └────────────────┘                             │
└─────────────────────────────────────────────────┘
         │                        │
         ▼                        ▼
┌──────────────────┐  ┌──────────────────────┐
│  API Universidad │  │  Servicio de Correo  │
│  (sistema externo)│  │  SendGrid / SES     │
└──────────────────┘  └──────────────────────┘
```

---

## 3. Objetivos y Limitaciones Arquitectónicas

### 3.1 Disponibilidad

| Objetivo | Estrategia |
|----------|------------|
| Disponibilidad > 99% ante fallos de API universitaria | Circuit breaker: tras 3 fallos consecutivos no llamar por 30s. Cache Redis como fallback. Mensaje amigable al usuario indicando que los datos pueden no estar actualizados |
| Sistema accesible 24/7 fuera del horario laboral | Despliegue en servidor con monitorización básica (health check). PostgreSQL con respaldo diario automatizado |
| Tolerancia a fallos de red externa | Timeout configurable (5s) en llamadas a API universitaria. Backoff exponencial en reintentos |

### 3.2 Seguridad

| Objetivo | Estrategia |
|----------|------------|
| Acceso solo con credenciales UPT válidas | Autenticación con bcrypt(12) + JWT (access token 1h, refresh token 7d) |
| Verificación adicional para tutores | 2FA con código de 6 dígitos enviado por email (TTL 10 min) |
| Protección contra bots y fuerza bruta | CAPTCHA matemático server-side + rate limiting (5 intentos/min por IP en login, 3 intentos de 2FA) |
| Confidencialidad de datos personales | CORS restringido, CSP, X-Frame-Options. Solo usuarios autorizados ven datos de estudiantes |
| Transporte seguro | HTTPS (TLS 1.3), HSTS |

### 3.3 Adaptabilidad

| Objetivo | Estrategia |
|----------|------------|
| Cambios en la API universitaria no afectan al núcleo | Adapter pattern en `clients/university_api.py`. Cambiar la API externa = tocar un solo archivo |
| Nuevos proveedores de correo sin modificar código existente | Strategy pattern en `email/`: cada proveedor implementa la misma interfaz |
| Nuevos módulos de negocio | Modular Monolith: agregar un nuevo contexto DDD no requiere modificar módulos existentes |
| Compatibilidad con navegadores modernos | SPA con Vite, diseño responsive, CSS Grid/Flexbox |

### 3.4 Rendimiento

| Objetivo | Métrica | Estrategia |
|----------|---------|------------|
| Consultas de información académica | < 1s (cache caliente), < 3s (cache fría) | Cache Redis con TTL por recurso. Paginación de resultados |
| Dashboard de tutor | < 1s | Cache de dashboard con TTL 1 min. Consultas paralelizadas |
| Tasa de acierto de cache | > 80% | TTL diferenciado: 1h para cursos, 5min para estudiantes, 2min para notas |
| Capacidad de usuarios concurrentes | Hasta 100 sesiones simultáneas | Escalamiento vertical suficiente. Consultas paginadas |

**Limitaciones conocidas:**
- La latencia depende de la disponibilidad de la API universitaria (sistema externo)
- Sin balanceo de carga ni alta disponencia (una sola instancia Docker)
- No hay soporte para despliegue multi-región

---

## 4. Análisis de Requerimientos

### 4.1 Requerimientos funcionales

| ID | Actor | Descripción | Prioridad |
|----|-------|-------------|-----------|
| RF-01 | Tutor/a, Estudiante | Iniciar sesión con correo institucional UPT, CAPTCHA y 2FA para tutores | Alta |
| RF-02 | Tutor/a | Consultar información académica de estudiantes, docentes y cursos con filtros | Alta |
| RF-03 | Tutor/a | Ver detalle de estudiante con notas por unidad, promedio ponderado y nivel de riesgo | Alta |
| RF-04 | Tutor/a | Ver información del docente a cargo de un curso | Alta |
| RF-05 | Tutor/a | Ver cursos asignados y sus secciones | Alta |
| RF-06 | Tutor/a | Crear una nueva entrevista con autocompletado de datos del estudiante | Alta |
| RF-07 | Tutor/a | Editar y actualizar datos de una entrevista existente | Alta |
| RF-08 | Tutor/a | Derivar una entrevista a otro tutor o entidad | Media |
| RF-09 | Estudiante | Crear y enviar justificación de inasistencia con evidencias | Alta |
| RF-10 | Tutor/a | Revisar listado de justificaciones pendientes | Alta |
| RF-11 | Tutor/a | Evaluar justificación: aceptar o rechazar | Alta |
| RF-12 | Tutor/a | Derivar justificación aceptada al docente vía correo electrónico | Alta |
| RF-13 | Tutor/a | Consultar calendario de entrevistas programadas | Media |
| RF-14 | Administrador | Gestionar usuarios: crear, modificar, desactivar, asignar roles | Alta |
| RF-15 | Administrador | Visualizar bitácora de acciones del sistema con filtros | Media |
| RF-16 | Tutor/a | Exportar reporte de entrevistas en PDF | Media |
| RF-17 | Sistema | Enviar notificación por email al docente cuando una justificación es aceptada | Alta |

### 4.2 Requerimientos no funcionales

| ID | Descripción | Prioridad |
|----|-------------|-----------|
| RNF-01 | El sistema debe prevenir el acceso de usuarios no autorizados | Alta |
| RNF-02 | Las consultas académicas deben responder en menos de 3 segundos | Media |
| RNF-03 | El sistema debe estar accesible fuera del horario laboral | Alta |
| RNF-04 | Un tutor nuevo debe poder realizar una consulta básica sin capacitación previa | Media |
| RNF-05 | Los datos personales de estudiantes solo deben ser visibles para usuarios autorizados | Alta |
| RNF-06 | El formulario de entrevista debe guardarse completo sin pérdida de información | Alta |
| RNF-07 | Agregar un nuevo módulo no debe requerir modificar más de 2 módulos existentes | Media |
| RNF-08 | El sistema debe contar con mecanismos de respaldo para evitar pérdida de datos | Alta |
| RNF-09 | Las búsquedas con filtros deben actualizar resultados en menos de 1 segundo | Media |
| RNF-10 | Cada rol debe tener acceso solo a sus funciones asignadas | Alta |
| RNF-11 | El usuario debe poder navegar entre módulos sin perderse | Media |
| RNF-12 | El sistema debe intercambiar información con los sistemas existentes de la UPT | Alta |
| RNF-13 | El flujo de justificación debe completarse sin pasos de más | Media |
| RNF-14 | El sistema debe mantener rendimiento aceptable al crecer a 1000+ estudiantes | Baja |
| RNF-15 | La tasa de errores del usuario debe ser menor al 1% de las transacciones | Alta |

---

## 5. Vistas de Caso de Uso

### CU-01: Iniciar sesión

| Atributo | Descripción |
|----------|-------------|
| ID | CU-01 |
| Nombre | Iniciar sesión |
| Actor(es) | Tutor/a, Estudiante |
| Descripción | Validar las credenciales del usuario registrado en el sistema. El tutor/a ingresa con correo institucional (@virtual.upt.pe o @upt.pe) y contraseña, además debe resolver un captcha y en el caso del tutor/a se incluye una verificación de dos factores mediante código de 6 dígitos enviado a su correo |
| Precondición | El usuario Tutor/a debe estar registrado en la base de datos del sistema. En caso del usuario Estudiante, debe estar registrado en el sistema de la universidad con correo @virtual.upt.pe |
| Postcondición | Ingreso al panel principal con sesión activa. En caso de credenciales incorrectas se muestra un mensaje de advertencia. Para el usuario Tutor/a también se incluye la verificación de código de 6 dígitos |

**Flujo normal:**
1. El usuario ingresa su correo institucional y contraseña
2. El sistema verifica que los campos no estén vacíos y que el correo cumpla el formato institucional
3. El usuario resuelve el captcha presentado
4. El sistema valida las credenciales contra la base de datos
5. Si es Tutor/a, el sistema envía un código de 6 dígitos a su correo
6. El tutor/a ingresa el código recibido
7. El sistema verifica el código y crea la sesión (JWT)
8. El sistema redirige al panel principal según el rol

**Excepciones:**
- E001: Campos vacíos → mensaje "Ingrese usuario y contraseña"
- E002: Credenciales incorrectas → mensaje "Credenciales incorrectas" (3 intentos fallidos bloquean 30s)
- E003: Captcha incorrecto → se regenera y muestra nuevo captcha

### CU-02: Consultar información académica

| Atributo | Descripción |
|----------|-------------|
| ID | CU-02 |
| Nombre | Consultar información académica |
| Actor(es) | Tutor/a |
| Descripción | Permite al tutor/a consultar la información de estudiantes, docentes y cursos. Incluye listado de estudiantes con filtros por ciclo, curso y docente; visualización de datos del estudiante; información del docente a cargo; detalle de notas por unidad |
| Precondición | El tutor/a debe haber iniciado sesión correctamente. Deben existir estudiantes, cursos y docentes registrados |
| Postcondición | El sistema muestra la información solicitada según la consulta realizada |

**Flujo normal:**
1. El tutor/a ingresa al módulo de estudiantes o consulta académica
2. Selecciona filtros de búsqueda: ciclo, curso y/o docente
3. El sistema filtra y ordena los resultados
4. El tutor/a selecciona un estudiante para ver detalle
5. El sistema muestra información completa: datos personales, notas por unidad, promedio, riesgo

**Excepciones:**
- E001: Sin resultados → tabla vacía con mensaje indicativo
- E002: Estudiante sin notas registradas → vistas parciales sin datos de notas

### CU-03: Gestionar entrevistas

| Atributo | Descripción |
|----------|-------------|
| ID | CU-03 |
| Nombre | Gestionar entrevistas |
| Actor(es) | Tutor/a |
| Descripción | Permite al tutor/a gestionar las entrevistas programadas con estudiantes: crear, ver, editar y enlazar entrevistas. Incluye formulario con autocompletado de datos del estudiante, registro de motivos, temas a tratar, apuntes, derivaciones y acuerdos |
| Precondición | El tutor/a debe haber iniciado sesión. Deben existir estudiantes registrados |
| Postcondición | La entrevista queda registrada con todos sus datos. Se genera reporte PDF si se solicita |

**Flujo normal:**
1. El tutor/a ingresa al módulo de entrevistas
2. Selecciona "Nueva entrevista"
3. Ingresa el código del estudiante y los datos se autocompletan
4. Completa los campos del formulario: motivo, temas, apuntes, acuerdos
5. Guarda la entrevista
6. El sistema registra la entrevista y muestra confirmación

**Excepciones:**
- E001: Código de estudiante no encontrado
- E002: Campos obligatorios incompletos

### CU-04: Justificar inasistencia

| Atributo | Descripción |
|----------|-------------|
| ID | CU-04 |
| Nombre | Justificar inasistencia |
| Actor(es) | Estudiante |
| Descripción | Permite al estudiante crear y enviar una justificación de inasistencia especificando el curso, motivo, fecha y adjuntando evidencias. La justificación queda en estado "Pendiente de revisión" |
| Precondición | El estudiante debe haber iniciado sesión con su correo institucional |
| Postcondición | La justificación queda registrada con estado "Pendiente de revisión" |

**Flujo normal:**
1. El estudiante ingresa al módulo de justificaciones
2. Selecciona "Nueva justificación"
3. Especifica curso, motivo, fecha de inasistencia y adjunta evidencias
4. Envía la justificación
5. El sistema registra con estado "Pendiente de revisión"

**Excepciones:**
- E001: Sin evidencias adjuntas → advertencia pero permite continuar

### CU-05: Evaluar justificaciones de inasistencias

| Atributo | Descripción |
|----------|-------------|
| ID | CU-05 |
| Nombre | Evaluar justificaciones de inasistencias |
| Actor(es) | Tutor/a |
| Descripción | Permite a la tutora revisar el listado de justificaciones, evaluar su validez, cambiar estado y derivar al docente correspondiente. Incluye envío de correo electrónico |
| Precondición | Deben existir justificaciones enviadas con estado "Pendiente de revisión" |
| Postcondición | La justificación cambia a "Revisada y Aceptada" o "Rechazada". Si es aceptada, se deriva al docente |

**Flujo normal:**
1. La tutora ingresa al módulo de justificaciones
2. Selecciona una justificación pendiente para revisar
3. Evalúa la justificación y decide si es válida
4. Si es válida: cambia estado y deriva al docente vía correo
5. Si no es válida: cambia estado a "Rechazada"

**Excepciones:**
- E001: Error al enviar correo → la justificación queda aceptada pero pendiente de notificación

### CU-06: Consultar calendario de entrevistas

| Atributo | Descripción |
|----------|-------------|
| ID | CU-06 |
| Nombre | Consultar calendario de entrevistas |
| Actor(es) | Tutor/a |
| Descripción | Permite al tutor/a consultar las entrevistas programadas y pendientes en una vista de calendario. Muestra las citas del día y permite visualizar detalles |
| Precondición | Deben existir entrevistas programadas |
| Postcondición | El sistema muestra el calendario con las citas pendientes |

**Flujo normal:**
1. El tutor/a ingresa al módulo de calendario
2. Navega entre fechas para ver entrevistas programadas
3. Selecciona una entrevista para ver sus detalles

**Excepciones:**
- E001: Sin entrevistas en la fecha seleccionada → mensaje indicativo

### CU-07: Gestionar usuarios del sistema

| Atributo | Descripción |
|----------|-------------|
| ID | CU-07 |
| Nombre | Gestionar usuarios del sistema |
| Actor(es) | Administrador |
| Descripción | Permite al administrador gestionar usuarios de tipo tutor/a: crear cuentas, modificar datos, desactivar cuentas y asignar permisos según el rol |
| Precondición | El administrador debe haber iniciado sesión con permisos de administración |
| Postcondición | El usuario queda registrado, modificado o desactivado según la acción |

**Flujo normal:**
1. El administrador ingresa al módulo de administración
2. Selecciona "Gestionar usuarios"
3. Selecciona "Nuevo usuario" y completa el formulario
4. El sistema valida y registra al nuevo usuario

**Excepciones:**
- E001: Correo duplicado → mensaje "El correo ya está registrado"

### CU-08: Visualizar bitácora del sistema

| Atributo | Descripción |
|----------|-------------|
| ID | CU-08 |
| Nombre | Visualizar bitácora del sistema |
| Actor(es) | Administrador |
| Descripción | Permite al administrador visualizar un registro de acciones realizadas: inicios de sesión, creación de entrevistas, evaluación de justificaciones y otras operaciones |
| Precondición | El administrador debe haber iniciado sesión con permisos de administración |
| Postcondición | El sistema muestra el registro de acciones con opciones de filtro |

**Flujo normal:**
1. El administrador ingresa al módulo de administración
2. Selecciona "Bitácora del sistema"
3. Aplica filtros (fecha, usuario, tipo de acción)
4. El sistema muestra los resultados filtrados

**Excepciones:**
- E001: Sin registros en el período seleccionado → tabla vacía

---

## 6. Vista Lógica

### 6.1 Diagrama Contextual

El diagrama de contexto del sistema (C4 Nivel 1) se encuentra en `diagramas/C4_Contexto.puml`.

SISTA se integra con dos sistemas externos y atiende a tres tipos de usuarios:

```
┌─────────────────────────────────────────────────────────────────┐
│                         SISTA                                   │
│                                                                    │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │  Tutor/a     │  │  Estudiante  │  │  Administrador          │  │
│  │  (Dashboard, │  │  (Justific.) │  │  (Usuarios, Bitácora)  │  │
│  │  Entrevistas,│  │             │  │                         │  │
│  │  Académico)  │  │             │  │                         │  │
│  └──────┬───────┘  └──────┬──────┘  └───────────┬─────────────┘  │
│         │                 │                      │               │
│         └─────────────────┴──────────────────────┘               │
│                            │                                      │
│                   ┌────────▼────────┐                            │
│                   │   BFF (FastAPI) │                            │
│                   └────────┬────────┘                            │
│                            │                                      │
│         ┌──────────────────┼──────────────────┐                  │
│         ▼                  ▼                  ▼                  │
│  ┌────────────┐    ┌──────────────┐    ┌──────────────┐         │
│  │ PostgreSQL │    │    Redis     │    │  API Univ.   │         │
│  │ (local)    │    │   (cache)    │    │  (externa)   │         │
│  └────────────┘    └──────────────┘    └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
```

### 6.2 Principios de Diseño (SOLID)

| Principio | Aplicación en SISTA |
|-----------|---------------------|
| **S**RP | `riesgo_service.py` solo clasifica umbrales. `nota_service.py` solo calcula promedios |
| **O**CP | `email_service.py` es una interfaz; agregar un nuevo proveedor no modifica el código existente |
| **L**SP | Todos los proveedores de email implementan la misma interfaz; pueden intercambiarse sin afectar al llamante |
| **I**SP | `university_api.py` expone métodos específicos (`get_estudiantes`, `get_notas`) en lugar de una interfaz genérica |
| **D**IP | Services dependen de abstracciones (interfaces de repositorios), no de implementaciones concretas |

### 6.3 Patrones de Diseño

| Patrón | Tipo | Aplicación |
|--------|------|------------|
| **Adapter** | Estructural | `clients/university_api.py` adapta la API universitaria a los modelos internos de SISTA |
| **Strategy** | Comportamiento | `email/` — cada proveedor es una estrategia intercambiable vía variable de entorno |
| **Repository** | Estructural | `repositories/` — abstrae el acceso a datos detrás de una interfaz |
| **Singleton** | Creacional | La conexión a BD y el cliente Redis se inicializan una sola vez en `main.py` |
| **Facade** | Estructural | `services/estudiante_service.py` orquesta llamadas a API universitaria + cache + transformación |
| **Circuit Breaker** | Comportamiento | Cliente HTTP con fallback a cache tras 3 fallos consecutivos |

### 6.4 Diseño Guiado por el Dominio (DDD)

**Bounded Contexts identificados:**

```
┌─────────────────────┐   ┌─────────────────────┐   ┌─────────────────────┐
│   Autenticación     │   │   Tutoría           │   │   Académico         │
│                     │   │                     │   │   (Universidad API) │
│ - Login/Logout      │   │ - Entrevistas       │   │ - Estudiantes       │
│ - 2FA               │   │ - Justificaciones   │   │ - Cursos            │
│ - Sesiones          │   │ - Dashboard riesgo  │   │ - Notas             │
│ - CAPTCHA           │   │                     │   │ - Profesores        │
└─────────┬───────────┘   └─────────┬───────────┘   └─────────┬───────────┘
          │                         │                         │
          └─────────────────────────┼─────────────────────────┘
                                    │
                        ┌───────────▼───────────┐
                        │     SISTA API (BFF)    │
                        └───────────────────────┘
```

- **Contexto Académico**: datos externos (solo lectura). Lenguaje ubicuo: *estudiante, curso, sección, profesor, nota, unidad, promedio*
- **Contexto de Tutoría**: datos locales (lectura/escritura). Lenguaje ubicuo: *tutor, entrevista, justificación, riesgo, sesión*
- **Contexto de Autenticación**: datos locales. Lenguaje ubicuo: *usuario, token, código 2FA, CAPTCHA*

---

## 7. Vista de Procesos

### 7.1 Diagrama de Proceso Actual

El proceso actual de tutoría se realiza de forma manual:

```
Tutor/a                     Estudiante              Coordinación
   │                           │                       │
   │── Solicita listado ──────→│                       │
   │   de estudiantes (email)  │                       │
   │                           │── Envía listado ────→│
   │                           │   en Excel           │
   │◀─ Recibe Excel ───────────│                       │
   │                                                     │
   │── Busca notas una por ────│                       │
   │   una en sistema SIS      │                       │
   │                                                     │
   │── Calcula promedios ─────│                       │
   │   manualmente             │                       │
   │                                                     │
   │── Agenda entrevista ────→│                       │
   │   por correo/WhatsApp    │                       │
   │                                                     │
   │── Llena formato de ──────│                       │
   │   entrevista en Word      │                       │
   │                                                     │
   │── Envía reporte ─────────│──────────────────────→│
   │   mensual en PDF         │                       │
```

**Problemas del proceso actual:**
- Los datos académicos se solicitan manualmente (email/Excel)
- No hay acceso en tiempo real a notas y promedios
- Las entrevistas se registran en formatos no estandarizados
- Las justificaciones se gestionan sin trazabilidad
- No hay visibilidad del nivel de riesgo de los estudiantes

### 7.2 Diagrama de Proceso Propuesto

```
Tutor/a                     SISTA                    API Univ.
   │                           │                       │
   │── Inicia sesión ─────────→│                       │
   │   (correo + 2FA)         │── Valida credenciales │
   │                           │── Crea sesión JWT ──→│
   │◀── Dashboard ────────────│                       │
   │                                                     │
   │── Consulta estudiantes ──→│── GET /estudiantes ──→│
   │   (filtros: ciclo,curso) │◀── JSON estudiantes ──│
   │◀── Lista formateada ─────│── Cachea en Redis ────│
   │                                                     │
   │── Ve detalle estudiante ─→│── GET /notas/:cod ───→│
   │◀── Notas + promedio + ───│── Calcula promedio ───│
   │    nivel de riesgo        │── Clasifica riesgo ──│
   │                                                     │
   │── Crea entrevista ───────→│                         │
   │   (autocompletado)       │── Guarda en ──────────│
   │◀── Confirmación ──────────│   PostgreSQL           │
   │                                                     │
   │── Evalúa justificación ──→│                         │
   │◀── Envía email a docente │── SMTP/SendGrid ──────│
   │                                                     │
   │── Ve calendario ─────────→│                         │
   │◀── Citas del mes ─────────│── Consulta ───────────│
   │                           │   PostgreSQL           │
```

**Mejoras del proceso propuesto:**
- Acceso en tiempo real a datos académicos vía API universitaria
- Cache Redis para rendimiento y tolerancia a fallos
- Cálculo automático de promedios y nivel de riesgo
- Gestión digital de entrevistas con autocompletado
- Flujo de justificaciones con trazabilidad y notificaciones
- Dashboard unificado con indicadores de riesgo

---

## 8. Vista de Despliegue

### 8.1 Diagrama de Contenedor (C4 Nivel 2)

El diagrama de contenedores se encuentra en `diagramas/C4_Container.puml`. La vista física muestra:

```
Navegador → API SISTA (FastAPI) → PostgreSQL + Redis → API Universidad / Correo
```

**Configuración de despliegue:**
- **Servidor**: VPS con Docker Engine 24+, 2 GB RAM, 2 vCPUs, 40 GB SSD
- **Contenedores**: `sista-api` (FastAPI + Gunicorn), `postgres:16-alpine`, `redis:7-alpine`
- **Red**: red bridge interna Docker, solo puerto 443 expuesto
- **Proxy reverso**: Nginx (opcional) para SSL termination
- **Respaldos**: pg_dump diario automatizado vía cron del host

---

## 9. Vista de Implementación

### 9.1 Diagrama de Componentes (C4 Nivel 3)

Los diagramas de componentes detallados de cada contenedor se encuentran en:

| Contenedor | Archivo | Contenido |
|------------|---------|-----------|
| API SISTA (FastAPI) | `diagramas/C4_Component_API.puml` | Router, Routes (5), Services (7), Repositories (3), Clients (2), Email Providers (3) |
| Aplicación Web (React) | `diagramas/C4_Component_Web.puml` | Pages (8), Auth Context, API Client |

El backend se organiza en una arquitectura de capas simple:

```
Router Principal
   ├── Routes (auth, académico, entrevistas, justificaciones, admin)
   │       └── llaman a Services
   ├── Services (auth, académico, nota, riesgo, entrevista, justificación, email)
   │       ├── usan Repositories (usuario, entrevista, justificación) → PostgreSQL
   │       ├── usan Clients (API UPT, Cache) → API externa + Redis
   │       └── usan Email Providers (SendGrid, SES, SMTP) → Servicio de Correo
   └── Models (Pydantic) — validación de datos en todas las capas
```

El frontend se organiza por páginas:

```
App (Router principal)
   ├── Login Page → Auth Context → API Client
   ├── Dashboard Page → API Client
   ├── Académico Page → API Client
   ├── Detalle Page → API Client
   ├── Entrevistas Page → API Client
   ├── Justificaciones Page → API Client
   ├── Calendario Page → API Client
   └── Admin Page → API Client
```

### 9.2 Estructura del Proyecto

```
sista-api/
├── app/
│   ├── main.py                    # FastAPI app, middlewares, startup
│   ├── config.py                  # Settings (DB, email provider, univ. API URL, JWT)
│   │
│   ├── routes/                    # Capa de presentación (endpoints HTTP)
│   │   ├── auth.py                # POST /login, /verify, /logout
│   │   ├── estudiantes.py         # GET /estudiantes, /estudiantes/:codigo
│   │   ├── cursos.py              # GET /cursos
│   │   ├── profesores.py          # GET /profesores
│   │   ├── dashboard.py           # GET /dashboard/summary, /dashboard/riesgo
│   │   ├── entrevistas.py         # CRUD entrevistas
│   │   └── justificaciones.py     # CRUD justificaciones
│   │
│   ├── services/                  # Capa de negocio (lógica de aplicación)
│   │   ├── auth_service.py        # JWT, bcrypt, CAPTCHA, 2FA
│   │   ├── estudiante_service.py  # Transformación y filtros
│   │   ├── nota_service.py        # Cálculo de promedios ponderados
│   │   ├── riesgo_service.py      # Clasificación por umbrales
│   │   └── email_service.py       # Abstracción Strategy (puerto)
│   │
│   ├── clients/                   # Puertos y adaptadores (salida)
│   │   ├── university_api.py      # Adapter para API externa
│   │   └── cache.py               # Redis wrapper
│   │
│   ├── repositories/              # Acceso a datos local
│   │   ├── base.py                # Conexión PostgreSQL
│   │   ├── usuario_repo.py
│   │   ├── entrevista_repo.py
│   │   └── justificacion_repo.py
│   │
│   ├── models/                    # Modelos Pydantic (DTOs)
│   │   ├── auth.py
│   │   ├── academic/              # Modelos transformados de API universitaria
│   │   │   ├── estudiante.py
│   │   │   ├── curso.py
│   │   │   └── nota.py
│   │   └── tutoring/              # Modelos de BD local
│   │       ├── usuario.py
│   │       ├── entrevista.py
│   │       └── justificacion.py
│   │
│   ├── email/                     # Adaptadores concretos (Strategy)
│   │   ├── base.py                # Interfaz (puerto)
│   │   ├── sendgrid.py
│   │   ├── ses.py
│   │   └── smtp.py
│   │
│   └── seed/
│       └── migrations.py          # Migraciones de esquema local
│
├── frontend/                      # SPA React (Vite)
├── docker-compose.yml
├── Dockerfile
└── README.md
```

---

## 10. Vista de Datos

### 10.1 Diagrama Entidad Relación

El modelo de datos local de SISTA consta de 4 tablas principales:

```
┌─────────────────┐
│    usuarios      │
├─────────────────┤
│ PK id            │──┐
│    email (UQ)    │  │
│    password      │  │
│    nombre        │  │
│    codigo_tutor  │  │
│    created_at    │  │
└─────────────────┘  │
                     │
┌─────────────────┐  │
│ historial_       │  │
│ sesiones        │  │
├─────────────────┤  │
│ PK id            │  │
│ FK usuario_id    │──┘
│    token_jwt     │
│    inicio        │
│    fin           │
└─────────────────┘

┌─────────────────┐
│   entrevistas    │
├─────────────────┤
│ PK id            │
│ FK tutor_id      │──┐
│    estudiante_    │  │
│    codigo        │  │
│    fecha         │  │
│    motivo        │  │
│    temas         │  │
│    informe       │  │
│    acuerdos      │  │
│    created_at    │  │
└─────────────────┘  │
                     │
┌─────────────────┐  │
│ justificaciones  │  │
├─────────────────┤  │
│ PK id            │  │
│ FK tutor_id      │──┘
│    estudiante_    │
│    codigo        │
│    curso_id      │
│    motivo        │
│    evidencias    │
│    fecha_creacion│
│    estado        │
│    (pendiente /  │
│     aceptada /   │
│     rechazada)   │
└─────────────────┘
```

**Esquema SQL:**

```sql
CREATE TABLE usuarios (
    id           INTEGER PRIMARY KEY,
    email        TEXT UNIQUE NOT NULL,
    password     TEXT NOT NULL,       -- bcrypt hash
    nombre       TEXT NOT NULL,
    codigo_tutor TEXT UNIQUE,
    created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE historial_sesiones (
    id         INTEGER PRIMARY KEY,
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id),
    token_jwt  TEXT NOT NULL,
    inicio     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fin        TIMESTAMP
);

CREATE TABLE entrevistas (
    id                INTEGER PRIMARY KEY,
    tutor_id          INTEGER NOT NULL REFERENCES usuarios(id),
    estudiante_codigo TEXT NOT NULL,
    fecha             DATE NOT NULL,
    motivo            TEXT NOT NULL,
    temas             TEXT,
    informe           TEXT,
    acuerdos          TEXT,
    created_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE justificaciones (
    id                INTEGER PRIMARY KEY,
    tutor_id          INTEGER NOT NULL REFERENCES usuarios(id),
    estudiante_codigo TEXT NOT NULL,
    curso_id          INTEGER NOT NULL,
    motivo            TEXT NOT NULL,
    evidencias        TEXT,
    fecha_creacion    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    estado            TEXT DEFAULT 'pendiente'
);
```

### 10.2 Estrategia de Cache

Redis almacena datos académicos consultados desde la API universitaria:

```
Keys:
  academic:cursos:ciclo:{n}       → JSON, TTL 1h
  academic:estudiantes:ciclo:{n}  → JSON, TTL 5min
  academic:notas:{codigo}         → JSON, TTL 2min
  academic:profesores             → JSON, TTL 1h
  dashboard:summary               → JSON, TTL 1min
  auth:codigo:{email}             → código 2FA, TTL 10min
  rate:login:{ip}                 → contador, TTL 1min
```

TTL diferenciado por velocidad de cambio del recurso: cursos (1h), estudiantes (5min), notas (2min).

---

## 11. Calidad

Los escenarios de calidad se presentan siguiendo el formato **estímulo-fuente-entorno-artefacto-respuesta-medida**.

### 11.1 Escenario de Seguridad

| Elemento | Descripción |
|----------|-------------|
| **Estímulo** | Un atacante intenta acceder al sistema con credenciales falsas repetidamente |
| **Fuente** | Externo, conexión remota |
| **Entorno** | Producción, cualquier horario |
| **Artefacto** | Sistema de autenticación |
| **Respuesta** | El sistema rechaza el intento, bloquea temporalmente la IP tras 5 fallos, registra el evento en bitácora |
| **Medida** | < 3 segundos para detectar y bloquear. Sin degradación del servicio para usuarios legítimos |

### 11.2 Escenario de Usabilidad

| Elemento | Descripción |
|----------|-------------|
| **Estímulo** | Un tutor nuevo sin capacitación previa intenta consultar el listado de estudiantes |
| **Fuente** | Tutor/a sin experiencia en SISTA |
| **Entorno** | Producción, primera sesión |
| **Artefacto** | Módulo de consulta académica |
| **Respuesta** | El sistema presenta una interfaz autodescriptiva con filtros visibles, tooltips y lugar de búsqueda principal destacado |
| **Medida** | El tutor completa la consulta en < 2 minutos sin ayuda externa |

### 11.3 Escenario de Adaptabilidad

| Elemento | Descripción |
|----------|-------------|
| **Estímulo** | La universidad cambia el endpoint de la API de estudiantes a una nueva versión |
| **Fuente** | Administrador de sistemas de la UPT |
| **Entorno** | Cambio planificado |
| **Artefacto** | `clients/university_api.py` |
| **Respuesta** | Se modifica un solo archivo; el resto del sistema no requiere cambios. Validación de esquema mínima en la capa adapter |
| **Medida** | Tiempo de adaptación < 4 horas para un desarrollador |

### 11.4 Escenario de Disponibilidad

| Elemento | Descripción |
|----------|-------------|
| **Estímulo** | La API universitaria deja de responder durante 30 minutos |
| **Fuente** | Sistema externo |
| **Entorno** | Producción, horario laboral |
| **Artefacto** | Circuit breaker en cliente HTTP |
| **Respuesta** | El circuito se abre tras 3 fallos consecutivos. El sistema sirve datos desde cache con nota: "Los datos pueden no estar actualizados". El administrador recibe alerta |
| **Medida** | 100% de disponibilidad del frontend (sirve cache). Datos con antigüedad máxima de 1 hora |

### 11.5 Escenario de Rendimiento

| Elemento | Descripción |
|----------|-------------|
| **Estímulo** | 50 tutores consultan simultáneamente el dashboard principal al inicio del ciclo académico |
| **Fuente** | Usuarios concurrentes |
| **Entorno** | Producción, pico de uso |
| **Artefacto** | API SISTA |
| **Respuesta** | El sistema procesa las solicitudes con cache caliente, responde en < 1s para el percentil 50, < 3s para el percentil 99 |
| **Medida** | P50 < 1s, P99 < 3s, tasa de acierto de cache > 80% |

---

## Decisiones Arquitectónicas

### Decisión 1: Backend propio, no solo consumir API universitaria

| Contexto | Decisión | Consecuencias |
|----------|----------|---------------|
| Los datos académicos están en la API de la UPT, pero SISTA necesita transformarlos, combinarlos con datos propios de tutoría y cachearlos | SISTA tiene su propio backend (FastAPI) que consume la API universitaria, aplica lógica de negocio y expone endpoints optimizados para el frontend | + El frontend no depende de la API de la UPT. + Se puede cachear y transformar datos. + Punto único de integración |

### Decisión 2: Todo en un solo deployable

| Contexto | Decisión | Consecuencias |
|----------|----------|---------------|
| Equipo pequeño, sin necesidad de escalar módulos por separado | Un solo backend con módulos internos separados | + Despliegue simple (Docker Compose). + Una sola base de datos. + Si el equipo crece, se puede separar en servicios independientes |

### Decisión 3: API de la universidad aislada en un adaptador

`services/ → clients/university_api.py` — toda comunicación con la API UPT pasa por este único archivo. Si cambia la API externa, solo se modifica aquí.

### Decisión 4: Proveedores de correo intercambiables

`services/email_service.py` define una interfaz común. `providers/sendgrid.py`, `ses.py`, `smtp.py` la implementan. Se elige uno según variable de entorno.

---

## Lo Que NO Construir (YAGNI)

1. **Microservicios** — Un BFF monolítico basta. Extraer módulos solo si el equipo escala a 3+ equipos.
2. **CQRS / Event Sourcing** — Sin modelos de lectura/escritura divergentes ni auditoría legal.
3. **Colas de mensajes** — El envío de email es síncrono (FastAPI background task es suficiente).
4. **Seed data académica** — Los datos viven en la universidad, no en SISTA.
5. **ORM completo** — `psycopg` directo para 4 tablas es más simple que SQLAlchemy.
6. **Despliegue multi-región / HA** — Una instancia con Docker Compose cubre el caso de uso.
7. **Serverless** — El sistema tiene estado y requiere transformación de datos; serverless agregaría complejidad sin beneficio.

---

## Medición de Éxito

| Atributo de calidad | Indicador | Objetivo |
|---------------------|-----------|----------|
| Rendimiento | Tiempo de carga dashboard (cache caliente) | < 1s |
| Rendimiento | Tiempo de carga dashboard (cache fría) | < 3s |
| Rendimiento | Tasa de acierto de cache | > 80% |
| Disponibilidad | Disponibilidad con fallos de API Univ. | > 99% (sirve cache) |
| Mantenibilidad | Tiempo para agregar nuevo proveedor de email | < 1 hora |
| Seguridad | Tiempo entre intentos de login fallidos | Forzado (rate limiting) |

---

*Documento elaborado para el curso SI-685 Diseño y Arquitectura de Software — 2026-I.*
*Alineado con el formato FD04-EPIS-Informe SAD de Proyecto.*
