import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import date

DOC_PATH = r"C:\Users\NAVI\Desktop\DAS_U3_PROYECTO\entregables\FD04_SAD_U03_TARQUI - MAMANI - QUISPE - CONDORI.docx"
DIAGRAMS = r"C:\Users\NAVI\Desktop\DAS_U3_PROYECTO\diagramas"

def make_para(text, bold=False, size=11, color=None, align=None):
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

def make_img_para(img_path, w=5.5):
    doc_temp = Document()
    run = doc_temp.add_paragraph().add_run()
    run.add_picture(img_path, width=Inches(w))
    pe = run._element
    while pe.tag != qn('w:p'):
        pe = pe.getparent()
    pe.getparent().remove(pe)
    return pe

def make_table(headers, rows):
    doc_temp = Document()
    table = doc_temp.add_table(rows=1 + len(rows), cols=len(headers))
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.bold = True; r.font.size = Pt(10)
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

def insert_after(ref_elem, elements):
    for elem in elements:
        ref_elem.addnext(elem)
        ref_elem = elem

def find_h(doc, text):
    for p in doc.element.body:
        if p.tag == qn('w:p'):
            ppr = p.find(qn('w:pPr'))
            if ppr is not None:
                ps = ppr.find(qn('w:pStyle'))
                if ps is not None and 'Heading' in ps.get(qn('w:val'), ''):
                    txt = ''.join(t.text or '' for t in p.iter(qn('w:t')))
                    if text.lower().strip() in txt.lower().strip():
                        return p
    return None

print("Completando SAD...")
doc = Document(DOC_PATH)

# ── RF Table (after heading "Requerimientos Funcionales") ──
e = find_h(doc, "Requerimientos Funcionales")
if e:
    rf = [
        ["RF-01", "Login con correo institucional (@virtual.upt.pe / @upt.pe)", "Tutor/a, Estudiante"],
        ["RF-02", "CAPTCHA en inicio de sesión", "Tutor/a, Estudiante"],
        ["RF-03", "Verificación 2FA para tutores (código de 6 dígitos)", "Tutor/a"],
        ["RF-04", "Listar estudiantes por ciclo, ordenados por rendimiento", "Tutor/a"],
        ["RF-05", "Ver detalle de estudiante: notas por unidad, contacto, docente", "Tutor/a"],
        ["RF-06", "Buscar por curso, docente o alumno con filtros en tiempo real", "Tutor/a"],
        ["RF-07", "CRUD de entrevistas (crear, editar, cancelar)", "Tutor/a"],
        ["RF-08", "Derivar entrevista a psicólogo, trabajador social u otro", "Tutor/a"],
        ["RF-09", "Generar PDF de entrevista (borrador y final)", "Tutor/a"],
        ["RF-10", "Enviar justificación de inasistencia con evidencias", "Estudiante"],
        ["RF-11", "Evaluar justificaciones: aceptar o rechazar", "Tutor/a"],
        ["RF-12", "Derivar justificación aceptada a docente vía email", "Tutor/a"],
        ["RF-13", "Ver calendario de entrevistas programadas", "Tutor/a"],
        ["RF-14", "CRUD de usuarios tipo tutor", "Administrador"],
        ["RF-15", "Ver bitácora del sistema con filtros", "Administrador"],
    ]
    insert_after(e, [make_para("El sistema SISTA contempla los siguientes requerimientos funcionales:", size=11),
                     make_table(["ID", "Descripción", "Actor"], rf)])

# ── RNF table (after heading "Atributos de Calidad") ──
e = find_h(doc, "Atributos de Calidad")
if e:
    rnf = [
        ["RNF-01", "Seguridad", "Evitar acceso sin credenciales UPT válidas", "Alta"],
        ["RNF-02", "Seguridad", "Confidencialidad de datos de entrevistas", "Alta"],
        ["RNF-03", "Disponibilidad", "Sistema accesible 24/7", "Alta"],
        ["RNF-04", "Rendimiento", "Consultas académicas < 3s", "Media"],
        ["RNF-05", "Usabilidad", "Tutor realiza consulta en < 2 min sin ayuda", "Media"],
        ["RNF-06", "Integridad", "Entrevista se guarda sin pérdida de datos", "Alta"],
        ["RNF-07", "Compatibilidad", "Integración con API UPT", "Alta"],
        ["RNF-08", "Seguridad", "RBAC: Tutor, Estudiante, Administrador", "Alta"],
        ["RNF-09", "Rendimiento", "Búsquedas filtradas < 1s", "Media"],
    ]
    insert_after(e, [make_para("", size=6),
                     make_table(["ID", "Atributo", "Requerimiento", "Prioridad"], rnf)])

