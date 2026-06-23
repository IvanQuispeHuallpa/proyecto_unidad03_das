"""
Estiliza ambos documentos con diseño profesional y consistente.
"""
import os
import openpyxl
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side, NamedStyle
)
from openpyxl.utils import get_column_letter
from copy import copy

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAS_PATH = os.path.join(BASE_DIR, "entregables", "tablas-das", "Tablas DAS - Proyecto de Unidad 3.xlsx")
CU_PATH = os.path.join(BASE_DIR, "entregables", "casos-de-uso", "Descripcion de Casos de Uso.xlsx")

# ─── Color palette ─────────────────────────────────────────────────────────
HEADER_FILL = PatternFill(start_color="1B3A5C", end_color="1B3A5C", fill_type="solid")       # dark navy
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
SUBHEADER_FILL = PatternFill(start_color="3C78D8", end_color="3C78D8", fill_type="solid")     # blue
SUBHEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
SECTION_FILL = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")       # light blue
SECTION_FONT = Font(name="Calibri", size=11, bold=True, color="1B3A5C")
DATA_FONT = Font(name="Calibri", size=11)
DATA_FONT_BOLD = Font(name="Calibri", size=11, bold=True)
ROW_ALT_FILL = PatternFill(start_color="F2F7FB", end_color="F2F7FB", fill_type="solid")       # very light blue
WHITE_FILL = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
RISK_FILL = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")          # light orange (for exception flows)

THIN_BORDER = Border(
    left=Side(style="thin", color="B0B0B0"),
    right=Side(style="thin", color="B0B0B0"),
    top=Side(style="thin", color="B0B0B0"),
    bottom=Side(style="thin", color="B0B0B0"),
)
BOTTOM_BORDER = Border(
    bottom=Side(style="medium", color="1B3A5C"),
)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
CENTER_TOP = Alignment(horizontal="center", vertical="top", wrap_text=True)


# ═════════════════════════════════════════════════════════════════════════
#  Helper functions
# ═════════════════════════════════════════════════════════════════════════

def apply_cell(cell, value=None, font=None, fill=None, alignment=None, border=None):
    if value is not None:
        cell.value = value
    if font: cell.font = font
    if fill: cell.fill = fill
    if alignment: cell.alignment = alignment
    if border: cell.border = border

