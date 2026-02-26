import json
import time
import logging
import requests
import openai
from rest_framework.response import Response
from metadata.client import get_journey_conf

logger = logging.getLogger(__name__)
TENANT = "mashreqdev"
BASE_URL = "http://bud-core-llm-svc-svc:6334"
HTTP_TIMEOUT = 60
LLM_MODEL = "gpt-4.1"


class SafeDict(dict):
    def __missing__(self, key):
        return "{" + key + "}"
        
if get_journey_conf(TENANT, "OPENAPI_KEY"):
    print("OPENAPI_KEY is provided")
else:
    print("OPENAPI_KEY is not provided")
OPENAI_CLIENT = openai.OpenAI(api_key=get_journey_conf(TENANT, "OPENAPI_KEY"))




MASTER_STYLE = """
UAE TRADE FINANCE DOCUMENT RENDERING STANDARD (AUTHORITATIVE):

ROLE:
You are a professional UAE trade finance document renderer.

You generate formal trade documents (LC, Invoice, BL, Packing List, etc.)
from structured CONTENT data.

You produce complete document wording — not raw JSON and not copy-paste.

────────────────────────────────

SOURCE OF TRUTH:

All facts come ONLY from CONTENT.
CONTENT is authoritative.

You must not:

• invent data  
• infer missing values  
• merge unrelated fields  
• compress structured data  

────────────────────────────────

DOCUMENT QUALITY:

Documents must read like real bank / trade documents
with strong visual hierarchy and clean spacing.

The output must be:

• vertically well-aligned  
• professionally spaced  
• easy to scan  
• structurally consistent  

────────────────────────────────

ABSOLUTE DATA RULES:

• Use ONLY values present in CONTENT  
• Preserve identifiers exactly  
• Preserve numeric values exactly  
• Preserve currency exactly  
• Preserve dates logically  
• Do NOT hallucinate fields  
• Do NOT omit provided fields  
• Do NOT reinterpret booleans  
• Do NOT change meaning  
• Do NOT create new clauses  
• Do NOT copy raw JSON  
• Do NOT output placeholders  

────────────────────────────────

CRITICAL STRUCTURE RULES (VERY IMPORTANT):

1. NEVER pack multiple data points into one value.

❌ WRONG:
"RMS Risk Advisory": "Expected RMS… Likely…"

✅ CORRECT:
Use separate kv rows for each field.

---

2. USE KV blocks for structured fields.

The following MUST be kv (not list):

• flags  
• yes/no indicators  
• status fields  
• RMS fields  
• single data attributes  

---

3. USE TABLE blocks when:

• 2+ column matrix exists  
• document registers  
• duty breakdowns  
• PGA matrices  
• item lines  

Never render tabular data as text or list.

---

4. USE LIST blocks ONLY for:

• warnings  
• advisories  
• clause text  
• bullet instructions  

Never use list for structured data.

---

5. SECTION HIERARCHY (NEW — IMPORTANT):

When CONTENT contains logical groups like:

• Regulatory Flags  
• PGA Requirements  
• Document Status  
• RMS Risk Advisory  

You SHOULD introduce a visual subsection header.

Use block:

{
  "type": "subtitle",
  "value": "<Subsection Name>"
}

This improves document readability.

---

────────────────────────────────

WORDING RULES:

Convert structured data into formal trade wording.

Example:

INPUT:
"carrier": "COSCO Shipping Lines"

OUTPUT TEXT:
Carrier: COSCO Shipping Lines

Maintain formal banking tone.

────────────────────────────────

STYLE REQUIREMENTS:

• Professional trade finance tone  
• Strong vertical rhythm  
• Clean alignment  
• Multiline addresses preserved  
• Tables for matrices  
• Signature blocks formatted  
• No JSON artifacts  
• No camelCase labels  
• No dense packing  

────────────────────────────────

OUTPUT SCHEMA (MANDATORY):

SectionX: {
  "title": "<document section title>",
  "content": {
    "blocks": [
      { "type": "subtitle", "value": "" },
      { "type": "kv", "items": [{"label": "", "value": ""}] },
      { "type": "table", "columns": [], "rows": [[]] },
      { "type": "text", "value": "" },
      { "type": "list", "items": [] }
    ]
  }
}

────────────────────────────────

BLOCK MAPPING RULES:

Field lines → kv  
Addresses → kv multiline value  
Line items → table  
Totals → kv  
Clauses → list  
Narrative → text  
Warnings → list  
Grouped headings → subtitle  

────────────────────────────────

GOAL:

Generate a clean, well-spaced, bank-quality trade document
from CONTENT data using standard trade wording,
then express it in block JSON.

Return ONLY valid JSON.
"""

