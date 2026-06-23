"""
Completa:
1. Tablas DAS - Proyecto de Unidad 3.xlsx (todas las hojas excepto "Requisitos funcionales")
2. Descripcion de Casos de Uso.xlsx (una hoja por caso de uso)

Basado en los requisitos funcionales del Excel y el detalle de casos de uso existente.
Sin referencias a Python, prototipos o implementaciones especificas.
"""

import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.utils import get_column_letter
from copy import copy

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAS_PATH = os.path.join(BASE_DIR, "entregables", "tablas-das", "Tablas DAS - Proyecto de Unidad 3.xlsx")
CU_PATH = os.path.join(BASE_DIR, "entregables", "casos-de-uso", "Descripcion de Casos de Uso.xlsx")

# ─── helpers ───────────────────────────────────────────────────────────────

FONT_BOLD = Font(name="Calibri", size=11, bold=True)
FONT_NORMAL = Font(name="Calibri", size=11)
FONT_TITLE = Font(name="Calibri", size=12, bold=True)
ALIGN_WRAP = Alignment(wrap_text=True, vertical="top")
ALIGN_CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
THIN_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)

def cell(ws, r, c, val, font=None, align=None, border=None):
    cell = ws.cell(row=r, column=c, value=val)
    if font: cell.font = font
    if align: cell.alignment = align
    if border: cell.border = border
    return cell

def label(ws, r, c, text):
    return cell(ws, r, c, text, font=FONT_BOLD, align=ALIGN_WRAP, border=THIN_BORDER)

def val(ws, r, c, text):
    return cell(ws, r, c, text, font=FONT_NORMAL, align=ALIGN_WRAP, border=THIN_BORDER)

def title(ws, r, c, text):
    return cell(ws, r, c, text, font=FONT_TITLE, align=ALIGN_WRAP)

# ═════════════════════════════════════════════════════════════════════════
#  PART 1 — TABLAS DAS
# ═════════════════════════════════════════════════════════════════════════

def update_tablas_das():
    wb = openpyxl.load_workbook(DAS_PATH)

    # ─── 1.1 ESCENARIOS ──────────────────────────────────────────────────

    ws = wb["Escenarios"]
    escenarios = [
        (1, "Seguridad - Acceso no autorizado",
         "Evitar el ingreso de usuarios sin credenciales academicas validas de la UPT"),
        (2, "Rendimiento - Consulta de informacion",
         "La consulta de estudiantes, docentes y cursos debe responder en menos de 3 segundos"),
        (3, "Disponibilidad - Acceso fuera de horario",
         "El sistema debe estar accesible en todo momento, incluso fuera del horario laboral"),
        (4, "Usabilidad - Curva de aprendizaje",
         "Un tutor nuevo debe poder realizar una consulta basica sin capacitacion previa"),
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
    ]
    for i, (num, nombre, desc) in enumerate(escenarios):
        val(ws, 5 + i, 2, num)
        val(ws, 5 + i, 3, nombre)
        val(ws, 5 + i, 4, desc)

    # ─── 1.2 ESCENARIOS DETALLE ──────────────────────────────────────────

    ws = wb["Escenarios Detalle"]
    # unmerge & clear
    for mr in list(ws.merged_cells.ranges):
        ws.unmerge_cells(str(mr))
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for c in row:
            try:
                c.value = None
            except AttributeError:
                pass

    esc_detalle = [
        {
            "titulo": "Seguridad",
            "descripcion": "Evitar el ingreso de usuarios fuera del ambito academico de la UPT",
            "escenario": "Un usuario no autorizado intenta acceder al sistema con credenciales no registradas",
            "validacion": "El sistema rechaza el acceso y muestra un mensaje de error indicando credenciales incorrectas",
            "origen": "Usuario externo que intenta acceder sin estar registrado",
            "estimulo": "Intento de inicio de sesion con correo y contrasena no registrados en la base de datos",
            "entorno": "Sistema en operacion normal, modulo de autenticacion activo",
            "artefacto": "Modulo de inicio de sesion - formulario de autenticacion",
            "respuesta": "Se muestra mensaje 'Credenciales incorrectas'. Se registra el intento fallido. No se crea sesion.",
        },
        {
            "titulo": "Rendimiento",
            "descripcion": "La consulta de informacion academica debe responder en menos de 3 segundos",
            "escenario": "El tutor consulta la lista de estudiantes con filtros aplicados",
            "validacion": "Los resultados se muestran en la tabla en menos de 3 segundos desde que se aplica el filtro",
            "origen": "Tutor/a selecciona filtros de busqueda en el modulo de estudiantes",
            "estimulo": "Aplicacion de filtros (ciclo, curso, docente) para consultar estudiantes",
            "entorno": "Sistema en operacion, base de datos con multiples tablas y relaciones",
            "artefacto": "Modulo de consulta de informacion academica",
            "respuesta": "Tabla de resultados actualizada con los datos filtrados, ordenados por defecto de menor a mayor rendimiento",
        },
        {
            "titulo": "Disponibilidad",
            "descripcion": "El sistema debe estar accesible en todo momento, incluso fuera del horario laboral",
            "escenario": "Un tutor accede al sistema un domingo por la noche para revisar justificaciones pendientes",
            "validacion": "El sistema inicia correctamente y permite todas las operaciones de consulta y gestion",
            "origen": "Tutor/a ejecuta el sistema desde su computadora",
            "estimulo": "Inicio del sistema fuera del horario laboral convencional",
            "entorno": "Entorno local, sin dependencia de conexion a internet externa",
            "artefacto": "Sistema completo de gestion academica",
            "respuesta": "Ventana de inicio de sesion se muestra. El tutor puede autenticarse y acceder a todos los modulos disponibles.",
        },
    ]

    row = 1
    for esc in esc_detalle:
        title(ws, row, 2, esc["titulo"])
        val(ws, row, 3, esc["descripcion"])
        row += 1
        label(ws, row, 2, "Descripcion de escenario")
        val(ws, row + 1, 2, esc["escenario"])
        label(ws, row + 2, 2, "Validacion del escenario")
        val(ws, row + 3, 2, esc["validacion"])
        label(ws, row + 4, 2, "Origen del estimulo")
        val(ws, row + 4, 3, esc["origen"])
        label(ws, row + 5, 2, "Estimulo")
        val(ws, row + 5, 3, esc["estimulo"])
        label(ws, row + 6, 2, "Entorno")
        val(ws, row + 6, 3, esc["entorno"])
        label(ws, row + 7, 2, "Artefacto")
        val(ws, row + 7, 3, esc["artefacto"])
        label(ws, row + 8, 2, "Respuesta")
        val(ws, row + 8, 3, esc["respuesta"])
        row += 10

    # ─── 1.3 REQUISITOS NO FUNCIONALES ───────────────────────────────────

    ws = wb["Requisitos no funcionales"]
    # clear everything after header (rows 5+)
    for row in ws.iter_rows(min_row=5, max_row=ws.max_row):
        for c in row:
            try:
                c.value = None
            except AttributeError:
                pass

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
    ]
    for i, (rid, attr, req, prio) in enumerate(rnf_list):
        val(ws, 5 + i, 2, rid)
        val(ws, 5 + i, 3, attr)
        val(ws, 5 + i, 4, req)
        val(ws, 5 + i, 5, prio)

    # ─── 1.4 RESTRICCIONES ───────────────────────────────────────────────

    ws = wb["Restricciones"]
    for row in ws.iter_rows(min_row=4, max_row=ws.max_row):
        for c in row:
            try:
                c.value = None
            except AttributeError:
                pass

    restricciones = [
        ("R01", "El sistema debe funcionar como aplicacion web.",
         "El cliente desea tener acceso al sistema desde cualquier lugar"),
        ("R02", "El sistema debe permitir acceso solo a usuarios autenticados.",
         "Proteger la informacion academica y personal de los estudiantes"),
        ("R03", "El sistema debe controlar permisos segun el rol del usuario (Tutor/a, Estudiante, Administrador).",
         "Cada rol tiene funciones distintas que deben estar acotadas"),
        ("R04", "El sistema debe presentar una interfaz clara, ordenada y responsiva.",
         "Facilitar la adopcion por parte de tutores con diferente nivel de habilidad tecnica"),
        ("R05", "El sistema debe estar organizado bajo una arquitectura por capas (presentacion, negocio, datos).",
         "Facilitar el mantenimiento y la escalabilidad del sistema"),
        ("R06", "El sistema debe facilitar el mantenimiento del codigo mediante separacion de responsabilidades.",
         "Permitir que distintos desarrolladores trabajen en modulos separados"),
        ("R07", "El sistema debe registrar acciones importantes en una bitacora de auditoria.",
         "Permitir la trazabilidad de las acciones realizadas por los usuarios"),
        ("R08", "El sistema debe responder rapidamente en sus operaciones principales.",
         "Garantizar una experiencia de usuario fluida y productiva"),
        ("R09", "El sistema debe proteger la informacion segun el perfil del usuario.",
         "Cumplir con las politicas de confidencialidad y proteccion de datos"),
    ]
    for i, (rid, rest, arg) in enumerate(restricciones):
        val(ws, 4 + i, 2, rid)
        val(ws, 4 + i, 3, rest)
        val(ws, 4 + i, 4, arg)

    # ─── 1.5 PRIORIZACION DE REQUERIMIENTOS ──────────────────────────────

    ws = wb["Priorizacion de requerimientos"]
    for row in ws.iter_rows(min_row=3, max_row=ws.max_row):
        for c in row:
            try:
                c.value = None
            except AttributeError:
                pass

    prioridades = [
        ("RF-1",  "Iniciar sesion con correo institucional y contrasena", "Alta"),
        ("RF-9",  "Justificar inasistencia por parte del estudiante", "Alta"),
        ("RF-10", "Evaluar justificaciones de inasistencias", "Alta"),
        ("RF-6",  "Gestionar entrevistas programadas", "Alta"),
        ("RF-14", "Gestionar los usuarios de tutor/a del sistema", "Alta"),
        ("RF-2",  "Consultar informacion de estudiantes, docentes y cursos", "Media"),
        ("RF-7",  "Guardar registro de la entrevista mediante un formulario", "Media"),
        ("RF-11", "Derivar justificaciones a docentes", "Media"),
        ("RF-12", "Guardar registro de justificacion de inasistencias", "Media"),
        ("RF-13", "Consultar entrevistas pendientes en un calendario", "Media"),
        ("RF-15", "Visualizar un registro de acciones realizadas en el sistema", "Media"),
        ("RF-8",  "Enlazar entrevistas en caso de seguimiento", "Baja"),
    ]
    for i, (rid, req, prio) in enumerate(prioridades):
        val(ws, 3 + i, 2, rid)
        val(ws, 3 + i, 3, req)
        val(ws, 3 + i, 4, prio)

    # ─── 1.6 DETALLES CASOS DE USO (cleanup) ─────────────────────────────

    ws = wb["Detalles Casos de Uso"]
    # Already has content but may have inconsistencies.
    # Fix: ensure each header row has "Prioridad" in column E where missing.
    # Check each module section and add "Prioridad" header + values where needed.
    modules_found = []
    for r in range(1, ws.max_row + 1):
        b = ws.cell(row=r, column=2).value
        if b and str(b).startswith("MODULO DE"):
            modules_found.append((r, b))
        # If we find a header row without "Prioridad" in E, add it
        if b == "ID":
            e = ws.cell(row=r, column=5).value
            if e is None:
                ws.cell(row=r, column=5).value = "Prioridad"
                ws.cell(row=r, column=5).font = FONT_BOLD

    # Add missing priority values for rows that have RF but no priority
    for r in range(1, ws.max_row + 1):
        b = ws.cell(row=r, column=2).value
        e = ws.cell(row=r, column=5).value
        if b and str(b).startswith("RF-") and (e is None or e == ""):
            # Assign priority based on Detalles content references
            ws.cell(row=r, column=5).value = "Media"
            ws.cell(row=r, column=5).font = FONT_NORMAL
            ws.cell(row=r, column=5).alignment = ALIGN_CENTER

    wb.save(DAS_PATH)
    print(f"[OK] Tablas DAS actualizado")


