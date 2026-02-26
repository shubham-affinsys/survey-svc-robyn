#wrapper
from core.utils import wrappers
import logging
import requests

logger = logging.getLogger(__name__)

CREATE_POLICY_URL = "https://portal.dev.bankbuddy.me/bot/callback/mashreqdev/create_policy/"
DOWNLOAD_POLICY_URL = "https://portal.dev.bankbuddy.me/bot/callback/mashreqdev/download_policy/"

DOC_TYPE_MAPPING = {
    "Commercial Invoice": "commercial_invoice",
    "Packing List": "packing_list",
    "Bill of Lading": "bill_of_lading",
    "Certificate of Origin": "certificate_of_origin",
    "Shipping Company Certificate": "shipping_company_certificate",
    "Shipment Advice": "shipment_advice",
    "LC": "lc",
    "SOP": "sop",
    "User Manual": "usermanual",
    "Regulation": "regulation",
    "Shipment Advice Generation": "shipment_advice_generation"
}

class Wrapper(wrappers.BaseWrapper):

    async def __call__(self, *args, **kwargs):

        logger.info("===== GENERATE CUSTOMS DOCUMENT PACK STARTED =====")

        lc_number = self.slots.get("slot_lc_number")
        profile = self.slots.get("slot_profile", {})

        logger.info(f"LC NUMBER: {lc_number}")

        if not lc_number:
            logger.error("LC number missing")
            self.slots["slot_doc_gen"] = {}
            return

        lc_data = profile.get("lc_details", {}).get(lc_number)

        if not lc_data:
            logger.error("LC data not found in profile")
            self.slots["slot_doc_gen"] = {}
            return

        logger.info(f"Documents found in LC: {list(lc_data.keys())}")

        generated_docs = {}

        for doc_name, doc_content in lc_data.items():

            doc_type = DOC_TYPE_MAPPING.get(doc_name)

            if not doc_type:
                logger.info(f"Skipping unsupported document: {doc_name}")
                continue

            logger.info(f"Generating document: {doc_name}")

            payload = {
                "policy_data": doc_content,
                "policy_name": doc_name,
                "category": doc_type,
                "regulation_id": "repo_regulation_ucp600_1",
                "context": "",
                "is_new": True,
                "edited": False,
                "source": "generated"
            }

            try:
                # STEP 1: Create policy
                create_response = requests.post(
                    CREATE_POLICY_URL,
                    json=payload,
                    timeout=60
                )

                if create_response.status_code != 200:
                    logger.error(f"Create policy failed: {doc_name}")
                    generated_docs[doc_name] = {"error": "Create failed"}
                    continue

                create_json = create_response.json()
                ref_id = create_json.get("id")

                if not ref_id:
                    logger.error(f"No reference ID returned for {doc_name}")
                    generated_docs[doc_name] = {"error": "No reference id"}
                    continue

                # STEP 2: Download policy
                download_response = requests.get(
                    DOWNLOAD_POLICY_URL,
                    params={"reference_id": ref_id},
                    timeout=60
                )

                if download_response.status_code != 200:
                    logger.error(f"Download failed: {doc_name}")
                    generated_docs[doc_name] = {"error": "Download failed"}
                    continue

                download_json = download_response.json()
                file_url = download_json.get("url")

                if not file_url:
                    logger.error(f"No URL returned for {doc_name}")
                    generated_docs[doc_name] = {"error": "No URL returned"}
                    continue

                # SUCCESS
                generated_docs[doc_name] = {
                    "doc_type": doc_type,
                    "reference_id": ref_id,
                    "url": file_url
                }

                logger.info(f"{doc_name} generated successfully")

            except Exception as e:
                logger.error(f"Exception while generating {doc_name}: {str(e)}")
                generated_docs[doc_name] = {"error": str(e)}

        # 🔥 THIS IS THE MOST IMPORTANT LINE
        self.slots["slot_doc_gen"] = generated_docs

        logger.info(f"FINAL slot_doc_gen: {generated_docs}")
        logger.info("===== GENERATE CUSTOMS DOCUMENT PACK COMPLETED =====")

        return