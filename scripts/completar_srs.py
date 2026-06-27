import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement
from lxml import etree
from datetime import date

DOC_PATH = r"C:\Users\NAVI\Desktop\DAS_U3_PROYECTO\entregables\FD03_SRS_U03_TARQUI - MAMANI - QUISPE - CONDORI.docx"
DIAGRAMS = r"C:\Users\NAVI\Desktop\DAS_U3_PROYECTO\diagramas"

def make_paragraph(text, bold=False, size=11, color=None, align=None):
    """Create a w:p element."""
    ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    if align:
        jc = OxmlElement('w:jc')
        jc.set(qn('w:val'), align)
        pPr.append(jc)
    p.append(pPr)
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    if bold:
        b = OxmlElement('w:b')
        rPr.append(b)
    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), str(size * 2))
    rPr.append(sz)
    if color:
        clr = OxmlElement('w:color')
        clr.set(qn('w:val'), '{:02X}{:02X}{:02X}'.format(*color))
        rPr.append(clr)
    r.append(rPr)
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    r.append(t)
    p.append(r)
    return p

def make_bullet(text, level=0):
    """Create a bullet paragraph element."""
    ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    if level > 0:
        ind = OxmlElement('w:ind')
        ind.set(qn('w:left'), str(720 + level * 720))
        pPr.append(ind)
    buFont = OxmlElement('w:buFont')
    buFont.set(qn('w:ascii'), 'Symbol')
    pPr.append(buFont)
    p.append(pPr)
    r = OxmlElement('w:r')
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    r.append(t)
    p.append(r)
    return p

def make_image_para(image_path, width_inches=5.5):
    """Create a paragraph with inline image."""
    doc_temp = Document()
    run = doc_temp.add_paragraph().add_run()
    run.add_picture(image_path, width=Inches(width_inches))
    p_elem = run._element
    while p_elem.tag != qn('w:p'):
        p_elem = p_elem.getparent()
    # Remove from temp doc
    p_elem.getparent().remove(p_elem)
    return p_elem

def make_table(headers, rows):
    """Create a w:tbl element."""
    doc_temp = Document()
    table = doc_temp.add_table(rows=1 + len(rows), cols=len(headers))
    # Header
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.bold = True
                r.font.size = Pt(10)
    # Data
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.rows[ri + 1].cells[ci]
            cell.text = str(val)
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    r.font.size = Pt(10)
    tbl = table._tbl
    tbl.getparent().remove(tbl)
    return tbl

def insert_after_element(ref_elem, new_elements):
    """Insert elements after a reference element (in order)."""
    for elem in new_elements:
        ref_elem.addnext(elem)
        ref_elem = elem

def find_heading_elem(doc, text):
    """Find first w:p that is a heading containing given text."""
    for p in doc.element.body:
        if p.tag == qn('w:p'):
            pPr = p.find(qn('w:pPr'))
            if pPr is not None:
                pStyle = pPr.find(qn('w:pStyle'))
                if pStyle is not None and 'Heading' in pStyle.get(qn('w:val'), ''):
                    ptext = ''.join(t.text or '' for t in p.iter(qn('w:t')))
                    if text.lower().strip() in ptext.lower().strip():
                        return p
    return None

def create_section(title_text, body_texts, headers, rows):
    """Create list of elements for a requirements section."""
    elements = []
    elements.append(make_paragraph(body_texts, size=11))
    if headers and rows:
        elements.append(make_table(headers, rows))
    return elements

print("Completando SRS...")
doc = Document(DOC_PATH)

# ── INTRODUCTION ──
e = find_heading_elem(doc, "INTRODUCCIÓN")
if e:
    insert_after_element(e, [
        make_paragraph("El presente documento de Especificación de Requerimientos de Software (SRS) describe el sistema SISTA (Sistema de Tutoría Académica UPT), desarrollado para la Escuela de Ingeniería de Sistemas de la Universidad Privada de Tacna. El sistema tiene como objetivo apoyar las tareas de tutoría académica mediante la identificación de riesgos académicos, la gestión de entrevistas con estudiantes y el registro de seguimientos personalizados.", size=11),
    ])

# ── GENERALIDADES ──
e = find_heading_elem(doc, "GENERALIDADES")
if e:
    insert_after_element(e, [
        make_paragraph("Nombre de la Empresa", bold=True, size=12, color=(26, 58, 92)),
        make_paragraph("SISTA — Sistema de Tutoría Académica UPT", size=11),
        make_paragraph("Visión", bold=True, size=12, color=(26, 58, 92)),
        make_paragraph("Ser el sistema de referencia para la gestión de tutoría académica en la Universidad Privada de Tacna, facilitando la identificación temprana de riesgos académicos y mejorando la comunicación entre tutores, estudiantes y docentes.", size=11),
        make_paragraph("Misión", bold=True, size=12, color=(26, 58, 92)),
        make_paragraph("Proporcionar una plataforma eficiente que permita a los tutores académicos realizar el seguimiento continuo del rendimiento estudiantil, gestionar entrevistas, evaluar justificaciones de inasistencia y mantener un historial completo de las intervenciones realizadas.", size=11),
    ])

