from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)

PAGE_WIDTH, PAGE_HEIGHT = A4


def _styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="TitleCustom",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#0f172a"),
        spaceAfter=10,
    ))
    styles.add(ParagraphStyle(
        name="HeadingCustom",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#1e3a8a"),
        spaceBefore=8,
        spaceAfter=6,
    ))
    styles.add(ParagraphStyle(
        name="BodyCustom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor("#111827"),
        spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="SmallCustom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#374151"),
        spaceAfter=4,
    ))
    return styles


def _header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica-Bold", 9)
    canvas.setFillColor(colors.HexColor("#334155"))
    canvas.drawString(2 * cm, PAGE_HEIGHT - 1.3 * cm, "PROTO_ANALYTIXI4 - Reporte")
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(PAGE_WIDTH - 2 * cm, 1.1 * cm, f"Página {doc.page}")
    canvas.restoreState()


def _table(data, col_widths=None, header_bg="#e2e8f0"):
    table = Table(data, colWidths=col_widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(header_bg)),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#0f172a")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("LEADING", (0, 0), (-1, -1), 11),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbd5e1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return table


def build_diagnosis_pdf(resultado: dict) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        topMargin=2.0 * cm,
        bottomMargin=1.8 * cm,
        title="Diagnóstico de Madurez Industria 4.0",
    )
    styles = _styles()
    story = []

    empresa = resultado["empresa"]
    nivel = resultado["nivel_score"]
    global_rec = resultado["recomendacion_global"]

    story.append(Paragraph("Diagnóstico de Madurez en Industria 4.0", styles["TitleCustom"]))
    story.append(Paragraph(
        f"<b>Empresa:</b> {empresa['nombre']}<br/>"
        f"<b>Sector:</b> {empresa['sector']}<br/>"
        f"<b>Tipo de empresa:</b> {empresa['tipo_empresa']}<br/>"
        f"<b>Score ponderado:</b> {resultado['score']:.3f}<br/>"
        f"<b>Nivel por score:</b> {nivel['nombre_nivel']} ({nivel['codigo']})<br/>"
        f"<b>Nivel predicho por IA:</b> {resultado['nivel_modelo']}",
        styles["BodyCustom"]
    ))
    story.append(Spacer(1, 0.25 * cm))

    story.append(Paragraph("Lectura ejecutiva", styles["HeadingCustom"]))
    story.append(Paragraph(nivel["descripcion"], styles["BodyCustom"]))
    story.append(Paragraph(f"<b>Objetivo del nivel actual:</b> {nivel['objetivo_nivel']}", styles["BodyCustom"]))
    story.append(Paragraph(f"<b>Hacia dónde debe apuntar:</b> {global_rec['siguiente_nivel']}", styles["BodyCustom"]))
    story.append(Paragraph(f"<b>Siguiente paso sugerido:</b> {nivel['siguiente_paso']}", styles["BodyCustom"]))
    story.append(Paragraph(global_rec["mensaje"], styles["BodyCustom"]))

    story.append(Paragraph("Promedios por dimensión", styles["HeadingCustom"]))
    dim_data = [["Código", "Promedio"]]
    for k, v in resultado["promedios_dimensiones"].items():
        dim_data.append([k, f"{v:.2f}"])
    story.append(_table(dim_data, col_widths=[3 * cm, 4 * cm]))
    story.append(Spacer(1, 0.25 * cm))

    story.append(Paragraph("Interpretación y recomendaciones por dimensión", styles["HeadingCustom"]))
    rec_data = [["Código", "Dimensión", "Valor", "Estado", "Objetivo", "Recomendación"]]
    for item in resultado["recomendaciones_dimensiones"]:
        rec_data.append([
            item["codigo"],
            item["dimension"],
            f"{item['valor']:.2f}",
            item["estado"],
            item["objetivo"],
            item["recomendacion"],
        ])
    story.append(_table(rec_data, col_widths=[1.4*cm, 3.4*cm, 1.3*cm, 1.7*cm, 4.2*cm, 6.0*cm]))
    story.append(Spacer(1, 0.2 * cm))

    story.append(Paragraph("Fortalezas y brechas", styles["HeadingCustom"]))
    fortalezas = resultado.get("fortalezas", [])
    brechas = resultado.get("brechas", [])
    fort_text = "<br/>".join([f"- {x['dimension']}: {x['interpretacion']}" for x in fortalezas]) or "No se identificaron fortalezas altas."
    bre_text = "<br/>".join([f"- {x['dimension']}: {x['interpretacion']}" for x in brechas]) or "No se identificaron brechas críticas."
    story.append(Paragraph(f"<b>Fortalezas:</b><br/>{fort_text}", styles["BodyCustom"]))
    story.append(Paragraph(f"<b>Brechas:</b><br/>{bre_text}", styles["BodyCustom"]))

    doc.build(story, onFirstPage=_header_footer, onLaterPages=_header_footer)
    return buffer.getvalue()


def build_roadmap_pdf(resultado: dict) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        topMargin=2.0 * cm,
        bottomMargin=1.8 * cm,
        title="Hoja de Ruta de Transformación Digital",
    )
    styles = _styles()
    story = []

    empresa = resultado["empresa"]
    global_rec = resultado["recomendacion_global"]
    brechas = sorted(resultado["recomendaciones_dimensiones"], key=lambda x: x["valor"])

    story.append(Paragraph("Hoja de Ruta de Transformación Digital", styles["TitleCustom"]))
    story.append(Paragraph(
        f"<b>Empresa:</b> {empresa['nombre']}<br/>"
        f"<b>Punto de partida:</b> {global_rec['nivel_actual']}<br/>"
        f"<b>Objetivo actual:</b> {global_rec['objetivo_actual']}<br/>"
        f"<b>Hacia dónde apuntar:</b> {global_rec['siguiente_nivel']}",
        styles["BodyCustom"]
    ))

    story.append(Paragraph("Enfoque estratégico", styles["HeadingCustom"]))
    story.append(Paragraph(global_rec["mensaje"], styles["BodyCustom"]))

    def add_stage(title, items):
        story.append(Paragraph(title, styles["HeadingCustom"]))
        if not items:
            story.append(Paragraph("Sin acciones específicas para esta etapa.", styles["SmallCustom"]))
            return
        table_data = [["Dimensión", "Objetivo", "Dirección sugerida", "Acción recomendada"]]
        for item in items:
            table_data.append([
                item["dimension"],
                item["objetivo"],
                item["hacia_donde"],
                item["recomendacion"],
            ])
        story.append(_table(table_data, col_widths=[3.8*cm, 4.6*cm, 4.6*cm, 5.5*cm]))
        story.append(Spacer(1, 0.2 * cm))

    add_stage("Corto plazo - prioridades inmediatas", brechas[:3])
    add_stage("Mediano plazo - consolidación", brechas[3:6])
    add_stage("Largo plazo - escalamiento", brechas[6:])

    story.append(Paragraph("Meta de evolución", styles["HeadingCustom"]))
    story.append(Paragraph(
        f"El siguiente paso clave para avanzar hacia el siguiente nivel es: <b>{global_rec['siguiente_paso']}</b>.",
        styles["BodyCustom"]
    ))

    doc.build(story, onFirstPage=_header_footer, onLaterPages=_header_footer)
    return buffer.getvalue()
