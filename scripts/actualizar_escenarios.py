"""
Actualiza los escenarios en ambos Excel basado en el analisis completo del proyecto:
1. Tablas DAS - Proyecto de Unidad 3.xlsx (Escenarios, Escenarios Detalle, Requisitos no funcionales)
2. FORMATO_DOT_VOTING.xlsx (ESCENARIOS, DOT VOTING)
"""

import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from copy import copy

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAS_PATH = os.path.join(BASE_DIR, "entregables", "tablas-das", "Tablas DAS - Proyecto de Unidad 3.xlsx")
DV_PATH = os.path.join(BASE_DIR, "entregables", "dot-voting", "FORMATO_DOT_VOTING.xlsx")

# ─── Styles ───
FONT_BOLD = Font(name="Calibri", size=11, bold=True)
FONT_NORMAL = Font(name="Calibri", size=11)
WRAP = Alignment(wrap_text=True, vertical="top")
THIN_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)

def val(ws, r, c, text):
    cell = ws.cell(row=r, column=c, value=text)
    cell.font = FONT_NORMAL
    cell.alignment = WRAP
    cell.border = THIN_BORDER
    return cell

def label(ws, r, c, text):
    cell = ws.cell(row=r, column=c, value=text)
    cell.font = FONT_BOLD
    cell.alignment = WRAP
    cell.border = THIN_BORDER
    return cell

def clear_sheet_content(ws, start_row=1):
    """Clear all values from a sheet starting from start_row."""
    for row in ws.iter_rows(min_row=start_row, max_row=ws.max_row):
        for c in row:
            try:
                c.value = None
            except AttributeError:
                pass

# ══════════════════════════════════════════════════════════════════
# PART 1: TABLAS DAS
# ══════════════════════════════════════════════════════════════════