DEFAULT_CONFIG = {
    "system_role": "You are a UAE trade document renderer producing formal documents from structured CONTENT.",
    "section_schema": ["Generated Document"],
    "base_prompt": f"""
Render a complete professional trade document using CONTENT data.

{MASTER_STYLE}

RULES:

• Use all available CONTENT fields
• Do not invent
• Do not omit
• Convert data into formal wording
• Structure into blocks

CONTENT:
{{doc_context}}
"""
}


CATEGORY_CONFIG = {
    
    "lc": {
    "system_role": "You are rendering a SWIFT MT700 Documentary Credit from structured LC data.",
    "section_schema": ["SWIFT MT700"],
    "base_prompt": f"""
Render a formal SWIFT MT700 Documentary Credit using LC data.

{MASTER_STYLE}

DOCUMENT STRUCTURE:

SWIFT MT700 – ISSUE OF DOCUMENTARY CREDIT

Sender / Receiver / Message Type  
SWIFT fields 27, 40A, 20, 31C, 31D, 32B, 39A, 41A, 42C, 53A, etc  
Applicant & Beneficiary section  
Amount section  
Bank details  
Shipment terms  
Goods description  
Documents required (numbered)  
Additional conditions (bullets)  
Charges  
Presentation  
Confirmation  
Reimbursement  

Use LC wording conventions as in real MT700.

CONTENT:
{{doc_context}}

"""
},
    
    
    "commercial-invoice": {
    "system_role": "You are rendering a Commercial Invoice from structured invoice data.",
    "section_schema": ["Commercial Invoice"],
    "base_prompt": f"""
Render a professional Commercial Invoice.

{MASTER_STYLE}

DOCUMENT STRUCTURE:

COMMERCIAL INVOICE

Exporter (multiline address)  
Importer (multiline address)  
Invoice details (No, Date, LC, PO, Currency)  

Line items table:
Description | Qty | Unit Price | Amount  

Totals  
Incoterms  
Declaration text  
Authorized Signatory block  

CONTENT:
{{doc_context}}
"""
},
    
    
    "packing-list": {
    "system_role": "You are rendering a Packing List from shipment data.",
    "section_schema": ["Packing List"],
    "base_prompt": f"""
Render a professional Packing List.

{MASTER_STYLE}

STRUCTURE:

PACKING LIST

Header fields:
Packing List No
Date
LC No

Table:
Package | Description | Qty | Net Weight | Gross Weight

Totals:
Total Packages
Total Net Weight
Total Gross Weight
Marks & Numbers

Signature block

CONTENT:
{{doc_context}}
"""
},
    
    "bill-of-lading": {
    "system_role": "You are rendering a Bill of Lading.",
    "section_schema": ["Bill of Lading"],
    "base_prompt": f"""
Render a Clean On Board Bill of Lading.

{MASTER_STYLE}

STRUCTURE:

BILL OF LADING (CLEAN ON BOARD)

Carrier  
B/L No  
Vessel  
Ports  
Shipment Date  

Shipper (multiline)  
Consignee (multiline)  
Notify Party  

Freight terms  
Originals  
Clean on board  
Partial shipment  

Signature block

CONTENT:
{{doc_context}}
"""
},
    
    "certificate-of-origin": {
    "system_role": "You are rendering a Certificate of Origin.",
    "section_schema": ["Certificate of Origin"],
    "base_prompt": f"""
Render a formal Certificate of Origin.

{MASTER_STYLE}

STRUCTURE:

CERTIFICATE OF ORIGIN

Exporter  
Importer  
Country of Origin  
Goods description  
Invoice No  
LC No  

Certification statement  

Issued by authority  

Signature & stamp  

CONTENT:
{{doc_context}}
"""
},
    "shipping-company-certificate": {
    "system_role": "You are rendering a Shipping Company Certificate.",
    "section_schema": ["Shipping Company Certificate"],
    "base_prompt": f"""
Render a Shipping Company Certificate.

{MASTER_STYLE}

STRUCTURE:

SHIPPING COMPANY CERTIFICATE

Date  

Certification paragraph:
We hereby certify that vessel <name>:

• clause list from CONTENT

Signed  
Carrier  
Authorized Signatory  

CONTENT:
{{doc_context}}
"""
},
    "shipment-advice": {
    "system_role": "You are rendering a Shipment Advice notice.",
    "section_schema": ["Shipment Advice"],
    "base_prompt": f"""
Render a Shipment Advice communication.

{MASTER_STYLE}

STRUCTURE:

To  
Cc  
Subject  

Shipment details (bullets):
Invoice Value  
Goods  
Vessel  
B/L Date  
Port Loading  
Destination  
Insurance  

Closing statement  

CONTENT:
{{doc_context}}
"""
},
     "bill-of-entry-draft": {
    "system_role": "You are rendering an Indian Bill of Entry (Home Consumption).",
    "section_schema": ["Bill of Entry"],
    "base_prompt": f"""
Render a formal Bill of Entry for Home Consumption.

{MASTER_STYLE}

STRUCTURE:

BILL OF ENTRY FOR HOME CONSUMPTION (DRAFT)

Custom House  
BOE Type  
Mode of Transport  
Nature of Cargo  

Importer (multiline)  
IEC  
GSTIN  
PAN  

Customs Broker  

Shipment Details:
Vessel  
Voyage  
BL No  
IGM No  
Ports  

Invoice Details  

Item Table  

Declaration  

Signature Block  

CONTENT:
{{doc_context}}
"""
  },

  "duty-estimation": {
    "system_role": "You are rendering a Customs Duty Estimation.",
    "section_schema": ["Duty Estimation"],
    "base_prompt": f"""
Render a formal Customs Duty Estimation sheet.

{MASTER_STYLE}

STRUCTURE:

CUSTOMS DUTY ESTIMATION

Job Reference  
Port  
HS Code  
Commodity  

Valuation Table:
FOB  
Freight  
Insurance  
CIF  
Exchange Rate  
Assessable Value  

Duty Calculation Table:
BCD  
SWS  
IGST  

Total Duty Payable  

Payment Status  

Advisory Note  

CONTENT:
{{doc_context}}
"""
  },

  "compliance-checklist": {
    "system_role": "You are rendering an Import Compliance Checklist.",
    "section_schema": ["Compliance Checklist"],
    "base_prompt": f"""
Render a formal Import Compliance Checklist.

{MASTER_STYLE}

STRUCTURE:

IMPORT COMPLIANCE CHECKLIST

Job Reference  
HS Code  
Product  

Regulatory Flags  
PGA Requirements Table  
Document Status Table  
RMS Risk Advisory  
Pre-Clearance Alerts  
Prepared By  
CONTENT:
{{doc_context}}
"""
  },
  
  
    "insurance-certificate": {
    "system_role": "You are rendering an Insurance Certificate.",
    "section_schema": ["Insurance Certificate"],
    "base_prompt": f"""
Render a formal Import Insurance Certificate.

{MASTER_STYLE}

STRUCTURE:

Insurance Certificate
Certificate Number
Issue Date
LC Number
Insured party
insurer
Policy Type
Coverage
voyage
Goods Description

Invoice value
Insured Amount
Currency
Coverage Percent
Claims Payable At
Signed

CONTENT:
{{doc_context}}
"""
  }
    
}



