import re
import sys
import logging
from typing import List, Dict, Tuple
import io


# from docx import Document
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)

PATH = "client_metadata/policydemo/src/packages"
if PATH not in sys.path:
    sys.path.append(PATH)
    
import pdfplumber

SECTION_PATTERN = re.compile(
    r"""^(
        (\d+(\.\d+)*[\)\.\-:]\s+) |
        ((section|article|chapter|clause|part)\s+\d+[\)\.\-:]?\s+)
    )""",
    re.IGNORECASE | re.VERBOSE
)
DESCRIPTION_PATTERN = re.compile(r"^description\s*:", re.IGNORECASE)


def is_bullet_style(style_name: str) -> bool:
    return bool(style_name) and style_name.startswith("List")


def normalize_paragraphs(
    paragraphs: List[Tuple[str, str]]
) -> List[Dict[str, str]]:
    normalized = []

    for text, style in paragraphs:
        cleaned = text.strip()
        if not cleaned:
            continue

        normalized.append({
            "text": cleaned,
            "style": style or ""
        })

    return normalized
def parse_to_json(normalized_paragraphs):
    document_title = ""
    sections = []
    current_section = None
    section_index = 1

    for para in normalized_paragraphs:
        text = para["text"]

        # Document title = first non-numbered line
        if not document_title and not SECTION_PATTERN.match(text):
            document_title = text
            continue

        # Section start
        if SECTION_PATTERN.match(text):
            if current_section:
                sections.append( current_section)
                section_index += 1

            current_section = {
                "title": text,
                "description": "",
                "content": ""
            }
            continue

        # Description line
        if text.lower().startswith("description:"):
            desc = text.split(":", 1)[1].strip()
            if current_section:
                current_section["description"] += (
                    "\n" + desc if current_section["description"] else desc
                )
            continue

        # Content
        if current_section:
            current_section["content"] += text + "\n"

    # Append last section
    if current_section:
        sections.append( current_section
        )

    return {
        "document_title": document_title,
        "sections": sections
    }

# def docx_to_json(docx_file) -> Dict:
#     document = Document(docx_file)

#     paragraphs = [
#         (p.text, p.style.name if p.style else "")
#         for p in document.paragraphs
#     ]

#     return parse_to_json(normalize_paragraphs(paragraphs))


def pdf_to_json(pdf_file) -> Dict:
    paragraphs = []

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue

            for line in text.splitlines():
                line = line.strip()
                if not line:
                    continue

                style = "Heading" if SECTION_PATTERN.match(line) else ""
                paragraphs.append((line, style))

    return parse_to_json(normalize_paragraphs(paragraphs))



def callback(request, **kwargs):
    uploaded_file = request.FILES.get("file")
    file_bytes = request.data.get("file")

    if uploaded_file:
        file_obj = uploaded_file
        filename = uploaded_file.name.lower()

    elif isinstance(file_bytes, (bytes, bytearray)):
        file_obj = io.BytesIO(file_bytes)
        filename = "uploaded.pdf"

    else:
        return Response(
            {"error": "No file provided"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        result = pdf_to_json(file_obj)

        return Response(
            {"results": result},
            status=status.HTTP_200_OK
        )

    except Exception:
        logger.exception(
            "Failed to parse uploaded document",
            extra={"filename": filename}
        )
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )