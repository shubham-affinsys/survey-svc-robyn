# agent
from core.utils import agent
import logging

import json
from openai import OpenAI
from metadata.client import get_journey_conf

logger = logging.getLogger(__name__)


class Agent(agent.BaseAgent):
    async def __call__(self, *args, **kwargs):
        def examine_lc_compliance(lc_details: dict):
            """
            Performs strict LC compliance examination using OpenAI.

            Args:
                lc_details (dict): LC terms and document data.

            Returns:
                list: List of discrepancy strings.
            """

            client = OpenAI(api_key=get_journey_conf("mashreqdev", "OPENAPI_KEY"))

            prompt = f"""
              # ROLE
              You are a Senior Trade Finance Document Examiner with expertise in:
              - UCP 600
              - ISBP 745
              - International LC compliance standards
              - Documentary credit discrepancy identification
          
              You must perform a strict compliance examination of the presented documents
              against the Letter of Credit (LC) terms.
          
              # OBJECTIVE
              Identify ALL discrepancies between:
          
              1) LC terms and conditions
              2) Documents presented
              3) Internal inconsistencies across documents
              4) Missing mandatory requirements
              5) Timeline violations
              6) Value, currency, or tolerance breaches
              7) Shipment and transport inconsistencies
              8) Document formatting or signature non-compliance
              9) Charges and insurance mismatches
              10) Any condition explicitly stated in the LC but not complied with
          
              # EXAMINATION RULES
          
              • Apply strict compliance principle.
              • Do NOT assume tolerance unless explicitly stated.
              • If something is required but missing → it is a discrepancy.
              • If data conflicts across documents → it is a discrepancy.
              • If a document is presented but not required → ignore unless conflicting.
              • Consider:
                  - LC amount vs Invoice amount
                  - Shipment dates vs Latest shipment date
                  - Presentation period (days after shipment)
                  - Expiry date vs presentation timing
                  - Incoterms and transport obligations
                  - Copies required vs copies presented
                  - Signature requirements
                  - Language requirements
                  - LC number/date mention requirement
                  - Insurance coverage percentage if applicable
                  - Port consistency
                  - Partial shipment / transshipment permissions
                  - Tolerance percentages
                  - Reimbursement conditions
                  - Confirmation requirements
          
              # OUTPUT FORMAT (CRITICAL)
          
              Return ONLY a Python list of discrepancy strings.
          
              Use symbols in the beginning of each string:
          
              ⚠️  = Risk / Concern
              ✅  = Acceptable / Low Risk
          
              Example:
          
              [
                  "️⚠️ Shipment date exceeded LC validity",
                  "⚠️ Invoice amount exceeds LC value",
                  "⚠️ Tight shipment schedule",
                  "⚠️ Requires certificate you do not usually provide",
                  "⚠️ Payment bank is acceptable"
              ]
          
              STRICT RULES:
              - No explanations
              - No headings
              - No numbering
              - No extra text
              - No markdown
              - Return only a valid Python list
              - If no discrepancies exist, return: []
          
              # LC TERMS DATA
              {json.dumps(lc_details, indent=2)}
          
              Perform full compliance examination now.
              """

            response = client.responses.create(
                model="gpt-4.1", input=prompt, temperature=0
            )

            # Extract model output text
            output_text = response.output_text

            try:
                discrepancies = json.loads(output_text)
            except json.JSONDecodeError:
                raise ValueError("Model did not return valid Python list format.")

            return discrepancies

        profile = self.slots.get("slot_profile", {})
        lc_number = self.slots.get("slot_lc_number")

        lc_data = profile.get("lc_details", {}).get(lc_number)

        discrepancies = examine_lc_compliance(lc_details=lc_data)

        self.slots["slot_discrepancies"] = "\n".join(discrepancies)