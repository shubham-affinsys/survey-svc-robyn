def run():
    global intent
    global slot_optin_choice
    global intent
    global intent
    global slot_optin_choice
    global intent
    global slot_optin_choice
    global slot_optin_choice
    intent = "optin"
    
    print("Intent triggered ===> ", intent)
    slot_optin_choice = ""
    if intent == "optout":
        slot_optin_choice = "optout"
    elif intent == "optin":
        slot_optin_choice = "optin"
    else:
        slot_optin_choice = "ask"
    
    # print("slot_optin_choice ===> ", slot_optin_choice)

