#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
    
        lc_number = self.slots.get("slot_lc_number", "")
        profile = self.slots.get("slot_profile", {})

        # Get Bill of Lading
        bl_data = profile.get("lc_details", {}).get(lc_number, {}).get("documents_present", {}).get("Bill of Lading", {})

        if not bl_data:
            self.slots["slot_shipment_status_text"] = "No shipment info found for this LC."
            return

        # Extract shipment info
        vessel_name = bl_data.get("vessel_name", "N/A")
        voyage_number = bl_data.get("voyage_number", "N/A")
        carrier_name = bl_data.get("carrier", {}).get("name", "N/A")
        port_of_loading = bl_data.get("port_of_loading", "N/A")
        port_of_discharge = bl_data.get("port_of_discharge", "N/A")
        shipment_date = bl_data.get("shipment_date", "N/A")
        bl_number = bl_data.get("bl_number", "N/A")
        freight_terms = bl_data.get("freight_terms", "N/A")
        consignee = bl_data.get("consignee", "N/A")
        notify_party = bl_data.get("notify_party", "N/A")
        goods_desc = bl_data.get("goods_description", "N/A")

        # Compose a nice text
        shipment_text = f"""
            Shipment Information:
            - Bill of Lading No: {bl_number}
            - Carrier: {carrier_name}
            - Vessel: {vessel_name} (Voyage {voyage_number})
            - Port of Loading: {port_of_loading}
            - Port of Discharge: {port_of_discharge}
            - Shipment Date: {shipment_date}
            - Freight Terms: {freight_terms}
            - Consignee: {consignee}
            - Notify Party: {notify_party}
            - Goods Description: {goods_desc}
            """

        self.slots["slot_shipment_status_text"] = shipment_text.strip()