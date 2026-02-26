def run():
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_travel_details_list
    global slot_picsum_clr_conf_rows
    global slot_create_case_id
    global slot_picsum_clr_conf_rows
    slot_picsum_clr_conf_rows = []
    
    slot_picsum_clr_conf_rows += [
        {"name": "Reference Number:", "value": f"{slot_create_case_id}", "bold": "True"},
        {"name": "Service Type:", "value": f"Travel plan Update", "bold": "True"},
    ]
    
    
    
    ORDINAL_NUMBER = lambda n: f"{n}" + "tsnrhtdd"[n % 5 * (n % 100 ^ 15 > 4 > n % 10) :: 4]
    
    
    
    for id, entry in enumerate(slot_travel_details_list):
        slot_picsum_clr_conf_rows.append({"name": f"<h4>{ORDINAL_NUMBER(id+1)} Country</h4>", "value": " ", "bold": "True"})
        entry_picsum = {
                "Traveling Country": entry.get("traveling_country"),
                "Departure Date": entry.get("departure_date"),
                "Return Date": entry.get("return_date"),
                "Contact Number": entry.get("contact_number"),
            }
    
        for k,v in entry_picsum.items():
            slot_picsum_clr_conf_rows.append(
                {
                    "name": k,
                    "value": v,
                    "bold": "True",
                }
            )
    
