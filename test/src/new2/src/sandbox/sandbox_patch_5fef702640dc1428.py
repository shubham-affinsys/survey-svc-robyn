def run():
    global slot_user_cif
    global slot_customer_type_core
    global slot_etb_menu_btn_list
    global interactive_list_subtitle
    global slot_interactive_list_title
    slot_user_cif = "1305003"
    slot_customer_type_core = "etb"
    slot_etb_menu_btn_list = [
        {
            "title": "Account Services 🏦",
            "description": "Account balance, Debit card block, IPO etc.",
            "payload": "account services",
            "type": "payload",
        },
        {
            "title": "Finance Services 💵",
            "description": "Personal, Auto & Home Finances",
            "payload": "finance services",
            "type": "payload",
        },
        {
            "title": "Cards Services 💳",
            "description": "Available balance, EPP booking, Cash On Card, card block etc.",
            "payload": "card services",
            "type": "payload",
        },
        {
            "title": "Service Requests",
            "description": "Liability Letter, No Liability Letter etc.",
            "payload": "service requests",
            "type": "payload",
        },
        {
            "title": "Offers & Promotions 🎁",
            "description": "Personalized offers, special promotions etc.",
            "payload": "offer",
            "type": "payload",
        },
        {
            "title": "Personal Settings ⚙️",
            "description": "Update marketing preferences, chat name etc.",
            "payload": "settings",
            "type": "payload",
        },
        {
            "title": "Customer Support ℹ️",
            "payload": "customer support",
            "description": "Locate branches, ATMs, FAQs, etc.",
            "type": "payload",
        },
    ]

    interactive_list_subtitle = "All Banking Services"

    slot_interactive_list_title = "Main Menu"

    # commit_2024-05-1:18:06
