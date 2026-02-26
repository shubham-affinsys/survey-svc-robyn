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
            
            # Ensure slot_lc_number and slot_profile are available
            if not slot_lc_number or not slot_profile:
                logger.error("Missing required slots: slot_lc_number or slot_profile")
                return
            
            # Fetch LC data from slot_profile using slot_lc_number
            lc_data = slot_profile.get("lc_details").get(slot_lc_number, {}).get("lc_data", {})
            
            if not lc_data:
                logger.error(f"LC details not found for LC number: {slot_lc_number}")
                return
            
            # Fetch the list of required documents (with all metadata)
            documents_required = lc_data.get("documents_required", [])
            
            # Fetch the list of present documents (document types as keys)
            documents_present = list(lc_data.get("documents_present", {}).keys())
            
            # Log the documents for debugging purposes
            logger.debug(f"Documents required: {documents_required}")
            logger.debug(f"Documents present: {documents_present}")
            
            # Extract document types from the required documents
            required_docs_set = set(doc["type"] for doc in documents_required)
            present_docs_set = set(documents_present)
            
            # Find the missing documents by comparing required vs present
            missing_docs = required_docs_set - present_docs_set
            
            # Determine the status based on missing documents
            if missing_docs:
                status = "⏳ Awaiting Documents"
            elif not missing_docs and required_docs_set == present_docs_set:
                status = "📄 Documents Received"
            else:
                status = "✅ Documents Accepted"
            
            # Log the current status
            logger.info(f"Document status: {status}")
            
            # Simulate Payment Status (can be dynamically checked based on business logic)
            payment_status = "Payment Completed"
            if not missing_docs and payment_status == "Payment Completed":
                status = "💰 Payment Completed"
            
            # Extract additional LC details
            slot_lc_issued_date = lc_data.get("issue_date", "Not Available")
            slot_beneficiary = lc_data.get("beneficiary", {}).get("name", "Not Available")
            slot_lc_amount = f"USD {lc_data.get('amount', 0)}"
            slot_shipment_status = status  # Assuming shipment status aligns with document status
            
            # Log extracted details
            logger.debug(f"LC Issued Date: {slot_lc_issued_date}")
            logger.debug(f"Beneficiary: {slot_beneficiary}")
            logger.debug(f"LC Amount: {slot_lc_amount}")
            logger.debug(f"Shipment Status: {slot_shipment_status}")
            
            # Update slots with the extracted values
            self.slots["slot_lc_issued_date"] = slot_lc_issued_date
            self.slots["slot_beneficiary"] = slot_beneficiary
            self.slots["slot_lc_amount"] = slot_lc_amount
            self.slots["slot_shipment_status"] = slot_shipment_status
        
        except Exception as e:
            logger.error(f"Error in processing LC details: {e}")