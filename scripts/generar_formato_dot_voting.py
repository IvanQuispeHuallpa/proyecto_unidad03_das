import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
import datetime

wb = Workbook()

# ============================================================
# ESTILOS BÁSICOS
# ============================================================
def make_fill(color):
    return PatternFill(start_color=color, end_color=color, fill_type='solid')

AZUL_OSCURO = make_fill('1F497D')
AZUL_MEDIO = make_fill('4472C4')
AZUL_CLARO = make_fill('D6E4F0')
VERDE = make_fill('70AD47')
VERDE_CLARO = make_fill('E2EFDA')
NARANJA = make_fill('ED7D31')
NARANJA_CLARO = make_fill('FCE4D6')
ROJO = make_fill('C00000')
ROJO_CLARO = make_fill('FCE4EC')
AMARILLO = make_fill('FFC000')
AMARILLO_CLARO = make_fill('FFF2CC')
GRIS = make_fill('D9D9D9')
BLANCO = make_fill('FFFFFF')
PURPLE = make_fill('7030A0')
PURPLE_LIGHT = make_fill('E2D1F0')
VERDE_OSCURO = make_fill('00B050')
NARANJA_OSCURO = make_fill('FF6600')

font_titulo = Font(name='Calibri', size=16, bold=True, color='FFFFFF')
font_subtitulo = Font(name='Calibri', size=12, bold=True, color='1F497D')
font_normal = Font(name='Calibri', size=11, color='000000')
font_negrita = Font(name='Calibri', size=11, bold=True, color='000000')
font_pequeño = Font(name='Calibri', size=9, color='666666')
font_header = Font(name='Calibri', size=11, bold=True, color='FFFFFF')

alineacion_centro = Alignment(horizontal='center', vertical='center', wrap_text=True)
alineacion_izq = Alignment(horizontal='left', vertical='center', wrap_text=True)
alineacion_derecha = Alignment(horizontal='right', vertical='center', wrap_text=True)

borde = Border(
    left=Side(style='thin', color='B0B0B0'),
    right=Side(style='thin', color='B0B0B0'),
    top=Side(style='thin', color='B0B0B0'),
    bottom=Side(style='thin', color='B0B0B0')
)

def celda(ws, f, c, val, font=font_normal, fill=BLANCO, alin=alineacion_centro):
    cell = ws.cell(row=f, column=c, value=val)
    cell.font = font
    cell.fill = fill
    cell.alignment = alin
    cell.border = borde
    return cell

def fusionar(ws, c1, c2, val, font=font_titulo, fill=AZUL_OSCURO):
    ws.merge_cells(f'{c1}:{c2}')
    cell = ws[c1]
    cell.value = val
    cell.font = font
    cell.fill = fill
    cell.alignment = alineacion_centro

# ============================================================
# HOJA 1: INSTRUCCIONES
# ============================================================
ws1 = wb.active
ws1.title = 'INSTRUCCIONES'
ws1.sheet_properties.tabColor = '1F497D'

ws1.column_dimensions['A'].width = 5
ws1.column_dimensions['B'].width = 15
ws1.column_dimensions['C'].width = 55
ws1.column_dimensions['D'].width = 5

fusionar(ws1, 'B2', 'C2', 'DOT VOTING - FORMATO DE APLICACION', font_titulo, AZUL_OSCURO)

fusionar(ws1, 'B4', 'C4', 'Tecnica de Priorizacion de Atributos de Calidad / Requisitos No Funcionales', 
                Font(name='Calibri', size=13, bold=True, color='1F497D'), AZUL_CLARO)

pasos = [
    ('PASO 1', 'PREPARACION', 
     'Definir participantes (5-10 personas)\nPreparar la Quality Attribute Web\nImprimir este formato\nPreparar puntos/adhesivos de colores'),
    ('PASO 2', 'BRAINSTORMING',
     'Recorrer cada atributo de calidad\nGenerar escenarios en post-its\nUn escenario por cada preocupacion\nNo ser formal, solo describir ideas'),
    ('PASO 3', 'DOT VOTING',
     'Asignar puntos: (n/3)+1 por persona\nCada uno vota silenciosamente\nPueden apilar puntos en una opcion\nTiempo limite: 3-5 minutos'),
    ('PASO 4', 'CONTEO',
     'Contar votos de cada escenario\nLlenar la tabla de resultados\nIdentificar top 5 prioridades\nVerificar empates'),
    ('PASO 5', 'REFINAMIENTO',
     'Detallar escenarios priorizados\nUsar plantilla de escenario de calidad\nDefinir metricas medibles\nDocumentar decisiones tomadas'),
]

