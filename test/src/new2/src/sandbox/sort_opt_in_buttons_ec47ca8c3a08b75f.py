def run():
    global slot_optout_options_buttons
    global slot_optin_options_buttons
    slot_optout_options_buttons.sort(
        key=lambda x: {
            "All Services": 1,
            "SMS": 2,
            "Email": 3,
            "Phone Call": 4,
            "Whatsapp": 5,
        }.get(x.get("title"), 100)
    )
    
    slot_optin_options_buttons.sort(
        key=lambda x: {
            "All Services": 1,
            "SMS": 2,
            "Email": 3,
            "Phone Call": 4,
            "Whatsapp": 5,
        }.get(x.get("title"), 100)
    )
    
