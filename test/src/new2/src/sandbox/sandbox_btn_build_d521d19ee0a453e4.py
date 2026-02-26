def run():
    global slot_interactive_list_title
    global slot_btn_list
    global slot_ntb_btn_list
    global slot_ntb_menu_btn_list
    global slot_ntb_btn_list
    global slot_btn_list
    slot_interactive_list_title = "Main Menu"
    slot_btn_list = [
        {
            "title":"Chat Name      ",
            "payload": "edit name",
            "type":"payload"
        },
        {
            "title":"My Marketing Preferences",
            "payload": "marketing preferences",
            "type":"payload"
        },
        {
            "title":"Unsubscribe",
            "payload": "unsubscribe",
            "type":"payload"
        },
    ]
    slot_ntb_btn_list=  slot_ntb_menu_btn_list
    slot_btn_list.extend(slot_ntb_btn_list)