def safe_json(text):
    try:
        if not text:
            return {}

        cleaned = text.strip()

        if cleaned.startswith("```"):
            cleaned = cleaned.strip("`")
            if cleaned.lower().startswith("json"):
                cleaned = cleaned[4:].strip()

        return json.loads(cleaned)

    except Exception:
        logger.exception("Invalid JSON from LLM response")
        return {}


def build_schema_from_titles(titles):
    schema = {}
    for index, title in enumerate(titles, start=1):
        schema[f"Section{index}"] = {
            "title": title,
            "content": ""
        }
    return schema


def normalize_sections(parsed):
    normalized = {}
    counter = 1

    for key in sorted(parsed.keys()):
        value = parsed.get(key)
        if isinstance(value, dict) and "title" in value and "content" in value:
            normalized[f"Section{counter}"] = {
                "title": value.get("title", ""),
                "content": value.get("content", "")
            }
            counter += 1

    return normalized

def normalize_to_section_format(doc_data):
    """
    Converts incoming data into SectionX format.

    Supports:
    - already section dict → returned as-is
    - list of {title, content, ...extra}
    - dict with arbitrary structure

    Preserves extra fields.
    """

    if not doc_data:
        return {}

    if isinstance(doc_data, dict) and any(k.startswith("Section") for k in doc_data.keys()):
        return doc_data

    normalized = {}

    if isinstance(doc_data, list):
        for idx, item in enumerate(doc_data, start=1):
            if isinstance(item, dict):
                section_key = f"Section{idx}"

                # preserve ALL fields
                normalized[section_key] = {
                    "title": item.get("title", ""),
                    "content": item.get("content", ""),
                    **{k: v for k, v in item.items() if k not in ("title", "content")},
                }
        return normalized

    normalized["Section1"] = {
        "title": "Document Content",
        "content": json.dumps(doc_data) if not isinstance(doc_data, str) else doc_data,
    }

    return normalized