# ═════════════════════════════════════════════════════════════════════════
#  PART 2 — DESCRIPCION DE CASOS DE USO
# ═════════════════════════════════════════════════════════════════════════

# Content for each use case
USECASES = [
    {
        "id": "CU-01",
        "nombre": "Iniciar sesion",
        "req": "RF-1",
        "actores": "Tutor/a, Estudiante",
        "descripcion": "Validar las credenciales del usuario registrado en el sistema. El tutor/a ingresa con correo institucional (@virtual.upt.pe o @upt.pe) y contrasena, ademas debe resolver un captcha y en el caso del tutor/a se incluye una verificacion de dos factores mediante codigo de 6 digitos enviado a su correo.",
        "referencias": "Modulo de autenticacion, formulario de inicio de sesion, componente CAPTCHA, modulo de verificacion 2FA",
        "anexos": "Anexo A: matriz general de casos de uso.",
        "precondiciones": "El usuario Tutor/a debe estar registrado en la base de datos del sistema. En caso del usuario Estudiante, debe estar registrado en el sistema de la universidad con correo @virtual.upt.pe.",
        "postcondiciones": "Ingreso al panel principal con sesion activa. En caso de credenciales incorrectas se muestra un mensaje de advertencia. Para el usuario Tutor/a tambien se incluye la verificacion de codigo de 6 digitos.",
        "flujo_normal": [
            ("Tutor/a: Ingresa su correo institucional (@virtual.upt.pe o @upt.pe) y contrasena.\nEstudiante: Ingresa su correo institucional (@virtual.upt.pe) y contrasena.",
             "Recibe los datos y verifica que no esten vacios y que el correo cumpla con el formato institucional."),
            ("Resuelve el captcha presentado en pantalla.",
             "Procesa la respuesta del captcha y valida que sea correcta."),
            ("Presiona el boton Ingresar.",
             "Valida las credenciales contra la base de datos correspondiente. Para tutor/a usa la BD del sistema. Para estudiante usa la BD de la universidad. Si es tutor/a, envia token de verificacion al correo."),
            ("Tutor/a: Ingresa el codigo de 6 digitos recibido en su correo.",
             "Valida el codigo de verificacion. Si es correcto, permite el ingreso."),
            ("Visualiza el panel principal del sistema.",
             "Carga el panel principal con las opciones disponibles segun el rol del usuario."),
        ],
        "excepciones": [
            {
                "codigo": "E001",
                "nombre": "Campos vacios",
                "pasos": [
                    ("Ingresa uno o ambos campos vacios (correo y contrasena).",
                     "Muestra el mensaje: 'Ingrese usuario y contrasena'."),
                    ("Ingresa las credenciales completas.",
                     "Permite reintentar el inicio de sesion."),
                ]
            },
            {
                "codigo": "E002",
                "nombre": "Credenciales incorrectas",
                "pasos": [
                    ("Ingresa credenciales que no coinciden con ningun registro.",
                     "Muestra el mensaje: 'Credenciales incorrectas'."),
                    ("Reingresa con credenciales correctas.",
                     "Vuelve a ejecutar la validacion de acceso."),
                ]
            },
            {
                "codigo": "E003",
                "nombre": "Captcha incorrecto",
                "pasos": [
                    ("Ingresa una respuesta incorrecta al captcha.",
                     "Muestra el mensaje: 'Captcha incorrecto' y genera un nuevo captcha."),
                    ("Resuelve correctamente el nuevo captcha.",
                     "Continua con el proceso de autenticacion."),
                ]
            },
            {
                "codigo": "E004",
                "nombre": "Codigo de verificacion incorrecto",
                "pasos": [
                    ("Tutor/a ingresa un codigo de 6 digitos incorrecto.",
                     "Muestra el mensaje: 'Codigo de verificacion incorrecto'."),
                    ("Reingresa el codigo correcto.",
                     "Valida el codigo y completa la autenticacion."),
                ]
            },
        ],
    },
    {
        "id": "CU-02",
        "nombre": "Consultar informacion academica",
        "req": "RF-2",
        "actores": "Tutor/a",
        "descripcion": "Permite al tutor/a consultar la informacion de estudiantes, docentes y cursos. Incluye listado de estudiantes con filtros por ciclo, curso y docente; visualizacion de datos del estudiante (codigo, nombres, apellidos, ciclo, curso, promedio); informacion del docente a cargo; detalle de notas por unidad y datos de contacto del alumno.",
        "referencias": "Modulo de estudiantes, modulo de consulta academica, modulo de detalle de estudiante",
        "anexos": "Anexo A: matriz general de casos de uso.",
        "precondiciones": "El tutor/a debe haber iniciado sesion correctamente. Deben existir estudiantes, cursos y docentes registrados en el sistema.",
        "postcondiciones": "El sistema muestra la informacion solicitada (listado de estudiantes, detalle de estudiante, datos del curso o docente segun la consulta realizada).",
        "flujo_normal": [
            ("Ingresa al modulo de estudiantes o consulta academica desde el panel principal.",
             "Carga la interfaz de consulta con los filtros disponibles."),
            ("Selecciona filtros de busqueda: ciclo, curso y/o docente.",
             "Filtra los estudiantes segun los criterios seleccionados. Por defecto ordena de menor a mayor rendimiento."),
            ("Revisa la tabla de resultados con los datos de los estudiantes.",
             "Muestra codigo, nombres, apellidos, ciclo, curso y promedio de la unidad actual."),
            ("Selecciona un estudiante para ver su detalle.",
             "Muestra la informacion completa del estudiante: datos personales, cursos que lleva, notas desglosadas por unidad, datos de contacto y docente a cargo."),
            ("Consulta las notas del estudiante por curso y unidad.",
             "Muestra las notas desglosadas: actitudinales, trabajos y examenes por cada unidad."),
        ],
        "excepciones": [
            {
                "codigo": "E001",
                "nombre": "Sin resultados de busqueda",
                "pasos": [
                    ("Aplica filtros que no generan resultados.",
                     "Muestra la tabla vacia indicando que no hay registros."),
                    ("Cambia los filtros de busqueda.",
                     "Recarga los resultados con los nuevos criterios."),
                ]
            },
            {
                "codigo": "E002",
                "nombre": "Estudiante sin datos completos",
                "pasos": [
                    ("Selecciona un estudiante con informacion incompleta.",
                     "Muestra los datos disponibles y senala los campos sin informacion."),
                    ("Consulta otro estudiante o actualiza los datos.",
                     "Carga la informacion del nuevo estudiante seleccionado."),
                ]
            },
        ],
    },
    {
        "id": "CU-03",
        "nombre": "Gestionar entrevistas",
        "req": "RF-6, RF-7, RF-8",
        "actores": "Tutor/a",
        "descripcion": "Permite al tutor/a gestionar las entrevistas programadas con estudiantes: crear, ver, editar y enlazar entrevistas. Incluye formulario con autocompletado de datos del estudiante mediante codigo, registro de motivos, temas a tratar (con checklist), apuntes previos, derivaciones y acuerdos para seguimiento.",
        "referencias": "Modulo de entrevistas, formulario de entrevista, modulo de seguimiento",
        "anexos": "Anexo A: matriz general de casos de uso.",
        "precondiciones": "El tutor/a debe haber iniciado sesion. Deben existir estudiantes registrados en el sistema.",
        "postcondiciones": "La entrevista queda registrada en el sistema con todos sus datos. Se genera un reporte PDF si se solicita.",
        "flujo_normal": [
            ("Ingresa al modulo de entrevistas desde el panel principal.",
             "Carga el listado de entrevistas programadas y la opcion de crear nueva."),
            ("Selecciona 'Nueva entrevista'.",
             "Abre el formulario de entrevista con campos para datos del estudiante."),
            ("Ingresa el codigo del estudiante y los datos se autocompletan.",
             "Autocompleta nombres, apellidos, DNI, carrera y ciclo del estudiante."),
            ("Registra el motivo de la entrevista, los temas a tratar y los apuntes previos.",
             "Guarda la informacion ingresada y permite crear checklist de temas."),
            ("Durante la entrevista, registra lo conversado y los acuerdos establecidos.",
             "Guarda las notas de la entrevista y los acuerdos para seguimiento."),
            ("Finaliza la entrevista y opcionalmente registra una derivacion.",
             "Guarda el formulario completo. Genera PDF si se solicita. Permite enlazar con futuras entrevistas de seguimiento."),
        ],
        "excepciones": [
            {
                "codigo": "E001",
                "nombre": "Codigo de estudiante no encontrado",
                "pasos": [
                    ("Ingresa un codigo de estudiante que no existe.",
                     "Muestra el mensaje: 'Estudiante no encontrado'."),
                    ("Ingresa un codigo valido.",
                     "Autocompleta los datos del estudiante."),
                ]
            },
            {
                "codigo": "E002",
                "nombre": "Campos obligatorios incompletos",
                "pasos": [
                    ("Intenta guardar la entrevista sin completar campos requeridos.",
                     "Muestra mensaje indicando los campos faltantes."),
                    ("Completa la informacion requerida.",
                     "Permite guardar la entrevista."),
                ]
            },
        ],
    },
    {
        "id": "CU-04",
        "nombre": "Justificar inasistencia",
        "req": "RF-9",
        "actores": "Estudiante",
        "descripcion": "Permite al estudiante crear y enviar una justificacion de inasistencia especificando el curso, motivo, fecha de la inasistencia y adjuntando evidencias. La justificacion queda en estado 'Pendiente de revision' para que la tutora la evalue.",
        "referencias": "Modulo de justificaciones, formulario de justificacion",
        "anexos": "Anexo A: matriz general de casos de uso.",
        "precondiciones": "El estudiante debe haber iniciado sesion con su correo institucional.",
        "postcondiciones": "La justificacion queda registrada con estado 'Pendiente de revision' y queda disponible para que la tutora la evalue.",
        "flujo_normal": [
            ("Ingresa al modulo de justificaciones desde su panel.",
             "Carga la interfaz de justificaciones con opcion de crear nueva."),
            ("Selecciona 'Nueva justificacion'.",
             "Abre el formulario de justificacion."),
            ("Especifica el curso, motivo, fecha de inasistencia y adjunta evidencias.",
             "Valida los campos y prepara la justificacion para envio."),
            ("Envia la justificacion.",
             "Registra la justificacion con estado 'Pendiente de revision' y la pone a disposicion de la tutora."),
            ("Revisa el estado de su justificacion en el historial.",
             "Muestra el listado de justificaciones enviadas con su estado actual."),
        ],
        "excepciones": [
            {
                "codigo": "E001",
                "nombre": "Sin evidencias adjuntas",
                "pasos": [
                    ("Intenta enviar la justificacion sin adjuntar evidencias.",
                     "Muestra una advertencia pero permite continuar sin evidencias."),
                    ("Confirma el envio sin evidencias.",
                     "Registra la justificacion sin archivos adjuntos."),
                ]
            },
        ],
    },
    {
        "id": "CU-05",
        "nombre": "Evaluar justificaciones de inasistencias",
        "req": "RF-10, RF-11, RF-12",
        "actores": "Tutor/a",
        "descripcion": "Permite a la tutora revisar el listado de justificaciones enviadas por los estudiantes, evaluar su validez, cambiarlas de estado y derivarlas al docente correspondiente. Incluye el envio de correo electronico al docente con la informacion de la justificacion.",
        "referencias": "Modulo de justificaciones, modulo de evaluacion, servicio de correo",
        "anexos": "Anexo A: matriz general de casos de uso.",
        "precondiciones": "Deben existir justificaciones enviadas por estudiantes con estado 'Pendiente de revision'.",
        "postcondiciones": "La justificacion cambia a estado 'Revisada y Aceptada' o 'Rechazada'. Si es aceptada, se deriva al docente via correo electronico.",
        "flujo_normal": [
            ("Ingresa al modulo de justificaciones desde su panel.",
             "Carga el listado de justificaciones pendientes de revision."),
            ("Selecciona una justificacion para revisar.",
             "Muestra los detalles de la justificacion: estudiante, curso, motivo, fecha, evidencias."),
            ("Evalua la justificacion y decide si es valida.",
             "Presenta las opciones: Aceptar o Rechazar."),
            ("Si acepta, redacta un comentario adicional y confirma la derivacion.",
             "Cambia el estado a 'Revisada y Aceptada'. Envia correo al docente con la informacion de la justificacion, evidencias y comentario de la tutora."),
            ("Si rechaza, ingresa el motivo del rechazo.",
             "Cambia el estado a 'Rechazada' y notifica al estudiante."),
            ("Consulta el historial de justificaciones con filtros.",
             "Muestra el historial completo con opciones de filtro por codigo, nombre y curso."),
        ],
        "excepciones": [
            {
                "codigo": "E001",
                "nombre": "Error al enviar correo al docente",
                "pasos": [
                    ("La justificacion se acepta pero el correo no se envía.",
                     "Muestra mensaje de error de envio. La justificacion queda aceptada pero pendiente de notificacion."),
                    ("Reintenta el envio del correo.",
                     "Vuelve a intentar el envio de la notificacion."),
                ]
            },
        ],
    },
    {
        "id": "CU-06",
        "nombre": "Consultar calendario de entrevistas",
        "req": "RF-13",
        "actores": "Tutor/a",
        "descripcion": "Permite al tutor/a consultar las entrevistas programadas y pendientes en una vista de calendario. Muestra las citas del dia y permite visualizar los detalles de cada entrevista programada.",
        "referencias": "Modulo de calendario, modulo de entrevistas",
        "anexos": "Anexo A: matriz general de casos de uso.",
        "precondiciones": "Deben existir entrevistas programadas en el sistema.",
        "postcondiciones": "El sistema muestra el calendario con las citas pendientes y permite acceder al detalle de cada una.",
        "flujo_normal": [
            ("Ingresa al modulo de calendario desde el panel principal.",
             "Carga la vista de calendario con las citas del dia actual."),
            ("Navega entre fechas para ver entrevistas programadas.",
             "Muestra las entrevistas agendadas para la fecha seleccionada."),
            ("Selecciona una entrevista en el calendario.",
             "Muestra los datos basicos de la entrevista: estudiante, hora, motivo."),
            ("Hace clic en la entrevista para ver detalle.",
             "Abre el detalle completo de la entrevista programada."),
        ],
        "excepciones": [
            {
                "codigo": "E001",
                "nombre": "Sin entrevistas en la fecha seleccionada",
                "pasos": [
                    ("Selecciona una fecha sin entrevistas programadas.",
                     "Muestra el calendario sin citas y un mensaje indicando que no hay entrevistas."),
                    ("Selecciona otra fecha.",
                     "Actualiza la vista con las citas de la nueva fecha."),
                ]
            },
        ],
    },
    {
        "id": "CU-07",
        "nombre": "Gestionar usuarios del sistema",
        "req": "RF-14",
        "actores": "Administrador",
        "descripcion": "Permite al administrador gestionar los usuarios de tipo tutor/a del sistema: crear nuevas cuentas, modificar datos existentes, desactivar cuentas y asignar permisos segun el rol.",
        "referencias": "Modulo de administrador, modulo de gestion de usuarios",
        "anexos": "Anexo A: matriz general de casos de uso.",
        "precondiciones": "El administrador debe haber iniciado sesion con permisos de administracion.",
        "postcondiciones": "El usuario tutor/a queda registrado, modificado o desactivado segun la accion realizada.",
        "flujo_normal": [
            ("Ingresa al modulo de administracion desde su panel.",
             "Carga el modulo de administracion con las opciones de gestion."),
            ("Selecciona 'Gestionar usuarios'.",
             "Muestra el listado de usuarios registrados en el sistema."),
            ("Selecciona 'Nuevo usuario'.",
             "Abre el formulario de registro con campos: nombre, correo, rol, contrasena."),
            ("Completa los datos del nuevo tutor/a y confirma.",
             "Valida los datos, verifica que el correo no este duplicado y crea el usuario."),
            ("Selecciona un usuario existente para modificar o desactivar.",
             "Carga los datos del usuario y permite editar campos o cambiar el estado."),
        ],
        "excepciones": [
            {
                "codigo": "E001",
                "nombre": "Correo electronico duplicado",
                "pasos": [
                    ("Intenta registrar un usuario con un correo ya existente.",
                     "Muestra el mensaje: 'El correo ya esta registrado'."),
                    ("Ingresa un correo diferente.",
                     "Permite continuar con el registro."),
                ]
            },
        ],
    },
    {
        "id": "CU-08",
        "nombre": "Visualizar bitacora del sistema",
        "req": "RF-15",
        "actores": "Administrador",
        "descripcion": "Permite al administrador visualizar un registro de acciones realizadas en el sistema, incluyendo inicios de sesion, creacion de entrevistas, evaluacion de justificaciones y otras operaciones relevantes.",
        "referencias": "Modulo de administrador, modulo de bitacora",
        "anexos": "Anexo A: matriz general de casos de uso.",
        "precondiciones": "El administrador debe haber iniciado sesion con permisos de administracion.",
        "postcondiciones": "El sistema muestra el registro de acciones con opciones de filtro por fecha, usuario y tipo de accion.",
        "flujo_normal": [
            ("Ingresa al modulo de administracion desde su panel.",
             "Carga el modulo de administracion."),
            ("Selecciona 'Bitacora del sistema'.",
             "Muestra el registro de acciones ordenado por fecha (mas recientes primero)."),
            ("Aplica filtros para acotar la busqueda.",
             "Filtra por rango de fechas, usuario o tipo de accion."),
            ("Revisa los registros de la bitacora.",
             "Muestra fecha, usuario, accion realizada y detalle de cada evento."),
        ],
        "excepciones": [
            {
                "codigo": "E001",
                "nombre": "Sin registros en el periodo seleccionado",
                "pasos": [
                    ("Aplica filtros que no generan resultados.",
                     "Muestra la tabla vacia indicando que no hay registros."),
                    ("Cambia los filtros de busqueda.",
                     "Actualiza los resultados con los nuevos criterios."),
                ]
            },
        ],
    },
]


