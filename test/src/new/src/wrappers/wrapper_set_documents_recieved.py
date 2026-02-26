from core.utils import wrappers
import logging

# Set up logger
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        try:
            # Retrieve slot values
            slot_lc_number = self.slots.get("slot_lc_number")
            slot_profile = self.slots.get("slot_profile")
            slot_docs_missing = "false"
            slot_missing_docs = ""
            docs_missing = False
            
            # Ensure slot_lc_number and slot_profile are available
            if not slot_lc_number or not slot_profile:
                logger.error("Missing required slots: slot_lc_number or slot_profile")
                return
            
            # Fetch LC data from slot_profile using slot_lc_number
            data = slot_profile.get("lc_details",{}).get(slot_lc_number, {})
            lc_data = data.get("lc_data", {})

            if not lc_data or not data:
                logger.error(f"LC details not found for LC number: {slot_lc_number}")
                return
            
            # Fetch the list of required documents (with all metadata)
            documents_required = lc_data.get("documents_required", [])
            
            # Fetch the list of present documents (document types as keys)
            documents_present = list(data.get("documents_present", {}).keys())
            
            # Log the documents for debugging purposes
            logger.debug(f"Documents required: {documents_required}")
            logger.debug(f"Documents present: {documents_present}")
            
            # Initialize the list to store document status
            document_status_list = []
            missing_docs_list = []
            
            # Add received documents to the list with the ✅ emoji
            for doc in documents_required:
                doc_type = doc["type"]
                
                if doc_type not in documents_present:

                    document_status_list.append(f"⚠️ {doc_type} Missing")
                    missing_docs_list.append(doc_type)

                    if docs_missing == False:
                        slot_docs_missing = "true"

                else:        
                    document_status_list.append(f"✅ {doc_type}")
            
            # Combine the list into a single string for slot_document_received
            slot_document_received = "\n".join(document_status_list)
            slot_missing_docs = "\n".join(missing_docs_list)
            
            # Log the final document status
            logger.info(f"Document received status:\n{slot_document_received}")


            
            # Update the slot with the formatted document received message
            self.slots["slot_document_received"] = slot_document_received
            self.slots["slot_missing_docs"] = slot_missing_docs
            self.slots["slot_docs_missing"] = slot_docs_missing

        except Exception as e:
            logger.error(f"Error in processing LC details: {e}")