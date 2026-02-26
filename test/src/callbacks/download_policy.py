import json
from django.http import HttpResponse
from rest_framework.response import Response

import logging
logger = logging.getLogger(__name__)
import requests
import sys
PATH = "client_metadata/policydemo/src/packages"
if PATH not in sys.path:
    sys.path.append(PATH)
    
    
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
    
from io import BytesIO
import requests

from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image
)
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
import requests
from io import BytesIO
from reportlab.platypus import Image
from reportlab.lib.units import inch

def generate_pdf(data, title, logo_url=None):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="DocTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=HexColor("#1f2937"),
        spaceAfter=20,
    ))

    styles.add(ParagraphStyle(
        name="SectionHeader",
        parent=styles["Heading2"],
        spaceBefore=12,
        spaceAfter=8,
    ))

    styles.add(ParagraphStyle(
        name="SectionBody",
        parent=styles["BodyText"],
        leading=14,
        spaceAfter=16,
    ))

    elements = []

    if logo_url:
        response = requests.get(logo_url, timeout=10)
        response.raise_for_status()

        logo_buffer = BytesIO(response.content)

        logo = Image(logo_buffer)

        scale = 0.1  
        logo.drawWidth = logo.imageWidth * scale
        logo.drawHeight = logo.imageHeight * scale

        logo.hAlign = "CENTER"

        elements.append(logo)
        elements.append(Spacer(1, 12))

    # Title
    elements.append(Paragraph(title, styles["DocTitle"]))
    elements.append(Spacer(1, 20))

    # Sections
    for i, sec in enumerate(data, start=1):
        elements.append(
            Paragraph(f"Section {i}: {sec['title']}", styles["SectionHeader"])
        )
        elements.append(
            Paragraph(sec["content"], styles["SectionBody"])
        )

    doc.build(elements)
    buffer.seek(0)
    return buffer



def split_artifact_name(value: str):
    head, version = value.rsplit("_", 1)
    version_num = int(version.lstrip("v"))

    source, category, name = head.split("_", 2)

    return source, category, name, version_num



def callback(request, **kwargs):
    try:
        payload = request.data
        
        reference_id = request.query_params.get("reference_id")
        
        response = requests.get(url ="http://bud-core-llm-svc-svc:6334/llm/upload/",headers=request.headers, params={"reference_id":reference_id,"no_pagination":True}, timeout=10)
        logger.info(f"LLM API response: {response.text}")
        data = response.json()
        
        policy_data={}
        for d in data:
            if d.get("reference_id") == reference_id:
                policy_data=d.get("data")
                break
        
        if not policy_data:
            logger.error("Policy Not found")
            return Response({"error":"No Policy Found"},404)
            
        _, _, title, _ = split_artifact_name(reference_id)
        
        
        
        logger.info(f"Data from id :{policy_data}")
        policy_data_formatted = [next(iter(section.values())) for section in policy_data]
        
        logger.debug(f"policy_data_formatted: {policy_data_formatted}")
        logo_url="https://www.bankbuddy.ai/Bankbuddy_logo.png"

        pdf_buffer = generate_pdf(policy_data_formatted, title,logo_url)
        pdf_bytes = pdf_buffer.getvalue()
        
        files = {
            "file": (
                f"{title}.pdf",
                pdf_bytes,
                "application/pdf"
            )
        }

        upload_response = requests.post(
            url="http://bud-core-notification-svc-svc:8515/notification/upload-media/",
            headers={
                "Cookie":"tenant=policydemo"
            },
            files=files,
            timeout=10
        )
        upload_response.raise_for_status()

        upload_data = upload_response.json()
        

        return Response(upload_data,200)

    except Exception as e:
        logger.error(f"Exception occurred: {e}", exc_info=True)
        return Response(
            {"error": f"Internal Server Error: {e}"},
            status=500
        )