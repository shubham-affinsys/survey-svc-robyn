def run():
    global slot_show_declaration_1
    global intent
    global slot_show_declaration_1
    slot_show_declaration_1 = "yes"
    if "applySalaryAdvance" in intent:
        slot_show_declaration_1 = "no"