# ── VISIONAMIENTO ──
e = find_heading_elem(doc, "VISIONAMIENTO")
if e:
    insert_after_element(e, [
        make_paragraph("El sistema SISTA surge ante la necesidad de digitalizar y optimizar el proceso de tutoría académica en la UPT. Actualmente, los tutores realizan el seguimiento de manera manual, utilizando actas impresas, reuniones presenciales y reportes en papel. SISTA propone una solución integral basada en una arquitectura de tres capas (presentación, negocio, datos) que permita a tutores, estudiantes y administradores interactuar de manera eficiente a través de una aplicación web.", size=11),
    ])

# ── ANÁLISIS DE PROCESOS ──
e = find_heading_elem(doc, "ANÁLISIS DE PROCESOS")
if e:
    insert_after_element(e, [
        make_paragraph("A continuación se presentan los diagramas de actividad que ilustran el flujo de trabajo actual (proceso manual) y el flujo propuesto con la implementación de SISTA.", size=11),
    ])

# ── Proceso Actual ──
e = find_heading_elem(doc, "Proceso Actual")
if e:
    insert_after_element(e, [
        make_paragraph("El proceso actual de tutoría se realiza de forma manual: el estudiante coordina reunión con su tutor vía WhatsApp o correo, la reunión es presencial, el tutor toma notas en papel y redacta informes manuales que se archivan físicamente. No existe un registro digital del seguimiento.", size=11),
        make_image_para(os.path.join(DIAGRAMS, "Actividades_ProcesoActual.png"), 5.5),
    ])

# ── Proceso Propuesto ──
e = find_heading_elem(doc, "Proceso Propuesto")
if e:
    insert_after_element(e, [
        make_paragraph("Con SISTA, el proceso se digitaliza completamente: el estudiante agenda citas en línea, el tutor accede al dashboard de riesgos, prepara entrevistas con checklist, registra informes digitales, genera PDF automáticos y realiza derivaciones electrónicas.", size=11),
        make_image_para(os.path.join(DIAGRAMS, "Actividades_ProcesoPropuesto.png"), 5.5),
    ])

# ── REQUERIMIENTOS FUNCIONALES INICIAL ──
e = find_heading_elem(doc, "Funcionales Inicial")
if e:
    rf_inicial = [
        ["RF-01", "Inicio de sesión", "Tutor/a, Estudiante", "Alta"],
        ["RF-02", "Consulta académica", "Tutor/a", "Alta"],
        ["RF-03", "Gestión de entrevistas", "Tutor/a", "Alta"],
        ["RF-04", "Justificación de inasistencia", "Estudiante", "Alta"],
        ["RF-05", "Evaluación de justificaciones", "Tutor/a", "Alta"],
        ["RF-06", "Calendario de entrevistas", "Tutor/a", "Media"],
        ["RF-07", "Gestión de usuarios", "Administrador", "Alta"],
        ["RF-08", "Bitácora del sistema", "Administrador", "Media"],
    ]
    insert_after_element(e, [
        make_table(["ID", "Nombre", "Actor", "Prioridad"], rf_inicial),
    ])

# ── NO FUNCIONALES ──
e = find_heading_elem(doc, "no Funcionales")
if e:
    rnf = [
        ["RNF-01", "Seguridad", "Evitar acceso sin credenciales UPT válidas", "Alta"],
        ["RNF-02", "Seguridad", "Confidencialidad de datos de entrevistas", "Alta"],
        ["RNF-03", "Disponibilidad", "Sistema accesible fuera del horario laboral", "Alta"],
        ["RNF-04", "Rendimiento", "Consultas académicas en < 3s", "Media"],
        ["RNF-05", "Usabilidad", "Tutor nuevo realiza consulta sin entrenamiento", "Media"],
        ["RNF-06", "Integridad", "Formulario de entrevista guarda sin pérdida de datos", "Alta"],
        ["RNF-07", "Compatibilidad", "Intercambio de info con sistemas UPT", "Alta"],
        ["RNF-08", "Mantenibilidad", "Nuevo módulo modifica ≤ 2 módulos existentes", "Media"],
        ["RNF-09", "Rendimiento", "Búsquedas filtradas en < 1s", "Media"],
        ["RNF-10", "Seguridad", "Control de acceso por roles (RBAC)", "Alta"],
    ]
    insert_after_element(e, [
        make_paragraph("El sistema contempla los siguientes requerimientos no funcionales:", size=11),
        make_table(["ID", "Atributo", "Requerimiento", "Prioridad"], rnf),
    ])