fila = 6
for paso, titulo, desc in pasos:
    celda(ws1, fila, 2, f'{paso}: {titulo}', font_negrita, AZUL_CLARO, alineacion_izq)
    celda(ws1, fila, 3, desc, font_normal, BLANCO, alineacion_izq)
    ws1.row_dimensions[fila].height = 70
    fila += 1

fila += 1
fusionar(ws1, f'B{fila}', f'C{fila}', 'REGLAS IMPORTANTES', 
                Font(name='Calibri', size=12, bold=True, color='FFFFFF'), NARANJA)
fila += 1

reglas = [
    'Todos los participantes votan simultaneamente (no por turnos)',
    'No se permite discutir durante la votacion',
    'Cada persona tiene el mismo numero de puntos',
    'Se pueden poner multiples puntos en una sola opcion (stacking)',
    'El resultado es orientativo, no definitivo - requiere discusion posterior',
    'Documentar siempre las decisiones y el razonamiento',
]

for regla in reglas:
    celda(ws1, fila, 2, '•', font_negrita, BLANCO, alineacion_centro)
    celda(ws1, fila, 3, regla, font_normal, AMARILLO_CLARO, alineacion_izq)
    ws1.row_dimensions[fila].height = 25
    fila += 1

# ============================================================
# HOJA 2: PARTICIPANTES
# ============================================================
ws2 = wb.create_sheet('PARTICIPANTES')
ws2.sheet_properties.tabColor = '70AD47'

ws2.column_dimensions['A'].width = 5
ws2.column_dimensions['B'].width = 8
ws2.column_dimensions['C'].width = 30
ws2.column_dimensions['D'].width = 25
ws2.column_dimensions['E'].width = 25
ws2.column_dimensions['F'].width = 20
ws2.column_dimensions['G'].width = 15
ws2.column_dimensions['H'].width = 5

fusionar(ws2, 'B2', 'G2', 'REGISTRO DE PARTICIPANTES', font_titulo, VERDE)

fusionar(ws2, 'B4', 'G4', 'Complete la informacion de cada participante antes de iniciar el Dot Voting', 
                Font(name='Calibri', size=10, italic=True, color='666666'), VERDE_CLARO)

headers = ['#', 'Nombre', 'Rol / Cargo', 'Area / Equipo', 'Correo', 'Puntos\nasignados']
for i, header in enumerate(headers, 2):
    celda(ws2, 6, i, header, font_header, VERDE, alineacion_centro)
ws2.row_dimensions[6].height = 35

for fila in range(7, 17):
    num = fila - 6
    for col in range(2, 8):
        if col == 2:
            valor = num
        else:
            valor = ''
        fill = VERDE_CLARO if num % 2 == 0 else BLANCO
        celda(ws2, fila, col, valor, font_normal, fill, alineacion_centro)

fusionar(ws2, 'B18', 'G18', 'Formula de puntos: (numero de escenarios / 3) + 1', 
                Font(name='Calibri', size=10, italic=True, color='1F497D'), AZUL_CLARO)

# ============================================================
# HOJA 3: ATRIBUTOS DE CALIDAD
# ============================================================
ws3 = wb.create_sheet('ATRIBUTOS DE CALIDAD')
ws3.sheet_properties.tabColor = 'ED7D31'

ws3.column_dimensions['A'].width = 5
ws3.column_dimensions['B'].width = 8
ws3.column_dimensions['C'].width = 22
ws3.column_dimensions['D'].width = 40
ws3.column_dimensions['E'].width = 35
ws3.column_dimensions['F'].width = 5

fusionar(ws3, 'B2', 'E2', 'TAXONOMIA DE ATRIBUTOS DE CALIDAD', font_titulo, NARANJA)

fusionar(ws3, 'B4', 'E4', 'Seleccione los atributos relevantes para su sistema', 
                Font(name='Calibri', size=10, italic=True, color='666666'), NARANJA_CLARO)

headers = ['#', 'Atributo', 'Descripcion', 'Ejemplo de metrica']
for i, header in enumerate(headers, 2):
    celda(ws3, 6, i, header, font_header, NARANJA, alineacion_centro)
ws3.row_dimensions[6].height = 30

