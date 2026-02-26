# agent
from core.utils import agent
import logging

import json
from openai import OpenAI

from metadata.client import get_journey_conf

logger = logging.getLogger(__name__)


class Agent(agent.BaseAgent):
    async def __call__(self, *args, **kwargs):
        def analyze_lc_workability(lc_details: dict):
            """
            Performs LC feasibility and risk analysis from an exporter perspective.

            Args:
                lc_details (dict): LC terms and conditions.

            Returns:
                list: List of assessment statements (risk flags or confirmations).
            """

            client = OpenAI(api_key=get_journey_conf("mashreqdev", "OPENAPI_KEY"))

            prompt = f"""
    # ROLE
    You are a Senior Trade Finance Risk Advisor specializing in:
    - Exporter LC advisory
    - UCP 600
    - Practical shipment feasibility
    - Banking risk assessment
    - International trade execution risk

    # OBJECTIVE
    Analyze the Letter of Credit (LC) from the exporter's perspective.

    Determine whether the LC terms are workable and identify practical risks.

    # CHECK THE FOLLOWING

    1) Shipment schedule feasibility
    2) Document requirements practicality
    3) Payment terms and payment risk
    4) Issuing bank risk
    5) Country risk
    6) Currency risk
    7) Operational feasibility
    8) Hidden cost exposure
    9) Compliance burden
    10) Any unusual or risky clauses

    # ANALYSIS GUIDELINES

    • Think like an exporter about to accept this LC.
    • Identify tight deadlines.
    • Identify uncommon or difficult documents.
    • Identify risky reimbursement structures.
    • Flag high compliance burden.
    • Flag weak issuing bank.
    • Flag political or country instability risks.
    • Highlight positive aspects as well.

    # OUTPUT FORMAT (CRITICAL)

    Return ONLY a Python list of short assessment strings.

    Use symbols in the beginning of each string:

    ⚠️  = Risk / Concern
    ✅  = Acceptable / Low Risk

    Example:

    [
        "⚠️ Tight shipment schedule",
        "⚠️ Requires certificate you do not usually provide",
        "✅ Payment bank is acceptable"
    ]

    STRICT RULES:
    - No explanations
    - No headings
    - No numbering
    - No extra text
    - No markdown
    - Return only a valid Python list
    - If no risks exist, return: []

    # LC TERMS DATA
    {json.dumps(lc_details, indent=2)}

    Perform exporter workability assessment now.
    """

            response = client.responses.create(
                model="gpt-4.1", input=prompt, temperature=0
            )

            output_text = response.output_text

            try:
                analysis = json.loads(output_text)
            except json.JSONDecodeError:
                raise ValueError("Model did not return valid Python list format.")

            return analysis

        profile = self.slots.get("slot_profile", {})
        lc_number = self.slots.get("slot_lc_number")

        lc_data = profile.get("lc_details", {}).get(lc_number)

        discrepancies = analyze_lc_workability(
            lc_details=lc_data,
        )

        self.slots["slot_compliance"] = "\n".join(discrepancies)