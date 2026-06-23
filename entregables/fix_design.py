import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from copy import copy

FILE = "C:\\Users\\HP\\Desktop\\drive-download-20260622T203932Z-3-001\\DAS_U3_PROYECTO\\entregables\\tablas-das\\Tablas DAS - Proyecto de Unidad 3.xlsx"
wb = openpyxl.load_workbook(FILE)

# ──── Shared styles ────
HDR_FILL = PatternFill(start_color="FF1B3A5C", end_color="FF1B3A5C", fill_type="solid")
HDR_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFFFF")
SEC_HDR_FILL = PatternFill(start_color="FFD6E4F0", end_color="FFD6E4F0", fill_type="solid")
SEC_HDR_FONT = Font(name="Calibri", size=11, bold=True, color="FF1B3A5C")

WHITE = PatternFill(start_color="FFFFFFFF", end_color="FFFFFFFF", fill_type="solid")
ALT = PatternFill(start_color="FFF2F7FB", end_color="FFF2F7FB", fill_type="solid")

BOLD = Font(name="Calibri", size=11, bold=True)
NORM = Font(name="Calibri", size=11)

WRAP = Alignment(wrap_text=True, vertical="center")
WRAP_LEFT = Alignment(wrap_text=True, vertical="center", horizontal="left")

THIN_BORDER = Border(
    left=Side(style="thin", color="B0B0B0"),
    right=Side(style="thin", color="B0B0B0"),
    top=Side(style="thin", color="B0B0B0"),
    bottom=Side(style="thin", color="B0B0B0"),
)

def apply_border(ws, r, c):
    cell = ws.cell(row=r, column=c)
    cell.border = THIN_BORDER
    return cell

def fmt_header(ws, row_num, cols):
    for c in cols:
        cell = ws.cell(row=row_num, column=c)
        cell.font = HDR_FONT
        cell.fill = HDR_FILL
        cell.alignment = WRAP
        cell.border = THIN_BORDER

def fmt_data_rows(ws, start_row, end_row, cols):
    """Apply alternating row colors, border, wrap to data rows."""
    for r in range(start_row, end_row + 1):
        is_alt = ((r - start_row) % 2 == 1)
        fill = ALT if is_alt else WHITE
        for c in cols:
            cell = ws.cell(row=r, column=c)
            if cell.value is not None:
                cell.font = NORM
                cell.fill = fill
                cell.alignment = WRAP
            cell.border = THIN_BORDER

# ════════════════════════════════════════════
# 1. CONFORMACION DE EQUIPO
# ════════════════════════════════════════════
ws = wb["Conformacion de equipo"]
fmt_header(ws, 2, [2, 3])
fmt_data_rows(ws, 3, ws.max_row, [2, 3])

# ════════════════════════════════════════════
# 2. ESCENARIOS
# ════════════════════════════════════════════
ws = wb["Escenarios"]
fmt_header(ws, 4, [2, 3, 4])
fmt_data_rows(ws, 5, ws.max_row, [2, 3, 4])

# ════════════════════════════════════════════
# 3. ESCENARIOS DETALLE
# ════════════════════════════════════════════
ws = wb["Escenarios Detalle"]
scenario_header_rows = {2, 10, 18, 26, 34}
for r in range(2, ws.max_row + 1):
    for c in (2, 3):
        cell = ws.cell(row=r, column=c)
        cell.border = THIN_BORDER
        cell.alignment = WRAP
        if c == 3:
            cell.font = NORM
    cell_b = ws.cell(row=r, column=2)
    if cell_b.value is not None:
        if r in scenario_header_rows:
            cell_b.font = SEC_HDR_FONT
            cell_b.fill = SEC_HDR_FILL
        else:
            cell_b.font = BOLD
            cell_b.fill = ALT

# ════════════════════════════════════════════
# 4. REQUISITOS FUNCIONALES
# ════════════════════════════════════════════
ws = wb["Requisitos funcionales"]
fmt_header(ws, 2, [2, 3, 4, 5])
fmt_data_rows(ws, 3, ws.max_row, [2, 3, 4, 5])

# ════════════════════════════════════════════
# 5. REQUISITOS NO FUNCIONALES
# ════════════════════════════════════════════
ws = wb["Requisitos no funcionales"]
fmt_header(ws, 4, [2, 3, 4, 5])
fmt_data_rows(ws, 5, ws.max_row, [2, 3, 4, 5])

# ════════════════════════════════════════════
# 6. RESTRICCIONES
# ════════════════════════════════════════════
ws = wb["Restricciones"]
fmt_header(ws, 3, [2, 3, 4])
fmt_data_rows(ws, 4, ws.max_row, [2, 3, 4])