atributos = [
    (1, 'Usabilidad', 'Facilidad de uso para el usuario final', 'Un novice puede completar una tarea en < 5 min'),
    (2, 'Seguridad', 'Proteccion contra accesos no autorizados', 'Cifrado SHA-256 en contrasenas'),
    (3, 'Rendimiento', 'Tiempo de respuesta y throughput', 'Cargar lista en < 1 segundo'),
    (4, 'Disponibilidad', 'Tiempo de operacion del sistema', '99.9% de uptime anual'),
    (5, 'Mantenibilidad', 'Facilidad para realizar cambios', 'Agregar feature en < 2 dias'),
    (6, 'Escalabilidad', 'Capacidad de crecer sin redisenar', 'Soportar 10x usuarios'),
    (7, 'Portabilidad', 'Funcionar en diferentes entornos', 'Windows, Linux, macOS'),
    (8, 'Testabilidad', 'Facilidad de probar el sistema', '> 80% cobertura de tests'),
    (9, 'Interoperabilidad', 'Integrarse con otros sistemas', 'API REST con OAuth 2.0'),
    (10, 'Recuperabilidad', 'Recuperarse de fallos', 'RTO < 1 hora, RPO < 5 min'),
    (11, 'Confidencialidad', 'Proteger informacion sensible', 'Solo roles autorizados ven datos'),
    (12, 'Integridad', 'Evitar corrupcion de datos', 'Transacciones ACID'),
    (13, 'Eficiencia', 'Uso optimo de recursos', 'Uso de memoria < 512MB'),
    (14, 'Comprensibilidad', 'Facilidad de entender el codigo', 'Documentacion completa'),
]

for fila in range(7, 21):
    num = fila - 6
    if num <= len(atributos):
        for col in range(2, 6):
            valor = atributos[num-1][col-2]
            fill = NARANJA_CLARO if num % 2 == 0 else BLANCO
            alin = alineacion_centro if col == 2 else alineacion_izq
            celda(ws3, fila, col, valor, font_normal, fill, alin)
    ws3.row_dimensions[fila].height = 30

# ============================================================
# HOJA 4: ESCENARIOS
# ============================================================
ws4 = wb.create_sheet('ESCENARIOS')
ws4.sheet_properties.tabColor = 'FFC000'

ws4.column_dimensions['A'].width = 5
ws4.column_dimensions['B'].width = 8
ws4.column_dimensions['C'].width = 20
ws4.column_dimensions['D'].width = 45
ws4.column_dimensions['E'].width = 30
ws4.column_dimensions['F'].width = 15
ws4.column_dimensions['G'].width = 5

fusionar(ws4, 'B2', 'F2', 'BRAINSTORMING DE ESCENARIOS DE CALIDAD', font_titulo, AMARILLO)

fusionar(ws4, 'B4', 'F4', 'Genere un escenario por cada preocupacion de calidad', 
                Font(name='Calibri', size=10, italic=True, color='666666'), AMARILLO_CLARO)

headers = ['ID', 'Atributo\nde Calidad', 'Escenario / Preocupacion', 'Stakeholder\norigen', 'Prioridad\ninicial']
for i, header in enumerate(headers, 2):
    celda(ws4, 6, i, header, font_header, AMARILLO, alineacion_centro)
ws4.row_dimensions[6].height = 35

ejemplos_escenarios = [
    ('E1', 'Usabilidad', 'Un tutor puede crear una entrevista en < 2 minutos', 'Tutor', ''),
    ('E2', 'Seguridad', 'Las contrasenas se almacenan cifradas (SHA-256)', 'Admin', ''),
    ('E3', 'Rendimiento', 'La lista de 100 estudiantes carga en < 1 segundo', 'Usuario', ''),
    ('E4', 'Disponibilidad', 'El sistema funciona en horario laboral sin caidas', 'Admin', ''),
    ('E5', 'Mantenibilidad', 'Agregar un nuevo modulo toma < 1 dia', 'Desarrollador', ''),
    ('E6', 'Usabilidad', 'Los filtros en cascada funcionan intuitivamente', 'Usuario', ''),
    ('E7', 'Seguridad', 'Solo usuarios autenticados acceden al sistema', 'Admin', ''),
    ('E8', 'Portabilidad', 'Funciona en Windows, Linux y macOS', 'TI', ''),
    ('E9', 'Testabilidad', 'El codigo tiene > 80% de cobertura de tests', 'QA', ''),
    ('E10', 'Recuperabilidad', 'Se puede restaurar la BD en < 10 minutos', 'Admin', ''),
]