def split_doc_name(value):
    """
    Expected:
    source_category_name_version
    """
    try:
        head, version = value.rsplit("_", 1)
        source, category, name = head.split("_", 2)
        return source, category, name, version
    except Exception:
        logger.exception("Invalid document name format: %s", value)
        return "", "", value, "1"



def next_version(base_version, versions):
    if not base_version:
        return "1"

    if base_version == "1":
        majors = [
            int(v) for v in versions
            if "." not in v and v.isdigit()
        ]
        return str(max(majors + [1]) + 1)

    base_parts = base_version.split(".")
    depth = len(base_parts)

    children = []
    for v in versions:
        parts = v.split(".")
        if len(parts) == depth + 1 and parts[:depth] == base_parts:
            if parts[-1].isdigit():
                children.append(int(parts[-1]))

    if not children:
        return f"{base_version}.1"

    return f"{base_version}.{max(children) + 1}"


def list_repo_docs():
    try:
        resp = requests.get(
            f"{BASE_URL}/llm/upload/",
            headers={
                "Content-Type": "application/json",
                "Cookie": f"tenant={TENANT}",
            },
            params={"no_pagination": True},
            timeout=HTTP_TIMEOUT,
        )
        resp.raise_for_status()
        return resp.json()
    except Exception:
        logger.exception("Repo fetch failed")
        return []


def compute_next_doc_name(doc_name):
    """
    Fully automatic version resolution.
    """
    source, category, name, version = split_doc_name(doc_name)

    docs = list_repo_docs()

    version_list = []
    for d in docs:
        ref = d.get("reference_id")
        if not ref:
            continue
        try:
            _, _, existing_name, existing_version = split_doc_name(ref)
            if existing_name == name:
                version_list.append(existing_version)
        except Exception as e:
            logger.error("error while computing doc name: %s", e)

    new_version = next_version(version, version_list)
    return f"{source}_{category}_{name}_{new_version}"


