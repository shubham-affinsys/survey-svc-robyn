#wrapper
from core.utils import wrappers
import logging
import requests
logger = logging.getLogger(__name__)
import httpx
import asyncio
class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):

        slot_doc_gen = self.slots.get("slot_doc_gen")
        logger.info(f"SLOT DOC GEN: {slot_doc_gen}")

        headers = {
            "Content-Type": "application/json",
            "Cookie":"tenant=mashreqdev"
        }

        try:
            url = "https://portal.dev.bankbuddy.me/bot/callback/mashreqdev/download_policy/"

            # normalize to list
            items = slot_doc_gen if isinstance(slot_doc_gen, list) else [slot_doc_gen]

            async with httpx.AsyncClient(timeout=60) as client:
                tasks = [
                    client.get(url, params={"reference_id": item.get("id")}, headers=headers)
                    for item in items
                    if item and item.get("id")
                ]
                responses = await asyncio.gather(*tasks, return_exceptions=True)

            results = [
                (r.json().get("url") if not isinstance(r, Exception) and r.status_code == 200 else None)
                for r in responses
            ]

            logger.info(f"RESULTS LINKS: {results}")
            self.slots["slot_doc_gen_url"] = results if len(results) > 1 else (results[0] if results else None)

            if len(results) > 1:
                logger.info(f"GENRETED DOC LENGTH: {len(results)}")
                self.slots["slot_commercial_invoice_url"] = results[0]
                self.slots["slot_packing_list_url"] = results[1]
                self.slots["slot_bill_of_lading_url"] = results[2]
                self.slots["slot_certificate_of_origin_url"] = results[3]
                self.slots["slot_insurance_certificate_url"] = results[4]

        except Exception as e:
            logger.info("---DOWNLOAD POLICY API FAILED---")
            logger.error(str(e))
            self.slots["slot_doc_gen_url"] = None