for fila in range(7, 27):
    num = fila - 6
    if num <= len(ejemplos_escenarios):
        for col in range(2, 7):
            valor = ejemplos_escenarios[num-1][col-2]
            fill = AMARILLO_CLARO if num % 2 == 0 else BLANCO
            alin = alineacion_centro if col in [2, 6] else alineacion_izq
            celda(ws4, fila, col, valor, font_normal, fill, alin)
    ws4.row_dimensions[fila].height = 30

# ============================================================
# HOJA 5: DOT VOTING (PRINCIPAL)
# ============================================================
ws5 = wb.create_sheet('DOT VOTING')
ws5.sheet_properties.tabColor = 'C00000'

ws5.column_dimensions['A'].width = 5
ws5.column_dimensions['B'].width = 8
ws5.column_dimensions['C'].width = 18
ws5.column_dimensions['D'].width = 35
ws5.column_dimensions['E'].width = 10
ws5.column_dimensions['F'].width = 10
ws5.column_dimensions['G'].width = 10
ws5.column_dimensions['H'].width = 10
ws5.column_dimensions['I'].width = 10
ws5.column_dimensions['J'].width = 10
ws5.column_dimensions['K'].width = 10
ws5.column_dimensions['L'].width = 10
ws5.column_dimensions['M'].width = 10
ws5.column_dimensions['N'].width = 10
ws5.column_dimensions['O'].width = 10
ws5.column_dimensions['P'].width = 12
ws5.column_dimensions['Q'].width = 10
ws5.column_dimensions['R'].width = 5

fusionar(ws5, 'B2', 'Q2', 'DOT VOTING - HOJA DE VOTACION', font_titulo, ROJO)

fusionar(ws5, 'B4', 'Q4', 'Cada participante coloca sus puntos (n/3+1) en la columna de su nombre', 
                Font(name='Calibri', size=10, italic=True, color='666666'), ROJO_CLARO)

# Datos de sesion
celda(ws5, 6, 2, 'Fecha:', font_negrita, GRIS, alineacion_derecha)
celda(ws5, 6, 3, datetime.date.today().strftime('%d/%m/%Y'), font_normal, GRIS, alineacion_izq)
celda(ws5, 7, 2, 'Facilitador:', font_negrita, GRIS, alineacion_derecha)
celda(ws5, 7, 3, '', font_normal, GRIS, alineacion_izq)
celda(ws5, 8, 2, 'Escenarios:', font_negrita, GRIS, alineacion_derecha)
celda(ws5, 8, 3, '=COUNTA(D12:D31)', font_normal, GRIS, alineacion_izq)
celda(ws5, 9, 2, 'Puntos/persona:', font_negrita, GRIS, alineacion_derecha)
celda(ws5, 9, 3, '=ROUNDUP(I8/3,0)+1', font_normal, GRIS, alineacion_izq)

# Headers
headers = ['ID', 'Atributo', 'Escenario', 
           'P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9', 'P10',
           'TOTAL', 'RANK']
for i, header in enumerate(headers, 2):
    fill_h = ROJO if i >= 5 else AZUL_OSCURO
    celda(ws5, 11, i, header, font_header, fill_h, alineacion_centro)
ws5.row_dimensions[11].height = 35

# Datos y formulas
for fila in range(12, 32):
    num = fila - 11
    celda(ws5, fila, 2, f'E{num}', font_normal, BLANCO, alineacion_centro)
    celda(ws5, fila, 3, '', font_normal, BLANCO, alineacion_izq)
    celda(ws5, fila, 4, '', font_normal, BLANCO, alineacion_izq)
    
    for col in range(5, 15):
        celda(ws5, fila, col, '', font_normal, AMARILLO_CLARO, alineacion_centro)
    
    celda(ws5, fila, 15, f'=SUM(E{fila}:O{fila})', font_negrita, VERDE_CLARO, alineacion_centro)
    celda(ws5, fila, 16, f'=IF(P{fila}="","",RANK(P{fila},$P$12:$P$31))', font_normal, BLANCO, alineacion_centro)
    ws5.row_dimensions[fila].height = 25

