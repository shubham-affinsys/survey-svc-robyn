def run():
    global slot_logo
    global slot_picsum_clr_conf_rows
    global slot_service_request_list
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_logo
    def build_rows(logo="", logo_title="", logo_subtitle1="", logo_subtitle2="", status=""):
        return {
            "logo": logo,
            "logo_title": logo_title,
            "logo_subtitle1": logo_subtitle1,
            "logo_subtitle2": logo_subtitle2,
            "status": status,
        }
    
    
    slot_logo = MINIO_URL_INTERNAL + "/files/picsum_assets/srs_letter_icon.png"
    
    slot_picsum_clr_conf_rows = []
    
    for sr in slot_service_request_list:
        slot_picsum_clr_conf_rows.append(
            build_rows(
                logo=slot_logo,
                logo_title=sr.get("title"),
                logo_subtitle1=sr.get("case_id"),
                logo_subtitle2=sr.get("creation_date"),
                status=sr.get("status"),
            )
        )
    # import json
    # slot_picsum_clr_conf_rows = json.dumps(slot_picsum_clr_conf_rows)
    
