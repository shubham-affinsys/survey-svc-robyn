def run():
    global interactive_list_subtitle
    global slot_interactive_list_title
    global slot_issued_to
    global slot_reason_offer_btn_list
    global slot_reason_offer_btn_list
    global slot_org_type
    type_btn_list_mapping = {
        "others": [
            {"title": "Own Record", "payload": "own_record","description": "", "type": "payload"},
            {"title": "Employer Record", "payload": "employer_record","description": "", "type": "payload"},
        ],
        "organisations": [
            {
                "title": "Housing",
                "description": "",
                "payload": "housing",
                "type": "payload",
            },
            {"title": "Court", "description": "", "payload": "court", "type": "payload"},
            {
                "title": "Insurance",
                "description": "",
                "payload": "insurance",
                "type": "payload",
            },
            {"title": "Dewan", "description": "", "payload": "dewan", "type": "payload"},
            {
                "title": "Charity",
                "description": "",
                "payload": "charity",
                "type": "payload",
            },
        ],
    }
    interactive_list_subtitle = ""
    
    slot_interactive_list_title = "Reason for letter"
    
    if slot_issued_to == "financial_institutions":
        slot_reason_offer_btn_list = [
        {
            "title": "New finance or Top-Up",
            "description": "",
            "payload": "new_finance~or_top-Up",
            "type": "payload",
        },
        {
            "title": "Liability consolidation",
            "description": "",
            "payload": "liability~consolidation",
            "type": "payload",
        },
        {
            "title": "Service experience",
            "description": "",
            "payload": "service~experience",
            "type": "payload",
        },
        {
            "title": "Campaigns/Promotions",
            "description": "",
            "payload": "campaigns/Promotions",
            "type": "payload",
        },
        {
            "title": "Grace Period/Deferments",
            "description": "",
            "payload": "grace_period/Deferments",
            "type": "payload",
        },
        {
            "title": "Higher Finance",
            "description": "",
            "payload": "higher_finance",
            "type": "payload",
        },
        {
            "title": "Pricing & Fees",
            "description": "",
            "payload": "pricing_&_fees",
            "type": "payload",
        },
        {"title": "Others", "description": "", "payload": "others", "type": "payload"},
    ]
    
    else: 
        slot_reason_offer_btn_list = type_btn_list_mapping.get(slot_org_type)
    