# Verificacion
fusionar(ws5, 'B33', 'D33', 'VERIFICACION:', font_negrita, GRIS)
for col in range(5, 15):
    col_l = get_column_letter(col)
    celda(ws5, 33, col, f'=SUM({col_l}12:{col_l}31)', font_negrita, GRIS, alineacion_centro)

# ============================================================
# HOJA 6: RESULTADOS
# ============================================================
ws6 = wb.create_sheet('RESULTADOS')
ws6.sheet_properties.tabColor = '70AD47'

ws6.column_dimensions['A'].width = 5
ws6.column_dimensions['B'].width = 10
ws6.column_dimensions['C'].width = 20
ws6.column_dimensions['D'].width = 35
ws6.column_dimensions['E'].width = 12
ws6.column_dimensions['F'].width = 12
ws6.column_dimensions['G'].width = 15
ws6.column_dimensions['H'].width = 5

fusionar(ws6, 'B2', 'G2', 'RESUMEN DE RESULTADOS', font_titulo, VERDE)

fusionar(ws6, 'B4', 'G4', 'Los resultados se calculan automaticamente desde la hoja DOT VOTING', 
                Font(name='Calibri', size=10, italic=True, color='666666'), VERDE_CLARO)

# Top 5
fusionar(ws6, 'B6', 'G6', 'TOP 5 PRIORIDADES', 
                Font(name='Calibri', size=13, bold=True, color='FFFFFF'), VERDE)

headers_top = ['Rank', 'ID', 'Atributo', 'Escenario', 'Votos', 'Decision']
for i, header in enumerate(headers_top, 2):
    celda(ws6, 7, i, header, font_header, VERDE, alineacion_centro)
ws6.row_dimensions[7].height = 30

for fila in range(8, 13):
    rank = fila - 7
    fill = VERDE_CLARO if rank % 2 == 0 else BLANCO
    celda(ws6, fila, 2, rank, font_normal, fill, alineacion_centro)
    for col in range(3, 8):
        celda(ws6, fila, col, '', font_normal, fill, alineacion_centro)
    ws6.row_dimensions[fila].height = 30

# Tabla completa
fusionar(ws6, 'B15', 'G15', 'TABLA COMPLETA DE RESULTADOS', 
                Font(name='Calibri', size=12, bold=True, color='FFFFFF'), AZUL_MEDIO)

headers_completa = ['Pos.', 'ID', 'Atributo', 'Escenario', 'Votos', 'Estado']
for i, header in enumerate(headers_completa, 2):
    celda(ws6, 16, i, header, font_header, AZUL_OSCURO, alineacion_centro)

for fila in range(17, 37):
    num = fila - 16
    fill = AZUL_CLARO if num % 2 == 0 else BLANCO
    celda(ws6, fila, 2, num, font_normal, fill, alineacion_centro)
    for col in range(3, 8):
        celda(ws6, fila, col, '', font_normal, fill, alineacion_centro)
    ws6.row_dimensions[fila].height = 22

# ============================================================
# HOJA 7: REFINAMIENTO
# ============================================================
ws7 = wb.create_sheet('REFINAMIENTO')
ws7.sheet_properties.tabColor = '7030A0'

ws7.column_dimensions['A'].width = 5
ws7.column_dimensions['B'].width = 25
ws7.column_dimensions['C'].width = 45
ws7.column_dimensions['D'].width = 5

fusionar(ws7, 'B2', 'C2', 'REFINAMIENTO DE ESCENARIOS (Formato SEI)', font_titulo, PURPLE)

fusionar(ws7, 'B4', 'C4', 'Complete esta plantilla para los escenarios con mas votos', 
                Font(name='Calibri', size=10, italic=True, color='666666'), PURPLE_LIGHT)

campos = [
    'Atributo de Calidad:',
    'ID del Escenario:',
    'FUENTE del estimulo:',
    'ESTIMULO:',
    'ENTORNO:',
    'ARTIFACTO:',
    'RESPUESTA:',
    'MEDIDA de respuesta:',
]

fila = 6
for esc in range(1, 4):
    fusionar(ws7, f'B{fila}', f'C{fila}', f'ESCENARIO {esc}', 
                    Font(name='Calibri', size=11, bold=True, color='FFFFFF'), PURPLE)
    fila += 1
    
    for campo in campos:
        celda(ws7, fila, 2, campo, font_negrita, PURPLE_LIGHT, alineacion_derecha)
        celda(ws7, fila, 3, '', font_normal, BLANCO, alineacion_izq)
        ws7.row_dimensions[fila].height = 30
        fila += 1
    fila += 1