# ── FUNCIONALES FINAL ──
e = find_heading_elem(doc, "Funcionales Final")
if e:
    rf_final = [
        ["RF-01", "Login con correo institucional", "Tutor/a, Estudiante", "Alta"],
        ["RF-02", "CAPTCHA en inicio de sesión", "Tutor/a, Estudiante", "Alta"],
        ["RF-03", "2FA para tutores", "Tutor/a", "Alta"],
        ["RF-04", "Listar estudiantes por ciclo/curso", "Tutor/a", "Alta"],
        ["RF-05", "Ver detalle de estudiante (notas, contacto, docente)", "Tutor/a", "Alta"],
        ["RF-06", "Buscar por curso, docente o alumno", "Tutor/a", "Alta"],
        ["RF-07", "Crear nueva entrevista", "Tutor/a", "Alta"],
        ["RF-08", "Editar entrevista existente", "Tutor/a", "Alta"],
        ["RF-09", "Derivar entrevista a otro tutor/entidad", "Tutor/a", "Media"],
        ["RF-10", "Enviar justificación de inasistencia", "Estudiante", "Alta"],
        ["RF-11", "Revisar justificaciones pendientes", "Tutor/a", "Alta"],
        ["RF-12", "Aceptar o rechazar justificación", "Tutor/a", "Alta"],
        ["RF-13", "Derivar justificación a docente vía email", "Tutor/a", "Alta"],
        ["RF-14", "Ver calendario de entrevistas", "Tutor/a", "Media"],
        ["RF-15", "CRUD de usuarios (tutores)", "Administrador", "Alta"],
        ["RF-16", "Ver bitácora del sistema", "Administrador", "Media"],
        ["RF-17", "Exportar reporte de entrevista en PDF", "Tutor/a", "Media"],
    ]
    insert_after_element(e, [
        make_paragraph("Luego del análisis detallado, se definen los siguientes requerimientos funcionales finales:", size=11),
        make_table(["ID", "Nombre", "Actor", "Prioridad"], rf_final),
    ])

# ── REGLAS DE NEGOCIO ──
e = find_heading_elem(doc, "Reglas de Negocio")
if e:
    rules = [
        "RN-01: El correo institucional debe pertenecer al dominio @virtual.upt.pe o @upt.pe.",
        "RN-02: El tutor debe verificar 2FA para acceder al sistema.",
        "RN-03: Los estudiantes se muestran ordenados de menor a mayor rendimiento.",
        "RN-04: Estados de entrevista: Programada, Realizada o Cancelada.",
        "RN-05: Estados de justificación: Pendiente, Aceptada o Rechazada.",
        "RN-06: Solo el administrador gestiona cuentas de tutor.",
        "RN-07: Bloqueo de 15 min tras 5 intentos fallidos de login.",
        "RN-08: Datos académicos cacheados con TTL máximo de 1 hora.",
        "RN-09: Promedio = actitudinal×0.10 + procedimental×0.30 + examen×0.50.",
    ]
    insert_after_element(e, [make_bullet(r) for r in rules])

# ── PERFILES DE USUARIO ──
e = find_heading_elem(doc, "Perfiles de Usuario")
if e:
    perfiles = [
        ["Tutor/a", "Consultar académico, gestionar entrevistas, evaluar justificaciones", "Dashboard, consultas, entrevistas, justificaciones, calendario"],
        ["Estudiante", "Enviar justificaciones de inasistencia, consultar estado", "Justificaciones, perfil propio"],
        ["Administrador", "Gestionar usuarios, ver bitácora", "Admin usuarios, bitácora"],
    ]
    insert_after_element(e, [
        make_paragraph("El sistema define tres perfiles de usuario con diferentes niveles de acceso:", size=11),
        make_table(["Perfil", "Responsabilidades", "Funcionalidades"], perfiles),
    ])

# ── DIAGRAMA DE PAQUETES ──
e = find_heading_elem(doc, "Diagrama de Paquetes")
if e:
    insert_after_element(e, [
        make_paragraph("El sistema se organiza en cuatro paquetes principales: Presentación (React + Vite), Negocio (FastAPI), Datos (PostgreSQL + Redis) e Infraestructura (API Client, Cache, Email).", size=11),
        make_image_para(os.path.join(DIAGRAMS, "Paquetes.png"), 5.0),
    ])

