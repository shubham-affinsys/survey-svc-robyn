#wrapper
from core.utils import wrappers
import logging

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):

        doc_gen = self.slots.get("slot_doc_gen", {})

        if not doc_gen:
            logger.info("No generated documents to share")
            self.slots["slot_shipment_advice_url"] = ""
            self.slots["slot_shipment_advice_text"] = "Documents shared with freight."
            return

        # Collect URLs of generated documents
        doc_urls = {}
        for doc_name, doc_info in doc_gen.items():
            url = doc_info.get("url") or ""
            doc_urls[doc_name] = url

        self.slots["slot_shipment_advice_url"] = doc_urls

        # Prepare a human-readable summary
        summary_lines = ["Shipment documents ready to share:"]
        for name, url in doc_urls.items():
            if url:
                summary_lines.append(f"- {name}: {url}")
            else:
                summary_lines.append(f"- {name}: Not generated")
        self.slots["slot_shipment_advice_text"] = "\n".join(summary_lines)

        logger.info("Documents ready for sharing with freight forwarder")