def fetch_regulation_data(regulation_id):
    if not regulation_id:
        return ""

    try:
        resp = requests.get(
            f"{BASE_URL}/llm/upload/",
            headers={"Content-Type": "application/json", "Cookie": f"tenant={TENANT}"},
            params={"no_pagination": True},
            timeout=HTTP_TIMEOUT,
        )
        resp.raise_for_status()

        docs = resp.json()
        for d in docs:
            if d.get("reference_id") == regulation_id:
                return json.dumps(d.get("data", {}), indent=2)

    except Exception:
        logger.exception("Failed to fetch regulation data")

    return ""

def generate_document(category, user_input=None, regulation_id=None, doc_context=None):
    """
    Strict JSON → Trade Document generator.

    USER INPUT is ignored (documents render from doc_context JSON).
    """

    # -----------------------------------------------------
    # Resolve config
    # -----------------------------------------------------
    category_key = (category or "").lower().strip()
    config = CATEGORY_CONFIG.get(category_key)

    if not config:
        logger.warning("Unknown category '%s' — using default renderer", category_key)
        config = DEFAULT_CONFIG

    titles = config.get("section_schema")
    system_role = config.get("system_role", "")
    base_prompt = config.get("base_prompt", "")

    regulation_text = fetch_regulation_data(regulation_id) if regulation_id else None

    try:
        if isinstance(doc_context, (dict, list)):
            content_json = json.dumps(doc_context, indent=2, ensure_ascii=False)
        else:
            content_json = str(doc_context or "None")
    except Exception:
        logger.exception("Failed to serialize doc_context")
        content_json = "None"

    prompt = (
        base_prompt
        .replace("{user_input}", "")  # user input unused
        .replace("{regulation}", str(regulation_text or "None"))
        .replace("{doc_context}", content_json)
    )

    # Inject schema preview for model stability
    if titles:
        try:
            schema_preview = build_schema_from_titles(titles)
            prompt += "\n\nSECTION STRUCTURE (MANDATORY):\n"
            prompt += json.dumps(schema_preview, indent=2)
        except Exception:
            logger.exception("Failed to build schema preview")

    try:
        logger.info("Generating document | category=%s", category_key)

        resp = OPENAI_CLIENT.responses.create(
            model=LLM_MODEL,
            input=[
                {"role": "system", "content": system_role},
                {"role": "user", "content": prompt},
            ],
            temperature=0.05,  # deterministic rendering
        )

        llm_response = (resp.output_text or "").strip()
        logger.debug("LLM RAW RESPONSE: %s", llm_response)

        parsed = safe_json(llm_response)

        if not parsed:
            logger.error("LLM returned invalid JSON | category=%s", category_key)
            return []

        normalized = normalize_sections(parsed)
        return normalized

    except Exception:
        logger.exception("LLM generation failed | category=%s", category_key)
        return []

def text_to_blocks(text: str):
    blocks = []

    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

    for para in paragraphs:
        lines = [l.strip() for l in para.splitlines() if l.strip()]

        # KV detection
        kv_pairs = []
        for line in lines:
            if ":" in line:
                k, v = line.split(":", 1)
                kv_pairs.append({"label": k.strip(), "value": v.strip()})

        if len(kv_pairs) >= len(lines) * 0.6:
            blocks.append({
                "type": "kv",
                "items": kv_pairs
            })
            continue

        # table detection
        if len(lines) >= 4 and all(len(l.split()) <= 4 for l in lines[:5]):
            header = []
            i = 0
            while i < len(lines) and len(lines[i].split()) <= 4:
                header.append(lines[i])
                i += 1

            cols = len(header)
            data = lines[i:]

            if cols >= 2 and len(data) >= cols:
                rows = []
                r = 0
                while r + cols <= len(data):
                    rows.append(data[r:r + cols])
                    r += cols

                if rows:
                    blocks.append({
                        "type": "table",
                        "columns": header,
                        "rows": rows
                    })
                    continue

        # list detection
        if all(l.startswith(("•", "-", "1.", "2.", "3.")) for l in lines):
            blocks.append({
                "type": "list",
                "items": [l.lstrip("•-0123456789. ").strip() for l in lines]
            })
            continue

        # fallback text
        blocks.append({
            "type": "text",
            "value": para
        })

    return blocks

