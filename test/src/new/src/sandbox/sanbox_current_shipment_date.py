def run():
    global slot_lc_export_current_shipment_date
    global slot_lc_export_current_shipment_date
    profile=self.slots.get("profile")
    lc_number=self.slots.get("slot_lc_number")
    lc_data=profile.get("lc_details").get(lc_number)
    slot_lc_export_current_shipment_date=lc_data.get("shipment").get("latest_shipment_date")
    self.slots["slot_lc_export_current_shipment_date"]=slot_lc_export_current_shipment_date
