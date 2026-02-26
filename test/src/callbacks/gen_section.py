from typing import List, Dict, Any
import sys
 
PATH = "client_metadata/policydemo/src/packages"
if PATH not in sys.path:
    sys.path.append(PATH)
 
import openai
from openai import OpenAI
import logging
from rest_framework.response import Response
import requests
logger = logging.getLogger(__name__)
from metadata.client import get_journey_conf

api_key  = get_journey_conf("policydemo","OPENAPI_KEY")
client = openai.OpenAI(api_key=api_key)

def extract_seed_text(section: Dict[str, Any]) -> str:
    """
    Prefer description, fallback to content.
    """
    return (
        section.get("description")
        or section.get("content")
        or ""
    ).strip()


def format_reference_json(reference: Dict[str, Any]) -> str:
    lines = []
    logger.info(f"reference: {reference}")
    try:
        for section_key, value in reference.items():
            lines.append(f"{section_key}: {value.get('title', '')}")
            lines.append(value.get("content", ""))
            lines.append("")
        return "\n".join(lines).strip()
    except Exception as e:
        logger.error(f"data in line merge : {reference}")


def generate_section_content(
    title: str,
    seed_text: str,
    existing_policy: Dict[str, Any],
    regulation: Dict[str, Any],
) -> str:

    policy_context = format_reference_json(existing_policy)
    regulation_context = format_reference_json(regulation)

    prompt = f"""
Generate formal, regulator-ready policy content.

Section Title:
{title}

Section Description:
{seed_text}

Guidelines:
- Professional banking policy tone
- Clear structured paragraphs
- Regulatory-aligned language
- No bullets unless essential
- No mention of AI
- No mention of title in the generated content the generated content should only be a string without the title of the section injected anywhere.

Existing Policy Context:
{policy_context}

Regulatory Context:
{regulation_context}

Return ONLY the final section content.
"""
    print(prompt)
    response = client.responses.create(
        model="gpt-4.1",
        input=[
            {
                "role": "system",
                "content": "You are a senior banking credit risk and compliance expert."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
    )
    
    logger.info(f"LLm Response: {response}")
    return response.output_text.strip()

def enrich_policy_json(
    data: List[Dict[str, Any]],
    existing_policy: Dict[str, Any],
    regulation: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """
    Modifies the input JSON in-place by adding 'content'
    to every section.
    """
    
    logger.info(f"inside entich policy data:{data}")
    for section_obj in data:
        logger.info(section_obj)
        for _, section in section_obj.items():
            logger.info(f"section: {section}")
            title = section.get("title", "")
            seed_text = extract_seed_text(section)
            logger.info(f"Generating content for: {title}")
            generated_content = generate_section_content(
                title=title,
                seed_text=seed_text,
                existing_policy=existing_policy,
                regulation=regulation,
            )
            logger.info(f"content for {title}: {generated_content}")
            section["content"] = generated_content
    return data


def callback(request, **kwargs):
    try:
        data =  request.data

        input_data  = data.get("policy_data")
        section_data_new  = data.get("section_data_new")
        section_data_old  = data.get("section_data_old")

        policy_data_formatted = [
            {f"section{i}": sec}
            for i, sec in enumerate(input_data, start=1)
        ]

        section_number = next(
            (i for i, sec in enumerate(input_data, start=1)
            if sec.get("content") == section_data_old.get("content")),
            None
        )

        section_data_new_formatted = {
            f"section{section_number}": section_data_new
        }

        enriched_json = enrich_policy_json(
            data=[section_data_new_formatted],
            existing_policy=policy_data_formatted,
            regulation={}
        )

        policy_input_data = enriched_json

        print(f"policy_input_data: {policy_input_data}")

        result={}
        for d in  policy_input_data:
            for  key, val in d.items():
                result = val



        return Response({"results":result},200)

        
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)



# data ={
    
    
#     "policy_data": [
#     {
#       "title": "test",
#       "content": "This section establishes the framework for ensuring that all relevant activities are conducted in accordance with applicable laws, regulations, and internal standards. All processes must be designed to promote transparency, accountability, and sound risk management practices. Employees are required to adhere strictly to established procedures and to report any deviations or concerns through appropriate channels. Management is responsible for maintaining effective oversight and for implementing controls that support ongoing compliance and risk mitigation. Regular reviews and updates will be conducted to ensure alignment with evolving regulatory requirements and industry best practices.",
#       "description": "test"
#     },
#     {
#       "title": "test 1",
#       "content": "This section establishes the foundational principles and requirements for the effective management and oversight of credit risk within the institution. All credit exposures must be assessed, approved, monitored, and reported in accordance with applicable regulatory standards and internal risk appetite. The institution is committed to maintaining prudent lending practices, ensuring that all credit decisions are supported by robust due diligence, comprehensive risk assessment, and appropriate documentation. Senior management is responsible for implementing controls that ensure ongoing compliance with relevant laws, regulations, and supervisory expectations. Periodic reviews and independent audits shall be conducted to evaluate the effectiveness of credit risk management processes and to identify areas for continuous improvement. The institution will promptly address any deficiencies identified and take corrective actions to uphold the integrity and soundness of its credit portfolio.",
#       "description": "test 1"
#     }
#   ],
#     "section_data_new":{
#       "title": "test 3",
#       "content": "This sectuydsg augdusad ougsa dgsau ydgggggggggggggggggggggggggggg All credit ence with applicable regulatory standards and internal risk appetite. The institution is committed to maintaining prudent lending practices, ensuring that all credit decisions are supported by robust due diligence, comprehensive risk assessment, and appropriate documentation. Senior management is responsible for implementing controls that ensure ongoing compliance with relevant laws, regulations, and supervisory expectations. Periodic reviews and independent audits shall be conducted to evaluate the effectiveness of credit risk management processes and to identify areas for continuous improvement. The institution will promptly address any deficiencies identified and take corrective actions to uphold the integrity and soundness of its credit portfolio.",
#       "description": "test 1"
#     },
#     "section_data_old":{
#       "title": "test 1",
#       "content": "This section establishes the foundational principles and requirements for the effective management and oversight of credit risk within the institution. All credit exposures must be assessed, approved, monitored, and reported in accordance with applicable regulatory standards and internal risk appetite. The institution is committed to maintaining prudent lending practices, ensuring that all credit decisions are supported by robust due diligence, comprehensive risk assessment, and appropriate documentation. Senior management is responsible for implementing controls that ensure ongoing compliance with relevant laws, regulations, and supervisory expectations. Periodic reviews and independent audits shall be conducted to evaluate the effectiveness of credit risk management processes and to identify areas for continuous improvement. The institution will promptly address any deficiencies identified and take corrective actions to uphold the integrity and soundness of its credit portfolio.",
#       "description": "test 1"
#     }
# }