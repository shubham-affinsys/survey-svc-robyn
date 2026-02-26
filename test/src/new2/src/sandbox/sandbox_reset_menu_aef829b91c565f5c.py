def run():
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_lead_product_type
    global slot_product_display_name
    global slot_product_name
    global slot_product_type
    global channel_id
    global original_message
    def get_lead_product_name(text):
        _mapping = {
            "newsia": "Accounts",
            "0epp": "Cards",
            "pfnow": "Finances",
            "ccnow": "Cards",
            "ekcard": "Cards",
            "sal": "Accounts",
            "xtra": "Accounts",
            "cli": "Cards",
            "travel": "travel",
            "grocery": "grocery",
            "eduepp": "eduepp",
            "dining": "dining",
            "fxcb": "Fxcb",
            "pmt": "Finances",
        }
        if text.lower() in _mapping:
            return _mapping[text.lower()]
    
        for word in text.split(" "):
            if word.lower() in _mapping:
                return _mapping[word.lower()]
    
        return text
    
    
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
    
    from cache import cache
    
    # original_message = cache.get(f"{channel_id}_original_message")
    
    
    slot_lead_product_type = original_message.replace(" leads", "")
    
    slot_product_display_name = original_message.replace(" leads", "")
    
    slot_product_name = get_lead_product_name(original_message.replace(" leads", ""))
    slot_product_type = ""
    