# ── DIAGRAMA DE CASOS DE USO ──
e = find_heading_elem(doc, "Diagrama de Casos de Uso")
if e:
    insert_after_element(e, [
        make_paragraph("El sistema cuenta con 8 casos de uso distribuidos entre tres actores.", size=11),
        make_image_para(os.path.join(DIAGRAMS, "CasosDeUso.png"), 6.0),
    ])

# ── ESCENARIOS DE CASO DE USO ──
e = find_heading_elem(doc, "Escenarios de Caso de Uso")
if e:
    elements = []
    for title, desc in [
        ("CU-01: Iniciar Sesión", "Actores: Tutor/a, Estudiante\nPrecondición: Usuario registrado.\nFlujo: Credenciales → CAPTCHA → (2FA tutor) → Ingreso.\nPostcondición: Sesión JWT activa."),
        ("CU-02: Consultar Información Académica", "Actores: Tutor/a\nPrecondición: Tutor autenticado.\nFlujo: Filtros → API UPT + cache → Resultados ordenados por rendimiento."),
        ("CU-03: Gestionar Entrevistas", "Actores: Tutor/a\nPrecondición: Tutor autenticado.\nFlujo: Nueva → Autocompletar estudiante → Motivos/checklist → Guardar → PDF/Derivar."),
        ("CU-04: Justificar Inasistencia", "Actores: Estudiante\nPrecondición: Estudiante autenticado.\nFlujo: Curso/motivo/fecha → Evidencias → Enviar → Pendiente."),
        ("CU-05: Evaluar Justificaciones", "Actores: Tutor/a\nPrecondición: Justificaciones pendientes.\nFlujo: Revisar → Aceptar (email docente) o Rechazar (motivo)."),
        ("CU-06: Consultar Calendario", "Actores: Tutor/a\nPrecondición: Tutor autenticado.\nFlujo: Navegar fechas → Ver entrevistas programadas."),
        ("CU-07: Gestionar Usuarios", "Actores: Administrador\nPrecondición: Admin autenticado.\nFlujo: CRUD tutores → Validar correo único."),
        ("CU-08: Visualizar Bitácora", "Actores: Administrador\nPrecondición: Admin autenticado.\nFlujo: Filtros → Ver eventos de auditoría."),
    ]:
        elements.append(make_paragraph("", size=6))  # spacer
        elements.append(make_paragraph(title, bold=True, size=12, color=(26, 58, 92)))
        elements.append(make_paragraph(desc, size=10))
    insert_after_element(e, elements)

# ── ANÁLISIS DE OBJETOS ──
e = find_heading_elem(doc, "Analisis de Objetos")
if e:
    insert_after_element(e, [
        make_paragraph("Las entidades principales del dominio son: Usuario (Tutor, Estudiante, Admin), Curso, Sección, Nota, Unidad, Entrevista y Justificación. Cada objeto encapsula datos y comportamientos específicos.", size=11),
    ])

# ── DIAGRAMA DE SECUENCIA ──
e = find_heading_elem(doc, "Diagrama de Secuencia")
if e:
    insert_after_element(e, [
        make_paragraph("Diagrama de secuencia - Inicio de Sesión (con 2FA):", bold=True, size=11, color=(26, 58, 92)),
        make_image_para(os.path.join(DIAGRAMS, "Secuencia_Login.png"), 6.0),
        make_paragraph("", size=6),
        make_paragraph("Diagrama de secuencia - Consulta Académica (con cache):", bold=True, size=11, color=(26, 58, 92)),
        make_image_para(os.path.join(DIAGRAMS, "Secuencia_ConsultaAcademica.png"), 6.0),
        make_paragraph("", size=6),
        make_paragraph("Diagrama de secuencia - Gestión de Entrevistas:", bold=True, size=11, color=(26, 58, 92)),
        make_image_para(os.path.join(DIAGRAMS, "Secuencia_Entrevista.png"), 6.0),
    ])

# ── DIAGRAMA DE CLASES ──
e = find_heading_elem(doc, "Diagrama de Clases")
if e:
    insert_after_element(e, [
        make_paragraph("El diagrama de clases muestra la estructura estática del sistema con las relaciones entre Usuario (herencia a Estudiante/Tutor), Curso, Sección, Nota, Unidad, Entrevista y Justificación.", size=11),
        make_image_para(os.path.join(DIAGRAMS, "Clases.png"), 6.5),
    ])

# ── Update version table ──
today = date.today().strftime("%d/%m/%Y")
for tbl in doc.tables:
    first_cell = tbl.rows[0].cells[0].text if tbl.rows else ""
    if "Control de versiones" in first_cell:
        tbl.rows[2].cells[4].text = today
        break

out = DOC_PATH.replace(".docx", "_completo.docx")
doc.save(out)
print(f"[OK] SRS completado: {out}")