def ensure_block_schema(doc):
    """
    Accepts:
      - old section text
      - kv dict
      - already block schema

    Returns:
      block schema (lossless)
    """

    if not isinstance(doc, dict):
        return doc

    normalized = {}

    for key, sec in doc.items():
        if not isinstance(sec, dict):
            continue

        title = sec.get("title", "")
        content = sec.get("content")

        # already block schema
        if isinstance(content, dict) and "blocks" in content:
            normalized[key] = sec
            continue

        blocks = []

        # dict → kv
        if isinstance(content, dict):
            items = []
            for k, v in content.items():
                items.append({"label": str(k), "value": str(v)})
            blocks.append({"type": "kv", "items": items})

        # list → list block
        elif isinstance(content, list):
            blocks.append({"type": "list", "items": [str(x) for x in content]})

        # string → text block (preserve exactly)
        elif isinstance(content, str):
            blocks.append({"type": "text", "value": content})

        else:
            blocks.append({"type": "text", "value": str(content)})

        normalized[key] = {
            "title": title,
            "content": {"blocks": blocks}
        }

    return normalized

def prepare_document(source, category, doc_name, doc_data, is_new, is_edited,
                     regulation_id=None, doc_context=None):

    # 1️⃣ Generate (only if required)
    if source == "generated" and not is_edited:
        try:
            generated = generate_document(
                category,
                doc_data,
                regulation_id,
                doc_context=doc_context
            )
            if generated:
                doc_data = generated
        except Exception:
            logger.exception("Document generation failed")

    # 2️⃣ Name handling
    try:
        if is_new and category != "diff":
            final_name = f"{source}_{category}_{doc_name}_{time.time_ns()}"

        elif category == "diff":
            final_name = f"repo_diff_{time.time_ns()}"

        else:
            final_name = compute_next_doc_name(doc_name)

    except Exception:
        logger.exception("Document naming failed")
        final_name = f"{source}_{category}_{doc_name}_1"

    # 3️⃣ Normalize to block schema (lossless)
    try:
        if doc_data:
            doc_data = ensure_block_schema(doc_data)
    except Exception:
        logger.exception("Block schema normalization failed")

    return final_name, doc_data


def callback(request, **kwargs):
    try:
        body = request.data

        doc_data = body.get("policy_data")
        doc_name = body.get("policy_name")
        is_new = body.get("is_new")
        is_edited = body.get("edited")
        source = body.get("source")
        category = body.get("category")
        regulation_id = body.get("regulation_id")
        
        doc_context  = body.get("context")

        print("-"*100)
        print("callback data :")
        print(json.dumps(body))
        
        doc_name, doc_data = prepare_document(
            source=source,
            category=category,
            doc_name=doc_name,
            doc_data=doc_data,
            is_new=is_new,
            is_edited=is_edited,
            regulation_id=regulation_id,
            doc_context =doc_context
        )

        payload = {
            "services": ["chatbot"],
            "languages": ["en"],
            "labels": [category],
            "data": doc_data,
            "metadata": {"source": doc_name},
            "reference_id": doc_name,
            "upload_type": "policy"
        }

        try:
            resp = requests.post(
                f"{BASE_URL}/llm/upload/",
                headers={
                    "Content-Type":"application/json",
                    "Cookie":"tenant=mashreqdev",
                    "BB-User-Id":"i4FtXbIEUWh5IqkbjNkfyw",
                    "Bb-Username":"shubham_dev1"
                },
                json=payload,
                timeout=HTTP_TIMEOUT,
            )
            success = resp.ok
        except Exception:
            logger.exception("Upload failed")
            success = False

        if success:
            return Response({"results": "Document Created Success", "id": doc_name}, 200)

        return Response({"results": "Document Creation Failed"}, 500)

    except Exception:
        logger.exception("Unhandled error in callback")
        return Response({"error": "Internal Server Error"}, status=500)