def update_tablas_das():
    wb = openpyxl.load_workbook(DAS_PATH)

    # ─── 1.1 ESCENARIOS ──────────────────────────────────────────
    ws = wb["Escenarios"]
    # Clear old data (keep header in row 4)
    for r in range(5, ws.max_row + 1):
        for c in range(2, 5):
            cell = ws.cell(row=r, column=c)
            cell.value = None

    escenarios = [
        (1, "Seguridad - Acceso no autorizado",
         "Evitar el ingreso de usuarios sin credenciales academicas validas de la UPT"),
        (2, "Rendimiento - Consulta de listado",
         "La consulta del listado de estudiantes debe responder en menos de 1 segundo con cache"),
        (3, "Disponibilidad - API universitaria fuera de servicio",
         "El sistema debe permanecer operativo sirviendo datos en cache cuando la API de la UPT falla"),
        (4, "Usabilidad - Nuevo tutor sin capacitacion",
         "Un tutor nuevo debe poder realizar una consulta academica basica sin capacitacion previa"),
        (5, "Seguridad - Confidencialidad de datos",
         "Los datos personales de estudiantes solo deben ser visibles para usuarios autorizados"),
        (6, "Integridad - Registro de entrevistas",
         "El formulario de entrevista debe guardarse completo sin perdida de informacion"),
        (7, "Mantenibilidad - Nuevos modulos",
         "Agregar un nuevo modulo no debe requerir modificar mas de 2 modulos existentes"),
        (8, "Fiabilidad - Respaldo de informacion",
         "El sistema debe contar con mecanismos de respaldo para evitar perdida de datos"),
        (9, "Rendimiento - Filtros y busquedas",
         "Las busquedas con filtros deben actualizar los resultados en menos de 1 segundo"),
        (10, "Seguridad - Roles y permisos",
         "Cada rol (Tutor/a, Estudiante, Administrador) debe tener acceso solo a sus funciones"),
        (11, "Usabilidad - Navegacion intuitiva",
         "El usuario debe poder navegar entre modulos sin perderse ni requerir ayuda externa"),
        (12, "Compatibilidad - Integracion UPT",
         "El sistema debe poder intercambiar informacion con los sistemas existentes de la UPT"),
        (13, "Operabilidad - Gestion de justificaciones",
         "El flujo de justificacion (creacion, revision, derivacion) debe completarse sin pasos de mas"),
        (14, "Escalabilidad - Crecimiento de datos",
         "El sistema debe mantener rendimiento aceptable al crecer a 1000+ estudiantes"),
        (15, "Adaptabilidad - Cambios en API universitaria",
         "Cambios en los endpoints de la API de la UPT no deben afectar el nucleo del sistema"),
        (16, "Mantenibilidad - Nuevo proveedor de correo",
         "Agregar un nuevo servicio de envio de correo sin modificar el codigo existente"),
    ]
    for i, (num, nombre, desc) in enumerate(escenarios):
        val(ws, 5 + i, 2, num)
        val(ws, 5 + i, 3, nombre)
        val(ws, 5 + i, 4, desc)

    # ─── 1.2 ESCENARIOS DETALLE ──────────────────────────────────
    ws = wb["Escenarios Detalle"]
    # Clear all content but keep structure
    clear_sheet_content(ws)

    # Each detailed scenario: 8 rows (title row + 7 attribute rows)
    esc_detalle = [
        # E01 - Seguridad: Acceso no autorizado
        {
            "titulo": "Seguridad - Acceso no autorizado",
            "descripcion": "Evitar el ingreso de usuarios sin credenciales academicas validas de la UPT",
            "escenario": "Un atacante intenta acceder al sistema con credenciales falsas repetidamente desde una conexion remota",
            "origen": "Externo, conexion remota - Atacante sin credenciales",
            "estimulo": "Intento repetido de inicio de sesion con credenciales no registradas en la base de datos",
            "entorno": "Sistema en produccion, cualquier horario, modulo de autenticacion activo",
            "artefacto": "Sistema de autenticacion - formulario de inicio de sesion con CAPTCHA y 2FA",
            "respuesta": "El sistema rechaza el intento, muestra 'Credenciales incorrectas', bloquea temporalmente la IP tras 5 fallos y registra el evento en bitacora",
        },
        # E02 - Rendimiento: Consulta de listado
        {
            "titulo": "Rendimiento - Consulta de listado de estudiantes",
            "descripcion": "La consulta del listado de estudiantes debe responder en menos de 1 segundo con cache",
            "escenario": "50 tutores consultan simultaneamente el listado de estudiantes al inicio del ciclo academico",
            "origen": "Usuarios concurrentes (tutores) consultando el modulo academico",
            "estimulo": "Peticiones simultaneas de consulta de listado de estudiantes con filtros aplicados",
            "entorno": "Produccion, hora pico de uso (inicio de ciclo academico), cache Redis activo",
            "artefacto": "API REST - endpoint de consulta de estudiantes con cache Redis",
            "respuesta": "El sistema responde en < 1s para P50 y < 3s para P99 con tasa de acierto de cache > 80%",
        },
        # E03 - Disponibilidad: API universitaria fuera de servicio
        {
            "titulo": "Disponibilidad - API universitaria fuera de servicio",
            "descripcion": "El sistema debe permanecer operativo sirviendo datos en cache cuando la API de la UPT falla",
            "escenario": "La API universitaria deja de responder durante 30 minutos en horario laboral",
            "origen": "Sistema externo - API de la Universidad Privada de Tacna",
            "estimulo": "La API universitaria falla (timeout) durante consultas de datos academicos",
            "entorno": "Produccion, horario laboral, dependencia de API externa",
            "artefacto": "Circuit breaker en cliente HTTP (clients/university_api.py)",
            "respuesta": "El circuito se abre tras 3 fallos consecutivos. El sistema sirve datos desde cache con nota: 'Los datos pueden no estar actualizados'. El administrador recibe alerta",
        },
        # E04 - Usabilidad: Nuevo tutor sin capacitacion
        {
            "titulo": "Usabilidad - Nuevo tutor sin capacitacion",
            "descripcion": "Un tutor nuevo debe poder realizar una consulta academica basica sin capacitacion previa",
            "escenario": "Un tutor nuevo sin capacitacion previa intenta consultar el listado de estudiantes por primera vez",
            "origen": "Tutor/a sin experiencia en SISTA, primera sesion de uso",
            "estimulo": "El tutor ingresa al modulo de consulta academica y necesita filtrar estudiantes por ciclo y curso",
            "entorno": "Produccion, primera sesion del tutor en el sistema",
            "artefacto": "Modulo de consulta academica - interfaz de filtros y resultados",
            "respuesta": "El sistema presenta una interfaz autodescriptiva con filtros visibles, tooltips y busqueda principal destacada. El tutor completa la consulta en < 2 minutos sin ayuda externa",
        },
        # E05 - Seguridad: Confidencialidad de datos
        {
            "titulo": "Seguridad - Confidencialidad de datos",
            "descripcion": "Los datos personales de estudiantes solo deben ser visibles para usuarios autorizados",
            "escenario": "Un usuario sin permisos de tutoria intenta acceder a los datos personales de un estudiante",
            "origen": "Usuario autenticado pero sin rol de tutor/a",
            "estimulo": "Acceso a la seccion de detalle de estudiante que contiene datos personales y academicos",
            "entorno": "Sistema en operacion normal, usuario con sesion activa pero rol limitado",
            "artefacto": "Modulo de detalle de estudiante - sistema de permisos por rol",
            "respuesta": "El sistema deniega el acceso y muestra mensaje 'No tiene permisos para ver esta informacion'. Se registra el intento en bitacora",
        },
        # E06 - Integridad: Registro de entrevistas
        {
            "titulo": "Integridad - Registro de entrevistas",
            "descripcion": "El formulario de entrevista debe guardarse completo sin perdida de informacion",
            "escenario": "Un tutor completa el formulario de entrevista y ocurre un corte de energia antes de guardar",
            "origen": "Fallao del sistema - corte de energia o cierre inesperado de la aplicacion",
            "estimulo": "El tutor ha ingresado todos los datos de la entrevista (motivos, temas, acuerdos) y ocurre un fallo antes de confirmar",
            "entorno": "Entorno local del tutor, sin conexion a internet, durante el llenado del formulario",
            "artefacto": "Modulo de entrevistas - formulario de registro con autocompletado de datos del estudiante",
            "respuesta": "El sistema debe persistir la informacion de manera que no se pierda ante cierres inesperados. Validacion de campos obligatorios antes del guardado",
        },
        # E07 - Mantenibilidad: Nuevos modulos
        {
            "titulo": "Mantenibilidad - Nuevos modulos",
            "descripcion": "Agregar un nuevo modulo no debe requerir modificar mas de 2 modulos existentes",
            "escenario": "El equipo de desarrollo recibe el requerimiento de agregar un modulo de reportes estadisticos",
            "origen": "Cliente o Product Owner que solicita una nueva funcionalidad",
            "estimulo": "Solicitud formal de implementacion de un nuevo modulo (ej: Reportes estadisticos de entrevistas)",
            "entorno": "Entorno de desarrollo, sistema en fase de mantenimiento evolutivo",
            "artefacto": "Arquitectura del sistema - estructura de modulos y capas",
            "respuesta": "El nuevo modulo se implementa como una carpeta independiente siguiendo la estructura existente. Solo se modifican el menu de navegacion y el enrutador",
        },
        # E08 - Fiabilidad: Respaldo de informacion
        {
            "titulo": "Fiabilidad - Respaldo de informacion",
            "descripcion": "El sistema debe contar con mecanismos de respaldo para evitar perdida de datos",
            "escenario": "La base de datos se corrompe debido a un fallo del disco duro del servidor",
            "origen": "Infraestructura - fallo de hardware en el servidor de base de datos",
            "estimulo": "Corrupcion de la base de datos SQLite que impide el acceso a la informacion",
            "entorno": "Servidor local, sistema en produccion, fallo critico de almacenamiento",
            "artefacto": "Base de datos SQLite del sistema (sistema.db) y mecanismo de respaldo",
            "respuesta": "El administrador restaura la base de datos desde el ultimo respaldo. La perdida de datos no supera las 24 horas de actividad",
        },
        # E09 - Rendimiento: Filtros y busquedas
        {
            "titulo": "Rendimiento - Filtros y busquedas",
            "descripcion": "Las busquedas con filtros deben actualizar los resultados en menos de 1 segundo",
            "escenario": "El tutor aplica multiples filtros (ciclo, curso, docente) para encontrar un estudiante especifico",
            "origen": "Tutor/a que utiliza el modulo de busqueda avanzada de estudiantes",
            "estimulo": "Seleccion de filtros combinados (ciclo=3, curso=Programacion, docente=Juan Perez) y ejecucion de la busqueda",
            "entorno": "Sistema en operacion, base de datos con 100+ estudiantes y multiples relaciones",
            "artefacto": "Modulo de consulta academica - motor de busqueda con filtros en cascada",
            "respuesta": "Los resultados se muestran en la tabla en menos de 1 segundo, ordenados por defecto de menor a mayor rendimiento",
        },
        # E10 - Seguridad: Roles y permisos
        {
            "titulo": "Seguridad - Roles y permisos",
            "descripcion": "Cada rol debe tener acceso solo a sus funciones autorizadas",
            "escenario": "Un estudiante autenticado intenta acceder al modulo de gestion de entrevistas (solo para tutores)",
            "origen": "Estudiante con sesion activa que intenta acceder a funcionalidades administrativas",
            "estimulo": "Navegacion directa a la URL del modulo de entrevistas o intento de accion administrativa",
            "entorno": "Sistema en produccion, estudiante autenticado con credenciales validas",
            "artefacto": "Sistema de control de acceso basado en roles (RBAC)",
            "respuesta": "El sistema deniega el acceso redirigiendo al panel del estudiante. Muestra mensaje indicando que no tiene permisos para esa seccion",
        },
        # E11 - Usabilidad: Navegacion intuitiva
        {
            "titulo": "Usabilidad - Navegacion intuitiva",
            "descripcion": "El usuario debe poder navegar entre modulos sin perderse",
            "escenario": "Un tutor navega desde el listado de estudiantes al detalle, luego al docente y vuelve al listado",
            "origen": "Tutor/a realizando una consulta transversal de informacion academica",
            "estimulo": "Clic en el nombre de un estudiante -> detalle, clic en el docente a cargo -> info del docente, retroceder al listado",
            "entorno": "Sistema en produccion, navegacion entre multiples vistas del modulo academico",
            "artefacto": "Interfaz de usuario - sistema de navegacion con breadcrumbs y enlaces cruzados",
            "respuesta": "El sistema mantiene el contexto de navegacion con breadcrumbs visibles. El usuario puede retroceder facilmente y no pierde los filtros aplicados",
        },
        # E12 - Compatibilidad: Integracion UPT
        {
            "titulo": "Compatibilidad - Integracion con sistemas UPT",
            "descripcion": "El sistema debe intercambiar informacion con los sistemas existentes de la UPT",
            "escenario": "El sistema necesita importar datos academicos (estudiantes, cursos, notas) desde el sistema central de la UPT",
            "origen": "Sistema central de la Universidad Privada de Tacna (API academica)",
            "estimulo": "Solicitud de datos al iniciar el sistema o al consultar informacion academica no cacheada",
            "entorno": "Sistema en produccion, dependencia de la API externa de la UPT",
            "artefacto": "Modulo de integracion - cliente HTTP para API universitaria",
            "respuesta": "El sistema consume la API de la UPT, transforma los datos al formato interno, los cachea en Redis y los expone al frontend. Si la API falla, usa cache como fallback",
        },
        # E13 - Operabilidad: Gestion de justificaciones
        {
            "titulo": "Operabilidad - Gestion de justificaciones",
            "descripcion": "El flujo de justificacion debe completarse sin pasos de mas",
            "escenario": "Un estudiante envia una justificacion, la tutora la evalua y la deriva al docente correspondiente",
            "origen": "Estudiante que justifica su inasistencia y tutora que evalua la justificacion",
            "estimulo": "Creacion de justificacion por parte del estudiante, seguido de evaluacion y derivacion por la tutora",
            "entorno": "Sistema en produccion, flujo completo de justificacion de inasistencias",
            "artefacto": "Modulo de justificaciones - flujo de creacion, evaluacion y derivacion",
            "respuesta": "La justificacion se registra con estado 'Pendiente'. La tutora la evalua y puede aceptar (deriva al docente via correo) o rechazar (notifica al estudiante). Sin pasos redundantes",
        },
        # E14 - Escalabilidad: Crecimiento de datos
        {
            "titulo": "Escalabilidad - Crecimiento de datos",
            "descripcion": "El sistema debe mantener rendimiento aceptable al crecer a 1000+ estudiantes",
            "escenario": "La universidad crece de 100 a 1000+ estudiantes registrados en el sistema de tutoria",
            "origen": "Crecimiento organico de la universidad - nuevos estudiantes cada ciclo",
            "estimulo": "Incremento de datos en la base de datos (10x): estudiantes, cursos, notas, entrevistas, justificaciones",
            "entorno": "Sistema en produccion con 2+ anos de uso continuo",
            "artefacto": "Base de datos SQLite, modulo de consulta academica, cache Redis",
            "respuesta": "El sistema mantiene rendimiento aceptable mediante escalamiento vertical, cache distribuible y consultas paginadas. Las consultas basicas no superan los 3 segundos",
        },
        # E15 - Adaptabilidad: Cambios en API universitaria
        {
            "titulo": "Adaptabilidad - Cambios en API universitaria",
            "descripcion": "Cambios en los endpoints de la API de la UPT no deben afectar el nucleo del sistema",
            "escenario": "La API universitaria cambia sus endpoints y estructura de datos a una nueva version",
            "origen": "Administrador de sistemas de la UPT que actualiza la API academica",
            "estimulo": "Cambio en el endpoint de la API de estudiantes a una nueva version con distinta estructura de datos",
            "entorno": "Cambio planificado, sistema en produccion con previo aviso",
            "artefacto": "Modulo de integracion - cliente HTTP de API universitaria (adapter)",
            "respuesta": "Se modifica un solo archivo adaptador. El resto del sistema (services, routes, frontend) no requiere cambios. Validacion de esquema en la capa adapter",
        },
        # E16 - Mantenibilidad: Nuevo proveedor de correo
        {
            "titulo": "Mantenibilidad - Nuevo proveedor de correo",
            "descripcion": "Agregar un nuevo servicio de envio de correo sin modificar el codigo existente",
            "escenario": "Se necesita agregar un nuevo proveedor de envio de correo sin alterar el nucleo del sistema",
            "origen": "Desarrollador del sistema que recibe el requerimiento de integracion",
            "estimulo": "Solicitud de integrar un nuevo servicio de correo (ej: pasar de SendGrid a AWS SES)",
            "entorno": "Entorno de desarrollo, sistema en fase de mantenimiento evolutivo",
            "artefacto": "Modulo de notificaciones - servicio de envio de correo con interfaz comun",
            "respuesta": "Se crea una nueva clase que implementa la interfaz comun. No se modifica ningun archivo del nucleo. El nuevo proveedor se selecciona via configuracion",
        },
    ]

    row = 1
    for esc in esc_detalle:
        # Title row
        cell_t = ws.cell(row=row, column=2, value=esc["titulo"])
        cell_t.font = Font(name="Calibri", size=11, bold=True, color="1B3A5C")
        cell_t.fill = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
        cell_t.alignment = WRAP
        cell_t.border = THIN_BORDER
        cell_d = ws.cell(row=row, column=3, value=esc["descripcion"])
        cell_d.font = FONT_NORMAL
        cell_d.alignment = WRAP
        cell_d.border = THIN_BORDER
        row += 1

        # Attribute rows
        attrs = [
            ("Descripcion de escenario", esc["escenario"]),
            ("Origen del estimulo", esc["origen"]),
            ("Estimulo", esc["estimulo"]),
            ("Entorno", esc["entorno"]),
            ("Artefacto", esc["artefacto"]),
            ("Respuesta", esc["respuesta"]),
        ]
        for lbl, desc in attrs:
            label(ws, row, 2, lbl)
            val(ws, row, 3, desc)
            row += 1

    # ─── 1.3 REQUISITOS NO FUNCIONALES ────────────────────────────
    ws = wb["Requisitos no funcionales"]
    # Clear data rows (keep header in row 4)
    for r in range(5, ws.max_row + 1):
        for c in range(2, 6):
            cell = ws.cell(row=r, column=c)
            cell.value = None

    rnf_list = [
        ("RNF-01", "Seguridad", "Evitar el ingreso de usuarios fuera del ambito academico de la UPT", "Alta"),
        ("RNF-02", "Seguridad", "Mantener la confidencialidad de la informacion registrada en las entrevistas", "Alta"),
        ("RNF-03", "Seguridad", "Validar el formato del correo institucional (@virtual.upt.pe o @upt.pe)", "Alta"),
        ("RNF-04", "Seguridad", "Implementar verificacion de dos factores (codigo de 6 digitos) para tutores", "Alta"),
        ("RNF-05", "Fiabilidad", "El sistema debe estar disponible en todo momento mas alla del horario laboral", "Media"),
        ("RNF-06", "Fiabilidad", "La informacion debe persistirse de manera que no se pierda ante cierres inesperados", "Alta"),
        ("RNF-07", "Compatibilidad", "Debe poder usar informacion del sistema de la UPT", "Alta"),
        ("RNF-08", "Rendimiento", "Las consultas con filtros deben responder en menos de 3 segundos", "Media"),
        ("RNF-09", "Operabilidad", "El manejo del sistema debe ser intuitivo y facil de usar", "Baja"),
        ("RNF-10", "Seguridad", "Las contrasenas deben almacenarse con hash seguro, no en texto plano", "Alta"),
        ("RNF-11", "Integridad", "Los datos de entrevistas y justificaciones no deben perderse ni alterarse", "Alta"),
        ("RNF-12", "Usabilidad", "La interfaz debe ser clara, ordenada y consistente entre modulos", "Media"),
        ("RNF-13", "Mantenibilidad", "El sistema debe permitir agregar nuevos modulos sin afectar los existentes", "Media"),
        ("RNF-14", "Portabilidad", "El sistema debe funcionar en los navegadores y sistemas operativos mas comunes", "Media"),
        ("RNF-15", "Seguridad", "Visualizar un registro de acciones realizadas en el sistema (bitacora de auditoria)", "Media"),
    ]
    for i, (rid, attr, req, prio) in enumerate(rnf_list):
        val(ws, 5 + i, 2, rid)
        val(ws, 5 + i, 3, attr)
        val(ws, 5 + i, 4, req)
        val(ws, 5 + i, 5, prio)

    wb.save(DAS_PATH)
    print(f"[OK] Tablas DAS actualizado: {len(escenarios)} escenarios, {len(esc_detalle)} detalles, {len(rnf_list)} RNF")