def style_header_row(ws, row, col_start, col_end):
    """Apply navy header style to a row range."""
    for c in range(col_start, col_end + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = CENTER
        cell.border = THIN_BORDER

def style_data_rows(ws, start_row, end_row, col_start, col_end):
    """Apply alternating row colors + borders to data range."""
    for r in range(start_row, end_row + 1):
        is_alt = (r - start_row) % 2 == 1
        for c in range(col_start, col_end + 1):
            cell = ws.cell(row=r, column=c)
            if cell.font == Font():  # only override if default
                cell.font = DATA_FONT
            if is_alt and (cell.fill == PatternFill() or cell.fill.start_color.rgb == "00000000"):
                cell.fill = ROW_ALT_FILL
            elif not is_alt and (cell.fill == PatternFill() or cell.fill.start_color.rgb == "00000000"):
                cell.fill = WHITE_FILL
            cell.alignment = WRAP
            cell.border = THIN_BORDER

def set_col_widths(ws, widths):
    """Set column widths from a dict {col_letter: width}."""
    for col, w in widths.items():
        ws.column_dimensions[col].width = w

# ═════════════════════════════════════════════════════════════════════════
#  1. TABLAS DAS
# ═════════════════════════════════════════════════════════════════════════

def style_tablas_das():
    wb = openpyxl.load_workbook(DAS_PATH)

    # ── 1.1 Conformacion de equipo ──
    ws = wb["Conformacion de equipo"]
    set_col_widths(ws, {"A": 3, "B": 20, "C": 40})
    style_header_row(ws, 2, 2, 3)
    style_data_rows(ws, 3, 6, 2, 3)

    # ── 1.2 Escenarios ──
    ws = wb["Escenarios"]
    set_col_widths(ws, {"A": 3, "B": 8, "C": 40, "D": 65})
    style_header_row(ws, 4, 2, 4)
    style_data_rows(ws, 5, 18, 2, 4)

    # ── 1.3 Escenarios Detalle ──
    ws = wb["Escenarios Detalle"]
    set_col_widths(ws, {"A": 3, "B": 25, "C": 70})
    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            cell = ws.cell(row=r, column=c)
            if cell.value is not None:
                # Section titles (Seguridad, Rendimiento, Disponibilidad)
                if isinstance(cell.value, str) and cell.value in ("Seguridad", "Rendimiento", "Disponibilidad"):
                    apply_cell(cell, font=SECTION_FONT, fill=SECTION_FILL, alignment=WRAP, border=THIN_BORDER)
                # Row labels (Descripcion de escenario, etc.)
                elif isinstance(cell.value, str) and cell.font.bold:
                    apply_cell(cell, font=DATA_FONT_BOLD, fill=ROW_ALT_FILL, alignment=WRAP, border=THIN_BORDER)
                else:
                    apply_cell(cell, font=DATA_FONT, alignment=WRAP, border=THIN_BORDER)

    # ── 1.4 Requisitos funcionales (preserve content, just style) ──
    ws = wb["Requisitos funcionales"]
    set_col_widths(ws, {"A": 3, "B": 10, "C": 18, "D": 60, "E": 12})
    style_header_row(ws, 2, 2, 5)
    style_data_rows(ws, 3, 14, 2, 5)
    # Center the priority column
    for r in range(3, 15):
        ws.cell(row=r, column=5).alignment = CENTER

    # ── 1.5 Requisitos no funcionales ──
    ws = wb["Requisitos no funcionales"]
    set_col_widths(ws, {"A": 3, "B": 12, "C": 20, "D": 65, "E": 12})
    style_header_row(ws, 4, 2, 5)
    style_data_rows(ws, 5, 18, 2, 5)
    for r in range(5, 19):
        ws.cell(row=r, column=5).alignment = CENTER

    # ── 1.6 Restricciones ──
    ws = wb["Restricciones"]
    set_col_widths(ws, {"A": 3, "B": 10, "C": 55, "D": 50})
    style_header_row(ws, 3, 2, 4)
    style_data_rows(ws, 4, 12, 2, 4)

    # ── 1.7 Priorizacion de requerimientos ──
    ws = wb["Priorizacion de requerimientos"]
    set_col_widths(ws, {"A": 3, "B": 10, "C": 55, "D": 12})
    style_header_row(ws, 2, 2, 4)
    style_data_rows(ws, 3, 14, 2, 4)
    for r in range(3, 15):
        ws.cell(row=r, column=4).alignment = CENTER

    # ── 1.8 Detalles Casos de Uso ──
    ws = wb["Detalles Casos de Uso"]
    set_col_widths(ws, {"A": 3, "B": 12, "C": 14, "D": 70, "E": 12})

    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            cell = ws.cell(row=r, column=c)
            if cell.value is not None:
                val_str = str(cell.value)
                is_module_header = (
                    val_str.startswith("MODULO") or
                    val_str in ("LOGIN",)
                )
                if is_module_header:
                    cell.font = SECTION_FONT
                    cell.fill = SECTION_FILL
                    cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
                    cell.border = THIN_BORDER
                elif val_str == "ID":
                    cell.font = HEADER_FONT
                    cell.fill = HEADER_FILL
                    cell.alignment = CENTER
                    cell.border = THIN_BORDER
                elif val_str in ("Actor", "Requerimiento", "Prioridad"):
                    cell.font = SUBHEADER_FONT
                    cell.fill = SUBHEADER_FILL
                    cell.alignment = CENTER
                    cell.border = THIN_BORDER
                elif val_str.startswith("RF-"):
                    cell.font = DATA_FONT_BOLD
                    cell.fill = WHITE_FILL
                    cell.alignment = CENTER_TOP if cell.column in (2, 5) else WRAP
                    cell.border = THIN_BORDER
                else:
                    cell.font = DATA_FONT
                    cell.fill = WHITE_FILL
                    cell.alignment = WRAP
                    cell.border = THIN_BORDER

    wb.save(DAS_PATH)
    print("[OK] Tablas DAS estilizado")


# ═════════════════════════════════════════════════════════════════════════
#  2. DESCRIPCION DE CASOS DE USO
# ═════════════════════════════════════════════════════════════════════════

CU_LABEL_FILL = PatternFill(start_color="0B5394", end_color="0B5394", fill_type="solid")     # dark blue labels
CU_FLOW_FILL = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")       # light blue flow header
CU_EXC_FILL = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")        # orange exception header
CU_WHITE = WHITE_FILL
CU_BORDER = Border(
    left=Side(style="thin", color="808080"),
    right=Side(style="thin", color="808080"),
    top=Side(style="thin", color="808080"),
    bottom=Side(style="thin", color="808080"),
)
CU_LABEL_FONT = Font(name="Times New Roman", size=12, bold=True, color="FFFFFF")
CU_VALUE_FONT = Font(name="Times New Roman", size=12)
CU_FLOW_FONT = Font(name="Times New Roman", size=12, bold=True, color="1B3A5C")
CU_HEADER_FONT_WHITE = Font(name="Times New Roman", size=12, bold=True, color="FFFFFF")
CU_WRAP = Alignment(wrap_text=True, vertical="top")
CU_CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)


