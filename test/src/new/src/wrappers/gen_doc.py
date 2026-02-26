#wrapper
import requests
from core.utils import wrappers
import logging
import httpx
import asyncio

logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.debug("INSIDE doc generation")

    user_choice = self.slots.get("slot_lc_export_user_choice")

    logger.debug(f"user_choice: {user_choice}")

    def build_doc_payload(data, policy_name, category):
        return {
            "policy_data": [],
            "policy_name": policy_name,
            "category": category,
            "regulation_id": "repo_regulation_ucp600_1",
            "context": data,
            "is_new": True,
            "edited": False,
            "source": "generated"
        }

    doc_payload = []

    if user_choice == "download_lc_copy":
        policy_name = "LC Copy"
        policy_data = self.slots.get("slot_lc_copy")
        category = "lc"
        doc_payload = {
            "policy_data" :[],
            "policy_name":policy_name,
            "category" : category,
            "regulation_id" : "repo_regulation_ucp600_1",
            "context": policy_data,
            "is_new": True,
            "edited": False,
            "source": "generated"
        }
        doc_payload = [doc_payload]

    elif user_choice == "auto_generate_draft_documents":
        document_types = [
            "commercial-invoice",
            "packing-list",
            "bill-of-lading",
            "certificate-of-origin",
            "insurance-certificate"
        ]
        for doc in document_types:
            slot_name = doc
            slot_name= slot_name.replace("-", "_")
            data = self.slots.get(f"slot_{slot_name}")
            logger.info(f"auto_generate_draft_documents Data: {data}")
            policy_name = doc.replace("-", " ").title()
            category = doc
            doc_payload.append(build_doc_payload(data, policy_name, category))
    elif user_choice == "generate_shipment_advice":
        policy_name = "Shipment Advice UCP600"
        policy_data = self.slots.get("slot_shipment_advice")
        logger.info(f"slot_shipment_advice_data: {policy_data}")
        category = "shipment-advice-generation"
        doc_payload = {
            "policy_data" :[],
            "policy_name":policy_name,
            "category" : category,
            "regulation_id" : "repo_regulation_ucp600_1",
            "context": policy_data,
            "is_new": True,
            "edited": False,
            "source": "generated"
        }
        doc_payload = [doc_payload]   # list of all docs to be generated
    
    else:
        policy_name = self.slots.get("slot_doc_name")
        policy_data = self.slots.get("slot_doc_data")
        category = self.slots.get("slot_doc_type")
        doc_payload = {
            "policy_data" :[],
            "policy_name":policy_name,
            "category" : category,
            "regulation_id" : "repo_regulation_ucp600_1",
            "context": policy_data,
            "is_new": True,
            "edited": False,
            "source": "generated"
        }
        doc_payload = [doc_payload]

    headers = {
        "Content-Type": "application/json",
        "Cookie":"tenant=mashreqdev"
    }

    logger.debug(f"Doc Payload: {doc_payload}")

    try:
        url = "https://portal.dev.bankbuddy.me/bot/callback/mashreqdev/create_policy/"
        logger.info(f"---CALLING CREATE POLICY API--- {url}")

        async with httpx.AsyncClient(timeout=60) as client:
            tasks = [
                client.post(url, json=payload, headers=headers)
                for payload in doc_payload  # list input
            ]
            responses = await asyncio.gather(*tasks, return_exceptions=True)

        self.slots["slot_doc_gen"] = [
            (r.json() if not isinstance(r, Exception) and r.status_code == 200 else None)
            for r in responses
        ]

    except Exception as e:
        logger.error(f"---FAILED CREATE POLICY API---{url}")
        logger.error(f"create_policy error {str(e)}")
        self.slots["slot_doc_gen"] = None