def update_casos_de_uso():
    wb = openpyxl.load_workbook(CU_PATH)

    # rename existing sheet
    if "Hoja 1" in wb.sheetnames:
        wb["Hoja 1"].title = "CU-01"

    # create sheets for CU-02 through CU-08 if they don't exist
    for uc in USECASES:
        if uc["id"] not in wb.sheetnames:
            wb.create_sheet(uc["id"])

    # populate each sheet
    for uc in USECASES:
        ws = wb[uc["id"]]
        # clear existing content (except column widths)
        for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
            for c in row:
                try:
                    c.value = None
                except AttributeError:
                    pass
        for mr in list(ws.merged_cells.ranges):
            ws.unmerge_cells(str(mr))

        # set column widths
        ws.column_dimensions["A"].width = 3
        ws.column_dimensions["B"].width = 20
        ws.column_dimensions["C"].width = 40
        ws.column_dimensions["D"].width = 45

        # styles for this doc
        bfont = Font(name="Times New Roman", size=12, bold=True)
        nfont = Font(name="Times New Roman", size=12)
        swrap = Alignment(wrap_text=True, vertical="top")
        nwrap = Alignment(wrap_text=True, vertical="top")

        def L(row, col, text, merged_to=None):
            c = ws.cell(row=row, column=col, value=text)
            c.font = bfont
            c.alignment = swrap
            if merged_to:
                ws.merge_cells(start_row=row, start_column=col, end_row=row, end_column=merged_to)

        def V(row, col, text, merged_to=None):
            c = ws.cell(row=row, column=col, value=text)
            c.font = nfont
            c.alignment = nwrap
            if merged_to:
                ws.merge_cells(start_row=row, start_column=col, end_row=row, end_column=merged_to)

        def M(row, col_from, col_to):
            ws.merge_cells(start_row=row, start_column=col_from, end_row=row, end_column=col_to)

        r = 2  # start row (row 1 is empty for spacing)
        L(r, 2, "Id Caso de Uso"); V(r, 3, uc["id"]); M(r, 3, 4); r += 1
        L(r, 2, "Nombre"); V(r, 3, uc["nombre"]); M(r, 3, 4); r += 1
        L(r, 2, "Tipo"); V(r, 3, "Obligatorio (X) / Opcional ( )"); M(r, 3, 4); r += 1
        L(r, 2, "Requisito ID (RF)"); V(r, 3, uc["req"]); M(r, 3, 4); r += 1
        L(r, 2, "Version"); V(r, 3, "1.0"); M(r, 3, 4); r += 1
        L(r, 2, "Autor"); V(r, 3, "SISTA"); M(r, 3, 4); r += 1
        L(r, 2, "Actores"); V(r, 3, uc["actores"]); M(r, 3, 4); r += 1
        L(r, 2, "Interaccion"); V(r, 3, "Fase de Elaboracion / Iteracion 2.0"); M(r, 3, 4); r += 1
        L(r, 2, "Descripcion"); V(r, 3, uc["descripcion"]); M(r, 3, 4); r += 1
        L(r, 2, "Referencias"); V(r, 3, uc["referencias"]); M(r, 3, 4); r += 1
        L(r, 2, "Anexos"); V(r, 3, uc["anexos"]); M(r, 3, 4); r += 1
        L(r, 2, "Precondiciones"); V(r, 3, uc["precondiciones"]); M(r, 3, 4); r += 1
        L(r, 2, "PostCondiciones"); V(r, 3, uc["postcondiciones"]); M(r, 3, 4); r += 1

        # Flujo Normal
        M(r, 2, 4)
        c = ws.cell(row=r, column=2, value="Flujo Normal de eventos")
        c.font = bfont; c.alignment = Alignment(horizontal="center", wrap_text=True)
        r += 1

        # Header: Usuario | Sistema
        M(r, 2, 3)
        c1 = ws.cell(row=r, column=2, value="Usuario")
        c1.font = bfont; c1.alignment = swrap
        c2 = ws.cell(row=r, column=4, value="Sistema")
        c2.font = bfont; c2.alignment = swrap
        r += 1

        for usuario, sistema in uc["flujo_normal"]:
            M(r, 2, 3)
            V(r, 2, usuario)
            V(r, 4, sistema)
            r += 1

        # Exception flows
        for exc in uc["excepciones"]:
            M(r, 2, 4)
            c = ws.cell(row=r, column=2, value=f"Flujo de excepcion {exc['codigo']} - {exc['nombre']}")
            c.font = bfont; c.alignment = Alignment(horizontal="center", wrap_text=True)
            r += 1

            M(r, 2, 3)
            c1 = ws.cell(row=r, column=2, value="Usuario")
            c1.font = bfont; c1.alignment = swrap
            c2 = ws.cell(row=r, column=4, value="Sistema")
            c2.font = bfont; c2.alignment = swrap
            r += 1

            for usuario, sistema in exc["pasos"]:
                M(r, 2, 3)
                V(r, 2, usuario)
                V(r, 4, sistema)
                r += 1

        # Anexos footer
        r += 1
        M(r, 2, 4)
        c = ws.cell(row=r, column=2, value="Anexos")
        c.font = bfont; c.alignment = swrap
        r += 1
        M(r, 2, 4)
        c = ws.cell(row=r, column=2, value=uc["anexos"])
        c.font = nfont; c.alignment = nwrap

    # order sheets: move CU-01 to CU-08 to front
    sheet_names = [uc["id"] for uc in USECASES]
    for i, name in enumerate(sheet_names):
        if name in wb.sheetnames:
            idx = wb.sheetnames.index(name)
            wb.move_sheet(name, offset=i - idx)

    wb.save(CU_PATH)
    print(f"[OK] Descripcion de Casos de Uso actualizado ({len(USECASES)} casos)")


# ─── MAIN ──────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    update_tablas_das()
    update_casos_de_uso()
    print("¡Documentos completados exitosamente!")
