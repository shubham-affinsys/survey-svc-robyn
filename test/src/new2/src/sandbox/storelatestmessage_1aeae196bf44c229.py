def run():
    global slot_in_subscription_flow
    global slot_original_message_subscribe
    global original_message
    global slot_original_message_subscribe
    try:
        if not slot_in_subscription_flow:
            slot_original_message_subscribe = original_message
    except NameError:
        #already in subscription flow
        pass
    except:
        slot_original_message_subscribe = "welcome"