def style_cu_sheet(ws):
    """Apply professional styling to one use case sheet."""
    rows_data = {}  # track which rows have what type of data

    for r in range(1, ws.max_row + 1):
        b_val = ws.cell(row=r, column=2).value
        c_val = ws.cell(row=r, column=3).value
        d_val = ws.cell(row=r, column=4).value
        merged = []
        for mr in ws.merged_cells.ranges:
            cell_coord = f"B{r}"
            if cell_coord in mr:
                merged.append(mr)

        # Row classification
        is_label = b_val and isinstance(b_val, str) and b_val not in (
            "Flujo Normal de eventos", "Usuario", "Sistema"
        ) and not str(b_val).startswith("Flujo de excepcion")
        is_flow_header = b_val == "Flujo Normal de eventos"
        is_exc_header = b_val and isinstance(b_val, str) and str(b_val).startswith("Flujo de excepcion")
        is_table_header = b_val == "Usuario" or b_val == "Sistema"
        is_anexos = b_val == "Anexos"

        # Style label cells (col B)
        if is_label:
            c = ws.cell(row=r, column=2)
            c.font = CU_LABEL_FONT
            c.fill = CU_LABEL_FILL
            c.alignment = CU_WRAP
            c.border = CU_BORDER

        # Style value cells (col C/D)
        for col in (3, 4):
            c = ws.cell(row=r, column=col)
            if c.value is not None:
                c.font = CU_VALUE_FONT
                c.fill = CU_WHITE
                c.alignment = CU_WRAP
                c.border = CU_BORDER

        # Style flow header
        if is_flow_header:
            ws.cell(row=r, column=2).font = CU_FLOW_FONT
            ws.cell(row=r, column=2).fill = CU_FLOW_FILL
            ws.cell(row=r, column=2).alignment = CU_CENTER
            ws.cell(row=r, column=2).border = CU_BORDER
            # unmerge and spread style
            for col in (3, 4):
                c = ws.cell(row=r, column=col)
                c.font = CU_FLOW_FONT
                c.fill = CU_FLOW_FILL
                c.alignment = CU_CENTER
                c.border = CU_BORDER

        # Style table headers (Usuario | Sistema)
        if is_table_header:
            ws.cell(row=r, column=2).font = CU_HEADER_FONT_WHITE
            ws.cell(row=r, column=2).fill = CU_LABEL_FILL
            ws.cell(row=r, column=2).alignment = CU_CENTER
            ws.cell(row=r, column=2).border = CU_BORDER
            ws.cell(row=r, column=4).font = CU_HEADER_FONT_WHITE
            ws.cell(row=r, column=4).fill = CU_LABEL_FILL
            ws.cell(row=r, column=4).alignment = CU_CENTER
            ws.cell(row=r, column=4).border = CU_BORDER

        # Style exception headers
        if is_exc_header:
            for col in (2, 3, 4):
                c = ws.cell(row=r, column=col)
                c.font = Font(name="Times New Roman", size=12, bold=True, color="C55A11")
                c.fill = CU_EXC_FILL
                c.alignment = CU_CENTER
                c.border = CU_BORDER

        # Style Anexos
        if is_anexos:
            ws.cell(row=r, column=2).font = CU_LABEL_FONT
            ws.cell(row=r, column=2).fill = CU_LABEL_FILL
            ws.cell(row=r, column=2).alignment = CU_WRAP
            ws.cell(row=r, column=2).border = CU_BORDER


def style_casos_de_uso():
    wb = openpyxl.load_workbook(CU_PATH)
    for name in wb.sheetnames:
        ws = wb[name]
        style_cu_sheet(ws)
    wb.save(CU_PATH)
    print(f"[OK] Descripcion de Casos de Uso estilizado ({len(wb.sheetnames)} hojas)")


# ═════════════════════════════════════════════════════════════════════════
#  MAIN
# ═════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    style_tablas_das()
    style_casos_de_uso()
    print("¡Estilizado completado!")