# ── Restricciones table ──
e = find_h(doc, "Restricciones")
if e:
    res = [
        ["R01", "Aplicación web multiplataforma", "Acceso desde cualquier dispositivo"],
        ["R02", "Arquitectura en 3 capas (presentación, negocio, datos)", "Separación de concerns"],
        ["R03", "Protección de datos por perfil de usuario", "Confidencialidad y privacidad"],
        ["R04", "Sin dependencias externas de pago", "Software libre/open source"],
        ["R05", "Despliegue en servidor único con Docker", "Simplicidad operativa"],
    ]
    insert_after(e, [make_para("", size=6),
                     make_table(["ID", "Restricción", "Argumento"], res)])

# ── C4 Contexto ──
e = find_h(doc, "Contexto")
if e:
    insert_after(e, [
        make_para("El diagrama de contexto (C4 Nivel 1) muestra la interacción entre los actores (Tutor/a, Estudiante, Administrador) y el sistema SISTA, así como las integraciones externas con el Sistema Central UPT y el Servicio de Correo.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "C4_Contexto.png"), 5.5),
    ])

# ── C4 Contenedores ──
e = find_h(doc, "Contenedores")
if e:
    insert_after(e, [
        make_para("El diagrama de contenedores (C4 Nivel 2) describe la arquitectura física: Frontend React + Vite, Backend FastAPI, PostgreSQL, Redis.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "C4_Container.png"), 5.5),
    ])

# ── C4 Componentes ──
e = find_h(doc, "Componentes")
if e:
    insert_after(e, [
        make_para("El diagrama de componentes (C4 Nivel 3) detalla los módulos internos del backend: routers, servicios, repositorios y clientes externos.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "Componentes.png"), 5.5),
    ])

# ── Casos de Uso ──
e = find_h(doc, "Diagramas de Caso de Uso")
if e:
    insert_after(e, [
        make_para("El sistema presenta 8 casos de uso: Iniciar Sesión (Tutor, Estudiante, Admin), Consultar Información Académica (Tutor), Gestionar Entrevistas (Tutor), Justificar Inasistencia (Estudiante), Evaluar Justificaciones (Tutor), Consultar Calendario (Tutor), Gestionar Usuarios (Admin), Visualizar Bitácora (Admin).", size=11),
        make_img_para(os.path.join(DIAGRAMS, "CasosDeUso.png"), 6.0),
    ])

# ── Subsistemas (Paquetes) ──
e = find_h(doc, "Subsistemas")
if e:
    insert_after(e, [
        make_para("La vista de subsistemas organiza el software en 4 paquetes: Presentación, Negocio, Datos e Infraestructura, siguiendo el patrón de arquitectura limpia.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "Paquetes.png"), 5.0),
    ])

# ── Secuencia ──
e = find_h(doc, "Diagrama de Secuencia")
if e:
    insert_after(e, [
        make_para("Diagrama de secuencia - Inicio de Sesión (con 2FA):", bold=True, size=11, color=(26, 58, 92)),
        make_img_para(os.path.join(DIAGRAMS, "Secuencia_Login.png"), 6.0),
        make_para("", size=4),
        make_para("Diagrama de secuencia - Consulta Académica (con cache Redis):", bold=True, size=11, color=(26, 58, 92)),
        make_img_para(os.path.join(DIAGRAMS, "Secuencia_ConsultaAcademica.png"), 6.0),
        make_para("", size=4),
        make_para("Diagrama de secuencia - Gestión de Entrevistas:", bold=True, size=11, color=(26, 58, 92)),
        make_img_para(os.path.join(DIAGRAMS, "Secuencia_Entrevista.png"), 6.0),
    ])

# ── Colaboracion ──
e = find_h(doc, "Colaboracion")
if e:
    insert_after(e, [
        make_para("El diagrama de colaboración muestra la interacción entre objetos para el flujo de creación de entrevista: Tutor ↔ UI Entrevistas ↔ EntrevistaController ↔ EstudianteService ↔ EntrevistaRepository ↔ BD.", size=11),
    ])

# ── Objetos ──
e = find_h(doc, "Diagrama de Objetos")
if e:
    insert_after(e, [
        make_para("Las entidades principales del modelo de objetos son: Usuario (con roles Tutor, Estudiante, Admin), Curso, Sección, Nota, Unidad, Entrevista, Justificación e HistorialSesiones.", size=11),
    ])

# ── Clases ──
e = find_h(doc, "Diagrama de Clases")
if e:
    insert_after(e, [
        make_para("El diagrama de clases presenta la estructura estática completa del sistema con herencia de Usuario, asociaciones uno a muchos y composiciones.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "Clases.png"), 6.5),
    ])

# ── Base de Datos ──
e = find_h(doc, "Base de Datos")
if e:
    insert_after(e, [
        make_para("Modelo Físico:", bold=True, size=11, color=(26, 58, 92)),
        make_para("El modelo físico de la base de datos relacional consta de 8 tablas: usuarios, historial_sesiones, estudiantes, cursos, secciones, notas, unidades, entrevistas y justificaciones.", size=11),
        make_para("Modelo Lógico:", bold=True, size=11, color=(26, 58, 92)),
        make_para("El modelo lógico define las relaciones y restricciones entre entidades, incluyendo claves foráneas, índices y tipos de datos.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "BaseDeDatos.png"), 6.0),
    ])

# ── Diagrama de arquitectura software (paquetes) & componentes ──
e = find_h(doc, "arquitectura software")
if e:
    insert_after(e, [
        make_para("La arquitectura de software sigue el patrón de 3 capas con módulos separados para cada dominio: autenticación, académico, entrevistas, justificaciones y administración. Cada módulo tiene su controlador, servicio y repositorio.", size=11),
    ])
e = find_h(doc, "arquitectura del sistema")
if e:
    insert_after(e, [
        make_para("El diagrama de componentes detalla la interacción entre los módulos del backend y sus dependencias externas.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "Componentes.png"), 6.0),
    ])

# ── Procesos (Actividad) ──
e = find_h(doc, "Diagrama de Actividad")
if e:
    insert_after(e, [
        make_para("Proceso Actual (sin SISTA):", bold=True, size=11, color=(26, 58, 92)),
        make_para("El proceso manual actual implica coordinación vía WhatsApp, reuniones presenciales, notas en papel e informes archivados físicamente.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "Actividades_ProcesoActual.png"), 5.5),
        make_para("", size=4),
        make_para("Proceso Propuesto (con SISTA):", bold=True, size=11, color=(26, 58, 92)),
        make_para("Con SISTA el flujo se digitaliza: agenda en línea, dashboard de riesgos, entrevistas con checklist digital, PDF automático y derivaciones electrónicas.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "Actividades_ProcesoPropuesto.png"), 5.5),
    ])

# ── Despliegue ──
e = find_h(doc, "Diagrama de despliegue")
if e:
    insert_after(e, [
        make_para("El diagrama de despliegue muestra la topología física: un servidor único ejecutando Docker Compose con 4 contenedores (Nginx+React, FastAPI, PostgreSQL, Redis). La comunicación con el sistema UPT y el servicio de email se realiza a través de Internet.", size=11),
        make_img_para(os.path.join(DIAGRAMS, "Despliegue.png"), 6.0),
    ])

# ── Atributos de Calidad ──
# Find and fill scenario description paragraphs
# Seguridad
e = find_h(doc, "Escenarios de Seguridad")
if e:
    # Find the description and validation paragraphs
    body = doc.element.body
    found_desc = None
    found_validation = None
    for p in body:
        if p.tag == qn('w:p'):
            txt = ''.join(t.text or '' for t in p.iter(qn('w:t')))
            if txt.strip() == "Descripción de escenario":
                found_desc = p
            if txt.strip() == "Validación del escenario":
                found_validation = p
    
    if found_validation:
        # Insert scenario data after "Validación del escenario"
        seg_data = [
            ["Origen del estímulo", "Atacante externo con acceso a Internet"],
            ["Estímulo", "Intento de acceso con credenciales falsas repetidamente"],
            ["Entorno", "Sistema en producción, horario normal"],
            ["Artefacto", "Módulo de autenticación del backend"],
            ["Respuesta", "Bloqueo de IP tras 5 intentos fallidos, registro en bitácora, notificación al admin"],
        ]
        els = [make_para("", size=4)]
        for row in seg_data:
            els.append(make_para(f"{row[0]}: {row[1]}", size=10))
        if found_desc:
            # Also add description before validation
            desc_para = make_para("Escenario de Seguridad E01: Prevenir acceso sin credenciales UPT válidas. El sistema debe rechazar intentos de acceso no autorizado y bloquear IPs después de 5 fallos consecutivos.", size=11)
            found_desc.addnext(desc_para)
        # Insert validation data
        for el in reversed(els):
            found_validation.addnext(el)

# Usabilidad
e = find_h(doc, "Escenarios de Usabilidad")
if e:
    found_desc = None
    found_validation = None
    for p in doc.element.body:
        if p.tag == qn('w:p'):
            txt = ''.join(t.text or '' for t in p.iter(qn('w:t')))
            if txt.strip() == "Descripción de escenario":
                found_desc = p
            if txt.strip() == "Validacion del escenario":
                found_validation = p
    if found_validation:
        usab_data = [
            ["Origen del estímulo", "Tutor/a nuevo sin capacitación previa"],
            ["Estímulo", "Realizar consulta académica de estudiantes por primera vez"],
            ["Entorno", "Sistema en producción, horario laboral"],
            ["Artefacto", "Módulo de consulta académica (frontend)"],
            ["Respuesta", "Interfaz autodescriptiva con tooltips, filtros visibles, resultados claros en < 2 min"],
        ]
        els = [make_para("", size=4)]
        for row in usab_data:
            els.append(make_para(f"{row[0]}: {row[1]}", size=10))
        if found_desc:
            desc_para = make_para("Escenario de Usabilidad E02: Tutor nuevo realiza consulta básica sin entrenamiento. La interfaz debe ser autodescriptiva con filtros visibles y resultados claros.", size=11)
            found_desc.addnext(desc_para)
        for el in reversed(els):
            found_validation.addnext(el)

# Desempeño
e = find_h(doc, "Escenarios de Desempeño")
if e:
    found_desc = None
    found_validation = None
    for p in doc.element.body:
        if p.tag == qn('w:p'):
            txt = ''.join(t.text or '' for t in p.iter(qn('w:t')))
            if txt.strip() == "Descripción de escenario":
                found_desc = p
            if txt.strip() == "Validacion del escenario":
                found_validation = p
    if found_validation:
        perf_data = [
            ["Origen del estímulo", "50 tutores consultando simultáneamente al inicio de ciclo"],
            ["Estímulo", "Carga del dashboard con listado de estudiantes y notas"],
            ["Entorno", "Sistema en producción, pico de carga"],
            ["Artefacto", "API REST - Módulo académico"],
            ["Respuesta", "P50 < 1s, P99 < 3s con cache Redis caliente (>80% hit rate)"],
        ]
        els = [make_para("", size=4)]
        for row in perf_data:
            els.append(make_para(f"{row[0]}: {row[1]}", size=10))
        if found_desc:
            desc_para = make_para("Escenario de Desempeño E03: Rendimiento de consulta académica bajo carga. El sistema debe responder en < 1s para el 50% de las solicitudes y < 3s para el 99%.", size=11)
            found_desc.addnext(desc_para)
        for el in reversed(els):
            found_validation.addnext(el)

# ── Version table date ──
today = date.today().strftime("%d/%m/%Y")
for tbl in doc.tables:
    if tbl.rows and "Control de versiones" in tbl.rows[0].cells[0].text:
        tbl.rows[2].cells[4].text = today
        break

out = DOC_PATH.replace(".docx", "_completo.docx")
doc.save(out)
print(f"[OK] SAD completado: {out}")
