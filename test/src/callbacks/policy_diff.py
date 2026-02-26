from typing import List, Dict, Any
import sys
import re
PATH = "client_metadata/policydemo/src/packages"
if PATH not in sys.path:
    sys.path.append(PATH)

import json
import openai
# from openai import OpenAI
import logging
from rest_framework.response import Response
import requests

logger = logging.getLogger(__name__)
from metadata.client import get_journey_conf

api_key = get_journey_conf("policydemo", "OPENAPI_KEY")
client = openai.OpenAI(api_key=api_key)


def diff_entire_policies(
        previous_policy: Dict[str, Any],
        new_policy: Dict[str, Any]
) -> Dict[str, Any]:
    prompt = f"""
    You are a senior banking policy, compliance, and operating model expert.

    Task:
    Compare the PREVIOUS POLICY and the NEW POLICY and identify MATERIAL changes
    for EACH section.

    Instructions:
    - Compare section-by-section using section keys
    - Ignore formatting, grammar, or stylistic changes
    - Identify only material policy, regulatory, control, or process changes
    - Do NOT repeat unchanged text
    - Use concise, professional, regulator-ready policy language
    - Do NOT mention AI, comparison methodology, or versions
    - If a section has NO material change, return ALL fields as empty strings or zero

    Counting Rules:
    - Count only materially distinct policy obligations, controls, rules, or requirements
    - Multiple sentences describing the same requirement count as ONE
    - Editorial clarification does NOT count as an addition or removal

    Impact Analysis Rules:
    - Practical impact must focus on operational reality, not policy restatement
    - Stakeholder impact must list only directly impacted departments or functions
    - Do NOT speculate; infer impact only when change clearly implies it

    PREVIOUS POLICY (JSON):
    {json.dumps(previous_policy, indent=2)}

    NEW POLICY (JSON):
    {json.dumps(new_policy, indent=2)}

    Return output STRICTLY in the following JSON format:

    {{
      "section_key": {{
        "title": "Section title",
        "change_summary": "",
        "added_content": "",
        "removed_content": "",
        "number_of_additions": 0,
        "number_of_removals": 0,
        "practical_impact": {{
          "process_changes_required": "",
          "new_controls_or_steps_introduced": "",
          "systems_or_workflows_impacted": ""
        }},
        "stakeholder_impact": {{
          "departments_impacted": ""
        }}
      }}
    }}

    Field Guidance:
    - change_summary: High-level description of what materially changed
    - added_content: New obligations, requirements, thresholds, controls, or rules
    - removed_content: Obligations, controls, or requirements no longer applicable
    - number_of_additions: Integer count of materially new policy elements
    - number_of_removals: Integer count of materially removed policy elements

    Practical Impact:
    - process_changes_required: Any change to SOPs, approvals, reviews, or execution steps
    - new_controls_or_steps_introduced: Additional checks, authorisations, monitoring, or reporting
    - systems_or_workflows_impacted: Core banking, CRM, case management, reporting, or manual workflows impacted

    Stakeholder Impact:
    - departments_impacted: Comma-separated list (e.g., Operations, Compliance, IT, Branch Banking)

    Ensure:
    - All sections present in either version are included
    - Section keys must match input keys exactly
    - Output must be valid JSON only
    """

    try:
        response = client.responses.create(
            model="gpt-4.1",
            input=[
                {
                    "role": "system",
                    "content": "You are an expert in banking policy comparison and regulatory change analysis."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )


        print(f"LLM Response: {response}")

        content = response.output_text
        print(f"llm content :{content}")


        cleaned = re.sub(r"```(?:json)?\s*", "", content)
        cleaned = re.sub(r"\s*```", "", cleaned).strip()

        # Validate JSON
        try:
            json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON content: {e}")

        return  json.loads(cleaned)

    except Exception as e:
      logger.error(f"Error while parsing llm response {e}")
      raise e


def callback(request, **kwargs):
    try:
        reference_id_prev = request.query_params.get("policy_diff_version_1")
        reference_id_curr = request.query_params.get("policy_diff_version_2")

        response = requests.get(url="http://bud-core-llm-svc-svc:6334/llm/upload/", headers=request.headers,
                                params={"no_pagination": True}, timeout=120)
        logger.info(f"LLM API response: {response.text}")
        data = response.json()

        for d in data:
            if d.get("reference_id") == reference_id_prev:
                policy_prev = d
            if d.get("reference_id") == reference_id_curr:
                policy_curr = d

        logger.info(f"Previous Policy: {policy_prev}")
        logger.info(f"Curr Policy:{policy_curr}")

        data = diff_entire_policies(policy_prev, policy_curr)

        logger.info(f"Diff result: {data}")

        result = []
        for sec, val in data.items():
            val["section"] = sec
            result.append(val)
        # result = [
        #     d for d in result
        #     if any(d.get(changes) for changes in ("added_content", "change_summary", "removed_content"))
        # ]
        logger.info(f"Final Diff data: {result}")

        return Response(result, 200)

    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)