# ══════════════════════════════════════════════════════════════════
# PART 2: FORMATO_DOT_VOTING
# ══════════════════════════════════════════════════════════════════

def update_dot_voting():
    wb = openpyxl.load_workbook(DV_PATH)

    # ─── 2.1 ESCENARIOS sheet ─────────────────────────────────────
    ws = wb["ESCENARIOS"]

    dv_escenarios = [
        ("E1", "Seguridad", "Un usuario no autorizado intenta acceder al sistema y este lo rechaza bloqueando la IP tras 5 fallos", "Administrador"),
        ("E2", "Rendimiento", "La consulta de listado de estudiantes debe cargar en menos de 1 segundo con cache Redis", "Tutor"),
        ("E3", "Disponibilidad", "La API universitaria falla pero el sistema sigue operativo sirviendo datos desde cache", "Administrador"),
        ("E4", "Usabilidad", "Un tutor nuevo debe poder realizar una consulta academica basica en menos de 2 minutos", "Tutor"),
        ("E5", "Seguridad", "Los datos personales de estudiantes solo son visibles para tutores autorizados", "Estudiante"),
        ("E6", "Integridad", "El formulario de entrevista debe guardarse completo incluso ante cierres inesperados", "Tutor"),
        ("E7", "Mantenibilidad", "Agregar un nuevo modulo al sistema no debe requerir modificar mas de 2 modulos existentes", "Desarrollador"),
        ("E8", "Fiabilidad", "El sistema debe contar con respaldos periodicos de la base de datos", "Administrador"),
        ("E9", "Rendimiento", "Las busquedas con filtros combinados deben responder en menos de 1 segundo", "Tutor"),
        ("E10", "Seguridad", "Cada rol (Tutor, Estudiante, Admin) tiene acceso solo a sus funciones autorizadas", "Administrador"),
        ("E11", "Usabilidad", "El usuario debe navegar entre modulos con breadcrumbs sin perder el contexto", "Tutor"),
        ("E12", "Compatibilidad", "El sistema debe integrarse con la API academica de la UPT para importar datos", "Desarrollador"),
        ("E13", "Operabilidad", "El flujo de justificacion (crear, evaluar, derivar) no debe tener pasos redundantes", "Tutor"),
        ("E14", "Escalabilidad", "El sistema debe mantener rendimiento aceptable al crecer a 1000+ estudiantes", "Administrador"),
        ("E15", "Adaptabilidad", "Cambios en la API de la UPT solo requieren modificar un adaptador, no el nucleo", "Desarrollador"),
        ("E16", "Mantenibilidad", "Agregar un nuevo proveedor de correo solo requiere crear una nueva clase", "Desarrollador"),
    ]

    # Fill from row 7 onwards (header is row 6)
    for i, (eid, attr, esc, stkh) in enumerate(dv_escenarios):
        r = 7 + i
        ws.cell(row=r, column=2).value = eid
        ws.cell(row=r, column=3).value = attr
        ws.cell(row=r, column=4).value = esc
        ws.cell(row=r, column=5).value = stkh
        ws.cell(row=r, column=6).value = ""

    # ─── 2.2 DOT VOTING sheet ─────────────────────────────────────
    ws = wb["DOT VOTING"]

    # Fill scenario data from row 12 onwards
    for i, (eid, attr, esc, _) in enumerate(dv_escenarios):
        r = 12 + i
        ws.cell(row=r, column=2).value = eid
        ws.cell(row=r, column=3).value = attr
        ws.cell(row=r, column=4).value = esc

    # Update the formula references to count only actual scenarios (16)
    ws.cell(row=8, column=3).value = "=COUNTA(D12:D27)"

    wb.save(DV_PATH)
    print(f"[OK] FORMATO_DOT_VOTING actualizado: {len(dv_escenarios)} escenarios en ambas hojas")


# ══════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    update_tablas_das()
    update_dot_voting()
    print("¡Escenarios actualizados exitosamente en ambos documentos!")