# ============================================================
# HOJA 8: CRITERIOS
# ============================================================
ws8 = wb.create_sheet('CRITERIOS')
ws8.sheet_properties.tabColor = '00B050'

ws8.column_dimensions['A'].width = 5
ws8.column_dimensions['B'].width = 15
ws8.column_dimensions['C'].width = 25
ws8.column_dimensions['D'].width = 25
ws8.column_dimensions['E'].width = 25
ws8.column_dimensions['F'].width = 5

fusionar(ws8, 'B2', 'E2', 'EVALUACION: DESEABLE / VIABLE / FACTIBLE', font_titulo, VERDE_OSCURO)

fusionar(ws8, 'B4', 'E4', 'Evalúe cada escenario priorizado en las 3 dimensiones', 
                Font(name='Calibri', size=10, italic=True, color='666666'), VERDE_CLARO)

headers = ['Escenario', 'DESEABLE\n(usuario)', 'VIABLE\n(negocio)', 'FACTIBLE\n(tech)']
for i, header in enumerate(headers, 2):
    celda(ws8, 6, i, header, font_header, VERDE_OSCURO, alineacion_centro)
ws8.row_dimensions[6].height = 40

for fila in range(7, 22):
    fill = VERDE_CLARO if (fila - 7) % 2 == 0 else BLANCO
    for col in range(2, 6):
        celda(ws8, fila, col, '', font_normal, fill, alineacion_izq)
    ws8.row_dimensions[fila].height = 30

# Escala
fusionar(ws8, 'B23', 'E23', 'ESCALA: 1=Baja, 2=Media-Baja, 3=Media, 4=Media-Alta, 5=Alta', 
                Font(name='Calibri', size=10, bold=True, color='FFFFFF'), AZUL_OSCURO)

# ============================================================
# HOJA 9: MATRIZ DECISION
# ============================================================
ws9 = wb.create_sheet('MATRIZ DECISION')
ws9.sheet_properties.tabColor = 'FF6600'

ws9.column_dimensions['A'].width = 5
ws9.column_dimensions['B'].width = 15
ws9.column_dimensions['C'].width = 12
ws9.column_dimensions['D'].width = 12
ws9.column_dimensions['E'].width = 12
ws9.column_dimensions['F'].width = 12
ws9.column_dimensions['G'].width = 15
ws9.column_dimensions['H'].width = 5

fusionar(ws9, 'B2', 'G2', 'MATRIZ DE DECISION FINAL', font_titulo, NARANJA_OSCURO)

fusionar(ws9, 'B4', 'G4', 'Combine Dot Voting con evaluacion Deseable/Viable/Factible', 
                Font(name='Calibri', size=10, italic=True, color='666666'), NARANJA_CLARO)

headers = ['Escenario', 'Votos\nDotVoting', 'Deseable\n(1-5)', 'Viable\n(1-5)', 'Factible\n(1-5)', 'PONDERADO']
for i, header in enumerate(headers, 2):
    celda(ws9, 6, i, header, font_header, NARANJA_OSCURO, alineacion_centro)
ws9.row_dimensions[6].height = 40

for fila in range(7, 22):
    num = fila - 6
    fill = NARANJA_CLARO if num % 2 == 0 else BLANCO
    celda(ws9, fila, 2, f'E{num}', font_normal, fill, alineacion_centro)
    for col in range(3, 7):
        celda(ws9, fila, col, '', font_normal, fill, alineacion_centro)
    # Formula ponderada
    celda(ws9, fila, 7, f'=IF(OR(C{fila}="",D{fila}="",E{fila}=""),"",F{fila}*0.4+C{fila}*0.2+D{fila}*0.2+E{fila}*0.2)', 
          font_negrita, fill, alineacion_centro)
    ws9.row_dimensions[fila].height = 30

fusionar(ws9, 'B23', 'G23', 'FORMULA: (Votos x 0.4) + (Deseable x 0.2) + (Viable x 0.2) + (Factible x 0.2)', 
                Font(name='Calibri', size=10, bold=True, color='1F497D'), AZUL_CLARO)

# ============================================================
# GUARDAR
# ============================================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
output_path = os.path.join(BASE_DIR, "entregables", "dot-voting", "FORMATO_DOT_VOTING.xlsx")
wb.save(output_path)
print(f'Archivo Excel generado: {output_path}')
