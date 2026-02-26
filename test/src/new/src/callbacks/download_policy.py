import logging
import html
from io import BytesIO

import requests
from rest_framework.response import Response
import base64

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
)
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor

logger = logging.getLogger(__name__)


def build_styles():
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="BB_DocTitle",
        fontName="Helvetica-Bold",
        fontSize=18,
        alignment=TA_CENTER,
        spaceAfter=18,
    ))

    styles.add(ParagraphStyle(
        name="BB_SectionTitle",
        fontName="Helvetica-Bold",
        fontSize=14,
        textColor=HexColor("#111111"),
        spaceBefore=18,
        spaceAfter=8,
    ))

    styles.add(ParagraphStyle(
        name="BB_FieldLabel",
        fontName="Helvetica-Bold",
        fontSize=10.5,
        textColor=HexColor("#333333"),
    ))

    styles.add(ParagraphStyle(
        name="BB_FieldValue",
        fontName="Helvetica",
        fontSize=10.5,
        leading=13,
    ))

    styles.add(ParagraphStyle(
        name="BB_BodyText",
        fontName="Helvetica",
        fontSize=10.5,
        leading=14,
        spaceAfter=6,
    ))

    styles.add(ParagraphStyle(
        name="BB_ListText",
        fontName="Helvetica",
        fontSize=10.5,
        leftIndent=10,
        leading=13,
        spaceAfter=3,
    ))

    return styles


def esc(v):
    return html.escape(str(v))


def render_kv_block(elements, block, styles):
    items = block.get("items", [])
    if not items:
        return

    table_data = []

    for it in items:
        label_text = esc(it.get("label", ""))
        value_text = esc(it.get("value", "")).replace("\n", "<br/>")

        label = Paragraph(label_text, styles["BB_FieldLabel"])
        value = Paragraph(value_text, styles["BB_FieldValue"])

        table_data.append([label, value])

    table = Table(
        table_data,
        colWidths=["35%", "65%"],  # ✅ responsive instead of fixed
        hAlign="LEFT",
        repeatRows=0,
    )

    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),

        # ✅ padding — CRITICAL for readability
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),

        # subtle row separation (professional look)
        ("LINEBELOW", (0, 0), (-1, -1), 0.15, HexColor("#e6e6e6")),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 10))  # ✅ more breathing room


from reportlab.platypus import Table, TableStyle, Paragraph, Spacer
from reportlab.lib.colors import HexColor


def render_table_block(elements, block, styles, available_width=500):
    cols = block.get("columns", [])
    rows = block.get("rows", [])
    if not cols:
        return

    header = [
        Paragraph(str(col), styles["Normal"])
        for col in cols
    ]

    wrapped_rows = []
    for row in rows:
        wrapped_rows.append([
            Paragraph(str(cell), styles["Normal"])
            for cell in row
        ])

    table_data = [header] + wrapped_rows

    num_cols = len(cols)
    col_width = available_width / num_cols
    col_widths = [col_width] * num_cols

    table = Table(
        table_data,
        colWidths=col_widths,         
        hAlign="LEFT",
        repeatRows=1,
        splitByRow=1,                 
    )

    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.25, HexColor("#d9d9d9")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#f5f5f5")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTSIZE", (0, 0), (-1, -1), 9.5),

        # padding
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 14))


def render_text_block(elements, block, styles):
    text = block.get("value", "")
    if text:
        p = Paragraph(
            esc(text).replace("\n", "<br/>"),
            styles["BB_BodyText"],
        )
        elements.append(p)
        elements.append(Spacer(1, 6))


def render_list_block(elements, block, styles):
    items = block.get("items", [])
    for it in items:
        p = Paragraph(f"• {esc(it)}", styles["BB_ListText"])
        elements.append(p)
    elements.append(Spacer(1, 6))


def render_block(elements, block, styles):
    t = block.get("type")
    if t == "kv":
        render_kv_block(elements, block, styles)
    elif t == "table":
        render_table_block(elements, block, styles)
    elif t == "text":
        render_text_block(elements, block, styles)
    elif t == "list":
        render_list_block(elements, block, styles)


def render_section(elements, section, styles):
    title = section.get("title", "")
    blocks = section.get("content", {}).get("blocks", [])

    if title:
        elements.append(Spacer(1, 6))  # ✅ top breathing
        elements.append(
            Paragraph(esc(title), styles["BB_SectionTitle"])
        )
        elements.append(Spacer(1, 4))  # ✅ enforce rhythm

    for b in blocks:
        render_block(elements, b, styles)

    elements.append(Spacer(1, 6))  # ✅ section bottom space


def generate_pdf(sections, title, logo_url=None):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    styles = build_styles()
    elements = []

    if logo_url:
        try:
            r = requests.get(logo_url, timeout=10)
            r.raise_for_status()
            img = Image(BytesIO(r.content))
            img.drawHeight = 42
            img.drawWidth = 42
            img.hAlign = "CENTER"
            elements.append(img)
            elements.append(Spacer(1, 8))
        except Exception:
            logger.warning("Logo load failed")

    elements.append(
        Paragraph(esc(title), styles["BB_DocTitle"])
    )
    elements.append(Spacer(1, 8))

    for sec in sections:
        render_section(elements, sec, styles)

    doc.build(elements)
    buffer.seek(0)
    return buffer


def normalize_sections(policy_data):
    if not policy_data:
        return []

    if isinstance(policy_data, list):
        return policy_data

    if isinstance(policy_data, dict):
        return list(policy_data.values())

    return []


def split_artifact_name(value: str):
    head, version = value.rsplit("_", 1)
    source, category, name = head.split("_", 2)
    return source, category, name, version


def callback(request, **kwargs):
    try:
        reference_id = request.query_params.get("reference_id")

        resp = requests.get(
            url="http://bud-core-llm-svc-svc:6334/llm/upload/",
            headers=request.headers,
            params={"reference_id": reference_id, "no_pagination": True},
            timeout=10,
        )

        data = resp.json()

        policy_data = {}
        for d in data:
            if d.get("reference_id") == reference_id:
                policy_data = d.get("data")
                break

        if not policy_data:
            return Response({"error": "No Policy Found"}, 404)

        _, _, title, _ = split_artifact_name(reference_id)
        sections = normalize_sections(policy_data)

        pdf_buffer = generate_pdf(
            sections,
            title,
            logo_url="https://www.bankbuddy.ai/Bankbuddy_logo.png",
        )

        pdf_bytes = pdf_buffer.getvalue()
        # pdf_b64 = base64.b64encode(pdf_bytes).decode("utf-8")
        # return Response(
        #     {
        #         "reference_id": reference_id,
        #         "file_name": f"{title}.pdf",
        #         "content_type": "application/pdf",
        #         "file_base64": pdf_b64,
        #     },
        #     status=200,
        # )

        files = {
            "file": (
                f"{title}.pdf",
                pdf_bytes,
                "application/pdf",
            )
        }

        upload_response = requests.post(
            url="http://bud-core-notification-svc-svc:8515/notification/upload-media/",
            headers={"Cookie": "tenant=mashreqdev"},
            files=files,
            timeout=10,
        )
        upload_response.raise_for_status()

        return Response(upload_response.json(), 200)



    except Exception as e:
        logger.exception("PDF callback failed")
        return Response(
            {"error": f"Internal Server Error: {e}"},
            status=500,
        )