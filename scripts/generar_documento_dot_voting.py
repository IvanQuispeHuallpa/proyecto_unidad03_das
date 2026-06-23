import os
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import datetime

def set_cell_shading(cell, color):
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    shading_elm.set(qn('w:val'), 'clear')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def add_border_to_paragraph(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '4472C4')
    pBdr.append(bottom)
    pPr.append(pBdr)

doc = Document()

style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)
font.color.rgb = RGBColor(0x33, 0x33, 0x33)

for section in doc.sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

# Portada
for _ in range(4):
    doc.add_paragraph('')

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('DOT VOTING PARA\nREQUISITOS NO FUNCIONALES\nY ATRIBUTOS DE CALIDAD')
run.bold = True
run.font.size = Pt(28)
run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph('')

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('Técnica de Priorización Colaborativa para Equipos de Desarrollo')
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(0x4D, 0x4D, 0x4D)

doc.add_paragraph('')

info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run(f'Fecha: {datetime.date.today().strftime("%d/%m/%Y")}')
run.font.size = Pt(11)
run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

doc.add_page_break()

# Índice
h = doc.add_heading('ÍNDICE', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

indice_items = [
    ('1.', 'Introducción'),
    ('2.', '¿Qué es Dot Voting?'),
    ('3.', '¿Qué son los Atributos de Calidad?'),
    ('4.', '¿Por qué combinar Dot Voting con Atributos de Calidad?'),
    ('5.', 'Metodología: Mini-QAW (Quality Attribute Workshop)'),
    ('6.', 'Paso a Paso: Cómo aplicar Dot Voting'),
    ('7.', 'Fórmula de asignación de puntos'),
    ('8.', 'Ejemplo práctico'),
    ('9.', 'Quality Attribute Web (Araña de Calidad)'),
    ('10.', 'Criterios de evaluación: Deseable, Viable, Factible'),
    ('11.', 'Herramientas recomendadas'),
    ('12.', 'Buenas prácticas y consejos'),
    ('13.', 'Referencias bibliográficas'),
]

for num, item in indice_items:
    p = doc.add_paragraph()
    run = p.add_run(f'{num} ')
    run.bold = True
    run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
    run = p.add_run(item)
    run.font.size = Pt(11)

doc.add_page_break()

# Sección 1: Introducción
h = doc.add_heading('1. Introducción', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'En el desarrollo de software, los requisitos funcionales definen "qué" debe hacer el sistema, '
    'mientras que los requisitos no funcionales (también llamados atributos de calidad) definen "cómo" '
    'debe comportarse. Ejemplos de estos incluyen: seguridad, rendimiento, usabilidad, disponibilidad, '
    'mantenibilidad, entre otros.'
)

doc.add_paragraph(
    'El problema surge cuando múltiples atributos de calidad compiten entre sí. Por ejemplo, mejorar '
    'la seguridad puede reducir la usabilidad, o maximizar el rendimiento puede comprometer la mantenibilidad. '
    'Los equipos necesitan una forma rápida y democrática de priorizar qué atributos son más importantes '
    'para su sistema específico.'
)

doc.add_paragraph(
    'Dot Voting es una técnica simple pero poderosa que permite a los equipos priorizar colectivamente '
    'ideas, requisitos o escenarios mediante una votación visual. Cuando se aplica a atributos de calidad, '
    'se convierte en una herramienta fundamental para la toma de decisiones arquitectónicas.'
)

# Sección 2: ¿Qué es Dot Voting?
h = doc.add_heading('2. ¿Qué es Dot Voting?', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'Dot Voting (también conocido como dotmocracy o votación múltiple) es una técnica de facilitación '
    'donde los participantes colocan un número limitado de puntos (dots) en las opciones que consideran '
    'más importantes. Es ampliamente utilizada en talleres de diseño, planificación ágil y toma de '
    'decisiones grupales.'
)

doc.add_heading('Características principales:', level=3)

caracteristicas = [
    'Simple y rápida de ejecutar',
    'Democrática: todos los participantes tienen igual voz',
    'Visual: crea un "mapa de calor" de prioridades',
    'Permite preferencias fuertes (más de un punto en una opción)',
    'Fomenta el compromiso del equipo con las decisiones',
]

for item in caracteristicas:
    p = doc.add_paragraph(item, style='List Bullet')

doc.add_heading('Pasos básicos:', level=3)

pasos_basicos = [
    'Listar todas las opciones en una pizarra o pared',
    'Asignar un número fijo de puntos a cada participante',
    'Cada persona coloca sus puntos en las opciones que prefiere',
    'Se pueden poner múltiples puntos en una sola opción',
    'Al finalizar, se cuentan los puntos y se rankean las opciones',
]

for i, paso in enumerate(pasos_basicos, 1):
    p = doc.add_paragraph()
    run = p.add_run(f'Paso {i}: ')
    run.bold = True
    run = p.add_run(paso)

# Sección 3: Atributos de Calidad
h = doc.add_heading('3. ¿Qué son los Atributos de Calidad?', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'Los atributos de calidad (también llamados requisitos no funcionales o -ilities) son propiedades '
    'externamente visibles del sistema que caracterizan su comportamiento en contexto. A diferencia de '
    'los requisitos funcionales, que son binarios (el sistema lo hace o no), los atributos de calidad '
    'son graduales y a menudo compiten entre sí.'
)

doc.add_heading('Taxonomía de atributos de calidad comunes:', level=3)

# Tabla de atributos
table = doc.add_table(rows=1, cols=3)
table.style = 'Light Grid Accent 1'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

header_cells = table.rows[0].cells
header_cells[0].text = 'Atributo'
header_cells[1].text = 'Descripción'
header_cells[2].text = 'Ejemplo'

for cell in header_cells:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True

atributos = [
    ('Usabilidad', 'Facilidad de uso para el usuario final', 'Un novice puede completar una tarea en < 5 min'),
    ('Seguridad', 'Protección contra accesos no autorizados', 'Cifrado AES-256 en datos sensibles'),
    ('Rendimiento', 'Tiempo de respuesta y throughput', 'Responder en < 2 segundos bajo carga'),
    ('Disponibilidad', 'Tiempo de operación del sistema', '99.9% de uptime anual'),
    ('Mantenibilidad', 'Facilidad para realizar cambios', 'Agregar feature en < 2 días'),
    ('Escalabilidad', 'Capacidad de crecer', 'Soportar 10x usuarios sin rediseño'),
    ('Portabilidad', 'Facilidad de migrar entre entornos', 'Funcionar en Windows, Linux, macOS'),
    ('Testabilidad', 'Facilidad de probar el sistema', '80% coverage con tests automáticos'),
    ('Interoperabilidad', 'Capacidad de integrarse con otros sistemas', 'API REST compatible con OAuth 2.0'),
    ('Recuperabilidad', 'Capacidad de recuperarse de fallos', 'RTO < 1 hora, RPO < 5 minutos'),
]

for attr, desc, ej in atributos:
    row = table.add_row()
    row.cells[0].text = attr
    row.cells[1].text = desc
    row.cells[2].text = ej

doc.add_paragraph('')

doc.add_paragraph(
    'Nota: Estos atributos suelen terminar en "-ility" (en inglés), de ahí que se les conozca como "the -ilities".'
)

# Sección 4: ¿Por qué combinar?
h = doc.add_heading('4. ¿Por qué combinar Dot Voting con Atributos de Calidad?', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'La combinación de Dot Voting con atributos de calidad ofrece múltiples beneficios:'
)

beneficios = [
    ('Priorización eficiente', 'Permite al equipo decidir rápidamente qué atributos son críticos sin debates interminables.'),
    ('Transparencia', 'Todos los miembros ven cómo se distribuyen las prioridades, evitando sesgos ocultos.'),
    ('Compromiso del equipo', 'Cuando los desarrolladores votan, se comprometen con las decisiones tomadas.'),
    ('Resolución de conflictos', 'Cuando hay desacuerdos sobre si priorizar seguridad vs. usabilidad, los datos hablan.'),
    ('Documentación visual', 'El resultado crea un artefacto visual que puede comunicarse a stakeholders.'),
    ('Alineación arquitectónica', 'Las decisiones de arquitectura se basan en prioridades reales del equipo.'),
]

for titulo, desc in beneficios:
    p = doc.add_paragraph()
    run = p.add_run(f'{titulo}: ')
    run.bold = True
    run = p.add_run(desc)

# Sección 5: Mini-QAW
h = doc.add_heading('5. Metodología: Mini-QAW (Quality Attribute Workshop)', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'El Mini-QAW es una versión simplificada del Quality Attribute Workshop (QAW) original del '
    'Software Engineering Institute (SEI). Fue creado por Michael Keeling, Thijmen de Gooijer y '
    'Will Chaparro para hacer el proceso más accesible para equipos ágiles.'
)

doc.add_heading('Comparación: QAW tradicional vs Mini-QAW:', level=3)

table2 = doc.add_table(rows=1, cols=3)
table2.style = 'Light Grid Accent 1'

header = table2.rows[0].cells
header[0].text = 'Actividad'
header[1].text = 'QAW Tradicional'
header[2].text = 'Mini-QAW'

for cell in header:
    for p in cell.paragraphs:
        for run in p.runs:
            run.bold = True

comparaciones = [
    ('Duración', '2 días completos', 'Medio día (4-6 horas)'),
    ('Facilitador', 'Entrenado y certificado', 'Novatos pueden facilitar'),
    ('Drivers arquitectónicos', 'Se presentan formalmente', 'Se asumen conocidos'),
    ('Brainstorming', '2 horas', '30 min - 2 horas'),
    ('Refinamiento', '2 horas (en taller)', 'Tarea homework (post-taller)'),
    ('Herramienta visual', 'Ninguna', 'Quality Attribute Web'),
    ('Priorización', 'Discusión grupal', 'Dot Voting visual'),
]

for act, trad, mini in comparaciones:
    row = table2.add_row()
    row.cells[0].text = act
    row.cells[1].text = trad
    row.cells[2].text = mini

doc.add_paragraph('')

doc.add_heading('Agenda del Mini-QAW:', level=3)

agenda = [
    ('1. Introducción', '10 minutos - Presentar el formato y objetivos'),
    ('2. Atributos de calidad', '15 minutos - Introducir la taxonomía y la Quality Attribute Web'),
    ('3. Mapa de empatía', '15 minutos - Ejercicio con stakeholders ausentes'),
    ('4. Brainstorming', '30 min - 2 horas - Generar escenarios por cada atributo'),
    ('5. Dot Voting', '5 minutos - Priorizar escenarios y atributos'),
    ('6. Refinamiento', 'Según tiempo - Detallar los escenarios priorizados'),
]

for titulo, desc in agenda:
    p = doc.add_paragraph()
    run = p.add_run(f'{titulo}: ')
    run.bold = True
    run = p.add_run(desc)

# Sección 6: Paso a Paso
h = doc.add_heading('6. Paso a Paso: Cómo aplicar Dot Voting', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_heading('Fase 1: Preparación', level=3)

prep_pasos = [
    'Identificar a los participantes (desarrolladores, arquitectos, product owner, testers)',
    'Preparar la Quality Attribute Web con los atributos relevantes para el sistema',
    'Tener disponibles post-its de diferentes colores y marcadores',
    'Definir cuántos puntos recibirá cada participante',
    'Explicar las reglas del Dot Voting al equipo',
]

for i, paso in enumerate(prep_pasos, 1):
    p = doc.add_paragraph()
    run = p.add_run(f'{i}. ')
    run.bold = True
    run = p.add_run(paso)

doc.add_heading('Fase 2: Brainstorming de escenarios', level=3)

doc.add_paragraph(
    'Recorrer cada eje de la Quality Attribute Web y generar escenarios crudos. '
    'No necesita ser formal - solo describir preocupaciones de los stakeholders.'
)

doc.add_paragraph('Ejemplos de escenarios por atributo:')

ejemplos = [
    ('Usabilidad', '"Un usuario nuevo debe poder crear una cuenta en menos de 3 minutos"'),
    ('Seguridad', '"Los datos sensibles deben cifrarse tanto en tránsito como en reposo"'),
    ('Rendimiento', '"El sistema debe soportar 1000 usuarios concurrentes sin degradación"'),
    ('Disponibilidad', '"El sistema debe estar disponible 99.9% del tiempo durante horario laboral"'),
    ('Mantenibilidad', '"Un desarrollador nuevo debe poder entender el código en < 1 día"'),
]

for attr, esc in ejemplos:
    p = doc.add_paragraph()
    run = p.add_run(f'{attr}: ')
    run.bold = True
    run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
    run = p.add_run(esc)

doc.add_heading('Fase 3: Dot Voting', level=3)

voting_pasos = [
    'Colocar todos los escenarios en la pared o pizarra',
    'Asignar puntos: n/3 + 1 (donde n = número de escenarios)',
    'Cada participante distribuye sus puntos libremente',
    'Pueden poner todos sus puntos en un solo escenario o repartirlos',
    'No hay límite de puntos por escenario',
    'Una vez que todos votaron, contar los puntos de cada escenario',
    'Los escenarios con más puntos quedan priorizados',
]

for i, paso in enumerate(voting_pasos, 1):
    p = doc.add_paragraph()
    run = p.add_run(f'{i}. ')
    run.bold = True
    run = p.add_run(paso)

doc.add_heading('Fase 4: Votación de atributos (opcional)', level=3)

doc.add_paragraph(
    'Además de votar escenarios, se pueden votar los atributos mismos. '
    'Cada participante recibe 2 votos para elegir el "top quality attribute". '
    'Esto ayuda a identificar qué cualidad es la más importante para el sistema.'
)

doc.add_heading('Fase 5: Discusión y refinamiento', level=3)

doc.add_paragraph(
    'Después de la votación, se discuten los resultados. '
    'Se puede pedir a los participantes que expliquen por qué votaron por ciertos escenarios. '
    'Los escenarios priorizados se refinan con más detalle usando la plantilla de escenario de calidad.'
)

# Sección 7: Fórmula
h = doc.add_heading('7. Fórmula de asignación de puntos', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'La fórmula estándar del Mini-QAW para determinar cuántos puntos recibe cada participante es:'
)

formula = doc.add_paragraph()
formula.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = formula.add_run('Puntos por participante = (n / 3) + 1')
run.bold = True
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph('')

doc.add_paragraph('Donde n = número total de escenarios generados')

doc.add_heading('Ejemplos de la fórmula:', level=3)

table3 = doc.add_table(rows=1, cols=2)
table3.style = 'Light Grid Accent 1'

header = table3.rows[0].cells
header[0].text = 'Escenarios (n)'
header[1].text = 'Puntos por participante'

for cell in header:
    for p in cell.paragraphs:
        for run in p.runs:
            run.bold = True

ejemplos_formula = [
    ('6 escenarios', '3 puntos'),
    ('9 escenarios', '4 puntos'),
    ('12 escenarios', '5 puntos'),
    ('15 escenarios', '6 puntos'),
    ('18 escenarios', '7 puntos'),
    ('21 escenarios', '8 puntos'),
]

for n, pts in ejemplos_formula:
    row = table3.add_row()
    row.cells[0].text = n
    row.cells[1].text = pts

doc.add_paragraph('')

doc.add_paragraph(
    'Esta fórmula asegura que los participantes tengan suficientes puntos para expresar sus preferencias '
    'sin poder votar por todo. La proporción 1/3 permite大约 30% de los escenarios reciban atención prioritaria.'
)

# Sección 8: Ejemplo práctico
h = doc.add_heading('8. Ejemplo práctico', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'Imaginemos que estamos desarrollando un sistema de gestión académica (como el presente proyecto). '
    'El equipo de 5 desarrolladores genera 12 escenarios de calidad:'
)

doc.add_heading('Escenarios generados:', level=3)

escenarios_ejemplo = [
    ('E1', 'Usabilidad', 'Un tutor puede crear una entrevista en < 2 minutos'),
    ('E2', 'Seguridad', 'Las contraseñas se cifran con SHA-256'),
    ('E3', 'Rendimiento', 'La lista de 100 estudiantes carga en < 1 segundo'),
    ('E4', 'Disponibilidad', 'El sistema funciona en horario laboral sin caídas'),
    ('E5', 'Mantenibilidad', 'Agregar un nuevo módulo toma < 1 día'),
    ('E6', 'Usabilidad', 'Los filtros en cascada funcionan intuitivamente'),
    ('E7', 'Seguridad', 'Solo usuarios autenticados acceden al sistema'),
    ('E8', 'Portabilidad', 'Funciona en Windows, Linux y macOS'),
    ('E9', 'Testabilidad', 'El código tiene > 80% de cobertura de tests'),
    ('E10', 'Recuperabilidad', 'Se puede restaurar la BD en < 10 minutos'),
    ('E11', 'Escalabilidad', 'Soporta 1000 estudiantes sin problemas'),
    ('E12', 'Interoperabilidad', 'Exporta datos a CSV y PDF'),
]

table4 = doc.add_table(rows=1, cols=3)
table4.style = 'Light Grid Accent 1'

header = table4.rows[0].cells
header[0].text = 'ID'
header[1].text = 'Atributo'
header[2].text = 'Escenario'

for cell in header:
    for p in cell.paragraphs:
        for run in p.runs:
            run.bold = True

for id, attr, esc in escenarios_ejemplo:
    row = table4.add_row()
    row.cells[0].text = id
    row.cells[1].text = attr
    row.cells[2].text = esc

doc.add_paragraph('')

doc.add_heading('Aplicación de la fórmula:', level=3)

doc.add_paragraph('n = 12 escenarios')
doc.add_paragraph('Puntos por participante = (12 / 3) + 1 = 5 puntos')

doc.add_heading('Resultado de la votación (5 participantes):', level=3)

table5 = doc.add_table(rows=1, cols=3)
table5.style = 'Light Grid Accent 1'

header = table5.rows[0].cells
header[0].text = 'Escenario'
header[1].text = 'Votos recibidos'
header[2].text = 'Ranking'

for cell in header:
    for p in cell.paragraphs:
        for run in p.runs:
            run.bold = True

resultados = [
    ('E1 - Usabilidad (entrevista)', '12 votos', '1°'),
    ('E3 - Rendimiento (lista)', '10 votos', '2°'),
    ('E6 - Usabilidad (filtros)', '9 votos', '3°'),
    ('E2 - Seguridad (SHA-256)', '7 votos', '4°'),
    ('E4 - Disponibilidad', '6 votos', '5°'),
    ('E7 - Seguridad (auth)', '5 votos', '6°'),
    ('E5 - Mantenibilidad', '4 votos', '7°'),
    ('E12 - Interoperabilidad', '3 votos', '8°'),
    ('E11 - Escalabilidad', '2 votos', '9°'),
    ('E10 - Recuperabilidad', '1 voto', '10°'),
    ('E8 - Portabilidad', '0 votos', '11°'),
    ('E9 - Testabilidad', '0 votos', '12°'),
]

for esc, votos, rank in resultados:
    row = table5.add_row()
    row.cells[0].text = esc
    row.cells[1].text = votos
    row.cells[2].text = rank

doc.add_paragraph('')

doc.add_heading('Conclusión del ejemplo:', level=3)

doc.add_paragraph(
    'Los resultados muestran que Usabilidad y Rendimiento son las prioridades del equipo. '
    'Esto significa que las decisiones arquitectónicas deben priorizar estas cualidades. '
    'Por ejemplo, se podría decidir usar una arquitectura de cache para mejorar el rendimiento '
    'aunque esto añada complejidad (menor mantenibilidad).'
)

# Sección 9: Quality Attribute Web
h = doc.add_heading('9. Quality Attribute Web (Araña de Calidad)', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'La Quality Attribute Web es una herramienta visual tipo radar chart que permite:'
)

usos_web = [
    'Clusterizar escenarios por categoría de calidad',
    'Visualizar las prioridades de los stakeholders',
    'Identificar conflictos entre atributos',
    'Servir como base para el Dot Voting',
]

for uso in usos_web:
    doc.add_paragraph(uso, style='List Bullet')

doc.add_heading('Cómo se utiliza:', level=3)

doc.add_paragraph(
    '1. Se dibuja un radar con ejes para cada atributo de calidad relevante.\n'
    '2. Los puntos cercanos al centro indican baja prioridad.\n'
    '3. Los puntos hacia el borde indican alta prioridad.\n'
    '4. Se colocan post-its con los escenarios en cada eje.\n'
    '5. Se usa para el Dot Voting - los puntos se colocan sobre los post-its.'
)

doc.add_paragraph(
    'Referencia: Michael Keeling, "Design It!" (2017) - describe la Quality Attribute Web como herramienta '
    'visual para talleres de requisitos de calidad.'
)

# Sección 10: Criterios
h = doc.add_heading('10. Criterios de evaluación: Deseable, Viable, Factible', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph(
    'Antes o después del Dot Voting, es útil evaluar cada atributo de calidad en tres dimensiones '
    'complementarias según la metodología de Design Thinking:'
)

table6 = doc.add_table(rows=1, cols=3)
table6.style = 'Light Grid Accent 1'

header = table6.rows[0].cells
header[0].text = 'Criterio'
header[1].text = 'Pregunta clave'
header[2].text = 'Ejemplo'

for cell in header:
    for p in cell.paragraphs:
        for run in p.runs:
            run.bold = True

criterios = [
    ('Deseable\n(Usuario)', '¿Responde a necesidades reales del usuario?', 'Usabilidad alta = usuarios satisfechos'),
    ('Viable\n(Negocio)', '¿Se alinea con recursos y objetivos?', 'Seguridad = proteger datos = cumplir normativas'),
    ('Factible\n(Tecnología)', '¿Es implementable con las capacidades técnicas?', 'Rendimiento = cache =技术可行'),
]

for crit, preg, ej in criterios:
    row = table6.add_row()
    row.cells[0].text = crit
    row.cells[1].text = preg
    row.cells[2].text = ej

doc.add_paragraph('')

doc.add_paragraph(
    'El ideal es que el equipo vote considerando estos tres criterios simultáneamente. '
    'Un atributo que sea deseable pero no factible no debería ser priorizado.'
)

# Sección 11: Herramientas
h = doc.add_heading('11. Herramientas recomendadas', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_heading('Para sesiones presenciales:', level=3)

herramientas_presencial = [
    'Pizarra blanca o pared grande',
    'Post-its de diferentes colores',
    'Rotuladores/pizarras',
    'Círculos de vinilo adhesivo (dots)',
    'Timer visible',
    'Plantilla de Quality Attribute Web impresa',
]

for h_item in herramientas_presencial:
    doc.add_paragraph(h_item, style='List Bullet')

doc.add_heading('Para sesiones remotas:', level=3)

herramientas_remota = [
    'Miro (miro.com) - tiene plantilla de Dot Voting',
    'MURAL (mural.co) - soporte para votación',
    'Parabol (parabol.co) - retrospectivas con Dot Voting',
    'Figma - para diagramas colaborativos',
    'Google Jamboard - pizarra digital gratuita',
    'Slido (slido.com) - votación en tiempo real',
]

for h_item in herramientas_remota:
    doc.add_paragraph(h_item, style='List Bullet')

# Sección 12: Buenas prácticas
h = doc.add_heading('12. Buenas prácticas y consejos', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_heading('Antes de la votación:', level=3)

antes = [
    'Asegúrate de que todos entiendan qué es un atributo de calidad',
    'Presenta la taxonomía completa para evitar olvidar atributos importantes',
    'Permite un tiempo de reflexión individual antes de votar',
    'Establece un límite de tiempo para la votación (3-5 minutos)',
]

for item in antes:
    doc.add_paragraph(item, style='List Bullet')

doc.add_heading('Durante la votación:', level=3)

durante = [
    'No dejes que las personas vean dónde votan otros antes de comprometerse',
    'Permite que una persona ponga todos sus puntos en un solo escenario',
    'Evita el "groupthink" - fomenta opiniones individuales',
    'Si hay empate, desempata con una segunda ronda rápida',
]

for item in durante:
    doc.add_paragraph(item, style='List Bullet')

doc.add_heading('Después de la votación:', level=3)

despues = [
    'Discute los resultados con el equipo',
    'Pide explicaciones de por qué ciertos atributos fueron priorizados',
    'Identifica posibles trade-offs (ej: seguridad vs usabilidad)',
    'Documenta las decisiones y el razonamiento',
    'Crea escenarios de calidad detallados para los atributos priorizados',
]

for item in despues:
    doc.add_paragraph(item, style='List Bullet')

doc.add_heading('Errores comunes a evitar:', level=3)

errores = [
    'No explicar claramente qué se está votando',
    'Permitir demasiado tiempo (la votación debe ser rápida)',
    'No incluir a todos los stakeholders relevantes',
    'Ignorar los resultados y decidir por otra vía',
    'No documentar las decisiones tomadas',
    'Confundir requisitos funcionales con atributos de calidad',
]

for item in errores:
    doc.add_paragraph(item, style='List Bullet')

# Sección 13: Referencias
h = doc.add_heading('13. Referencias bibliográficas', level=1)
h.runs[0].font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

referencias = [
    'IREB. "Discover Quality Requirements with the Mini-QAW". Requirements Engineering Magazine, 2018.',
    'Keeling, M. "Design It! The Practical Guide for Building Software Architecture". Pragmatic Programmers, 2017.',
    'Barbacci, M. et al. "Quality Attribute Workshop (QAW)". Software Engineering Institute (SEI), Carnegie Mellon University, 2003.',
    'Fowler, M. "Dot Voting". martinfowler.com/bliki/DotVoting.html',
    '18F Guides. "Dot Voting". guides.18f.org/methods/discover/dot-voting/',
    'Nielsen Norman Group. "Dot Voting: A Simple Decision-Making and Prioritizing Technique in UX". nngroup.com, 2019.',
    'codecentric. "How to identify relevant quality attributes in software". codecentric.de, 2025.',
    'Wiegers, K. "Prioritizing Software Quality Requirements". Medium/Analyst\'s corner, 2025.',
    'Phaal, R. "Prioritisation by dot-voting in roadmapping workshops". Cambridge University, 2019.',
    'Leffingwell, D. & Widrig, D. "Managing Software Requirements: A Use Case Approach". Addison-Wesley, 2003.',
]

for i, ref in enumerate(referencias, 1):
    p = doc.add_paragraph()
    run = p.add_run(f'[{i}] ')
    run.bold = True
    run = p.add_run(ref)

# Guardar documento
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
output_path = os.path.join(BASE_DIR, "entregables", "dot-voting", "DOT_VOTING_ATRIBUTOS_CALIDAD.docx")
doc.save(output_path)
print(f'Documento generado exitosamente: {output_path}')