# ════════════════════════════════════════════
# 7. PRIORIZACION DE REQUERIMIENTOS
# ════════════════════════════════════════════
ws = wb["Priorizacion de requerimientos"]
fmt_header(ws, 2, [2, 3, 4])
fmt_data_rows(ws, 3, ws.max_row, [2, 3, 4])

# ════════════════════════════════════════════
# 8. DETALLES CASOS DE USO
# ════════════════════════════════════════════
ws = wb["Detalles Casos de Uso"]
SECTION_ROWS = {2, 9, 20, 30, 48, 59, 63}
HEADER_ROWS = {3, 10, 21, 31, 49, 60, 64}
# (section_header_row -> first_data_row)
SEC_DATA_START = {2: 4, 9: 11, 20: 22, 30: 32, 48: 50, 59: 61, 63: 65}

for r in range(2, ws.max_row + 1):
    # Determine section data start once per row
    data_start = 4
    for sr in sorted(SEC_DATA_START.keys(), reverse=True):
        if r >= SEC_DATA_START[sr]:
            data_start = SEC_DATA_START[sr]
            break
    is_data_alt = ((r - data_start) % 2 == 1)

    for c in range(2, ws.max_column + 1):
        cell = ws.cell(row=r, column=c)
        cell.border = THIN_BORDER
        if cell.value is None:
            continue
        cell.alignment = WRAP

        if r in SECTION_ROWS:
            cell.font = SEC_HDR_FONT
            cell.fill = SEC_HDR_FILL
        elif r in HEADER_ROWS:
            cell.font = HDR_FONT
            cell.fill = HDR_FILL
        elif c == 2:
            cell.font = BOLD
            cell.fill = ALT if is_data_alt else WHITE
        else:
            cell.font = NORM
            cell.fill = ALT if is_data_alt else WHITE

# ──── Column widths ────
SHEET_WIDTHS = {
    "Conformacion de equipo": {"B": 22, "C": 45},
    "Escenarios": {"B": 10, "C": 45, "D": 70},
    "Escenarios Detalle": {"B": 28, "C": 90},
    "Requisitos funcionales": {"B": 10, "C": 25, "D": 70, "E": 12},
    "Requisitos no funcionales": {"B": 12, "C": 22, "D": 75, "E": 12},
    "Restricciones": {"B": 10, "C": 60, "D": 55},
    "Priorizacion de requerimientos": {"B": 10, "C": 60, "D": 12},
    "Detalles Casos de Uso": {"B": 12, "C": 15, "D": 85, "E": 12},
}

for sname, cols in SHEET_WIDTHS.items():
    ws = wb[sname]
    ws.column_dimensions["A"].width = 3
    for col_letter, w in cols.items():
        ws.column_dimensions[col_letter].width = w
    for r in range(1, ws.max_row + 1):
        ws.row_dimensions[r].height = None

wb.save(FILE)
print("OK - Tablas DAS disenio corregido")

# ═══════════════════════════════════════════════════════
# DOT_VOTING: ensure wrap_text, borders, auto row heights
# ═══════════════════════════════════════════════════════
FILE2 = "C:\\Users\\HP\\Desktop\\drive-download-20260622T203932Z-3-001\\DAS_U3_PROYECTO\\entregables\\dot-voting\\FORMATO_DOT_VOTING.xlsx"
wb2 = openpyxl.load_workbook(FILE2)

for ws in wb2.worksheets:
    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            cell = ws.cell(row=r, column=c)
            if cell.value is not None:
                cell.alignment = WRAP
                cell.border = THIN_BORDER
            else:
                cell.border = THIN_BORDER
        ws.row_dimensions[r].height = None

wb2.save(FILE2)
print("OK - DOT_VOTING formateado")

# ═══════════════════════════════════════════════════════
# CASOS DE USO: ensure wrap, borders, auto row heights
# ═══════════════════════════════════════════════════════
FILE3 = "C:\\Users\\HP\\Desktop\\drive-download-20260622T203932Z-3-001\\DAS_U3_PROYECTO\\entregables\\casos-de-uso\\Descripcion de Casos de Uso.xlsx"
wb3 = openpyxl.load_workbook(FILE3)

for ws in wb3.worksheets:
    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = THIN_BORDER
            if cell.value is not None:
                cell.alignment = WRAP
        ws.row_dimensions[r].height = None

wb3.save(FILE3)
print("OK - CASOS DE USO formateado")
