def run():
    global slot_interactive_list_title
    global slot_customer_support_menu
    global slot_etb_menu_btn_list
    global slot_customer_support_menu
    
    slot_interactive_list_title = "Main Menu"
    slot_customer_support_menu = [
        {
            "title": "Nearest Branches",
            "payload": "branches",
            "type":"payload"
        },
        {
            "title": "Nearest ATMs/CDMs",
            "payload": "atms",
            "type":"payload"
        },
        {
            "title": "Nearest Solution Hub",
            "payload": "solution hub",
            "type":"payload"
        },
        {
            "title": "Live Chat Agent",
            "payload": "agent from_menu",
            "type":"payload"
        },
        {
            "title": "Frequently Asked Questions",   
            "payload": "faq",
            "type":"payload"
        },
    ]
    
    
    slot_customer_support_menu.extend(slot_etb_menu_btn_list)
    
    
    
    
    
    
    
    
    
    
    
