def run():
    global interactive_list_subtitle
    global slot_transaction_list
    global slot_transaction_list_updated
    global slot_window_needed
    global slot_window_needed
    global slot_epp_intent
    global slot_transaction_list_updated
    global slot_transaction_list
    global slot_transaction_list
    global slot_epp_counter
    global slot_transaction_list_updated
    global slot_window_frame
    global slot_epp_counter
    global slot_window_frame
    global slot_transaction_list
    global slot_transaction_list
    global slot_epp_counter
    global slot_epp_counter
    global slot_transaction_list_updated
    global slot_transaction_list_updated
    global slot_window_frame
    global slot_window_frame
    global slot_window_frame
    global slot_window_frame
    global slot_transaction_list_updated
    global slot_transaction_list_updated
    global slot_transaction_list
    global WINDOW_SIZE
    interactive_list_subtitle = ""
    if slot_transaction_list:
        # slot_user_txn_dict[card_num] = {
        #             "card_num": card_num_upper,
        #             "merchant_name": merchant_name_temp,
        #             "due_date": due_date,
        #             "balance":  x.get("OriginalAmount"),
        #             "transaction_ref": x.get("EPPReference")
        #         }
        #     #slot_user_tenor_list.append(x.get("tenor_code"))
            
        # slot_user_txn_list.append(card_num)
        # card_num_temp = base64.b64decode(x.get("CardInformation").get("CardNumber")).decode('utf-8')[-4:]
        # slot_transaction_list.append({
        #         "title": "AED"+" "+ customize_amount(x.get("OriginalAmount")) + " "+ "XX-"+ card_num_temp,
        #         "description": merchant_name +" • "+ due_date,
        #         "payload": x.get("CardInformation").get("CardNumber"),
        #         "type": "payload"
        #     })
            
        # ===
        _WINDOW_SIZE = int(WINDOW_SIZE)
        slot_transaction_list_updated = []
        payload_next = {
                "title": "Next",
                "description": "Show more transactions",
                "payload": "next",
                "type": "payload"
            }
        payload_prev = {
            "title": "Previous",
            "description": "Show previous list of transactions",
            "payload": "previous",
            "type": "payload"
        }
        
        slot_window_needed = "no"
        # slot_epp_intent
        if len(slot_transaction_list) > _WINDOW_SIZE:
            slot_window_needed = "yes"
            if slot_epp_intent:
                slot_window_frame[0] = slot_epp_counter*_WINDOW_SIZE
                slot_window_frame[1] = slot_epp_counter*_WINDOW_SIZE + _WINDOW_SIZE
        
            if slot_epp_counter == 0:
                slot_transaction_list_updated = slot_transaction_list[slot_window_frame[0]:slot_window_frame[-1]]
                slot_transaction_list_updated.append(payload_next)
            else:
                slot_transaction_list_updated.append(payload_prev)
                for transaction_details in slot_transaction_list[slot_window_frame[0]:slot_window_frame[-1]]:
                    slot_transaction_list_updated.append(transaction_details) 
                import math
                if slot_epp_counter != math.ceil(len(slot_transaction_list)/_WINDOW_SIZE)-1:
                    slot_transaction_list_updated.append(payload_next)
        else:
            slot_transaction_list_updated = slot_transaction_list
            
            
