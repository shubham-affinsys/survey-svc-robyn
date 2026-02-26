def run():
    global interactive_list_subtitle
    global slot_interactive_list_title
    global slot_reason_offer_btn_list
    global slot_ll_customer_type
    global slot_org_type
    type_btn_mapping = {
        "non_stl_organisations": [
            {
                "title": "Immigration Purposes",
                "description": "",
                "payload": "immigration_purposes",
                "type": "payload",
            },
            {
                "title": "Insurance Company",
                "description": "",
                "payload": "insurance_company",
                "type": "payload",
            },
            {"title": "Dewan", "description": "", "payload": "dewan", "type": "payload"},
            {"title": "Court", "description": "", "payload": "court", "type": "payload"},
        ],
        "non_stl_others": [
            {
                "title": "Own Record",
                "payload": "own_record",
                "description": "",
                "type": "payload",
            },
            {
                "title": "Employer Record",
                "payload": "employer_record",
                "description": "",
                "type": "payload",
            },
        ],
        "stl_organisations": [
            {
                "title": "Immigration Purposes",
                "description": "",
                "payload": "immigration_purposes",
                "type": "payload",
            },
            {
                "title": "Insurance Company",
                "description": "",
                "payload": "insurance_company",
                "type": "payload",
            },
            {"title": "Dewan", "description": "", "payload": "dewan", "type": "payload"},
            {"title": "Court", "description": "", "payload": "court", "type": "payload"},
            {
                "title": "Other Organisations",
                "description": "",
                "payload": "other_organisations",
                "type": "payload",
            },
        ],
        "stl_others": [
            {
                "title": "Own Record",
                "payload": "own_record",
                "description": "",
                "type": "payload",
            },
            {
                "title": "Employer Record",
                "payload": "employer_record",
                "description": "",
                "type": "payload",
            },
        ],
        "organisations": [
            {
                "title": "Immigration Purposes",
                "description": "",
                "payload": "immigration_purposes",
                "type": "payload",
            },
            {
                "title": "Insurance Company",
                "description": "",
                "payload": "insurance_company",
                "type": "payload",
            },
            {"title": "Dewan", "description": "", "payload": "dewan", "type": "payload"},
            {"title": "Court", "description": "", "payload": "court", "type": "payload"},
        ],
        "others": [
            {
                "title": "Own Record",
                "payload": "own_record",
                "description": "",
                "type": "payload",
            },
            {
                "title": "Employer Record",
                "payload": "employer_record",
                "description": "",
                "type": "payload",
            },
        ],
    }
    interactive_list_subtitle = ""
    
    slot_interactive_list_title = "Reason for letter"
    
    slot_reason_offer_btn_list = type_btn_mapping.get(
        "_".join([slot_ll_customer_type,slot_org_type])
    )
    
