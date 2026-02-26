def run():
    global slot_abort
    global slot_card_list
    global slot_msg
    global slot_user_card_dict
    global slot_card_list_response
    global slot_card_list_response
    global slot_msg
    global slot_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_user_card_dict
    global channel_id
    global slot_abort
    global slot_card_num
    global slot_due_date
    global slot_picsum_product_type
    global slot_ShadowAccountNumber
    global slot_card_list
    global slot_abort
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_card_list
    global channel_id
    global channel_id
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_card_list
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    import json
    import base64

    response_dict_card = xml_to_dict(slot_card_list_response)
    # print(json.dumps(response_dict_card, indent=4))
    slot_abort = "yes"
    slot_card_list = []
    slot_msg = ""
    slot_user_card_dict = {}
    # print("checking cards list response =================================")
    res = remove_namespace(slot_card_list_response)
    if (
        "ErrorMessage"
        in res["Envelope"]["Body"]["RetrieveResponse"]["MessageResponseBody"][
            "ResponseDetails"
        ]
    ):
        # print("failed....")
        slot_msg = res["Envelope"]["Body"]["RetrieveResponse"]["MessageResponseBody"][
            "ResponseDetails"
        ]["ErrorMessage"]
    else:
        if get_element_from_dict(response_dict_card, "DebitCreditDetails"):
            slot_abort = "no"
            # print("debugging for credit card",slot_abort)
            if type(get_value_of(response_dict_card, "DebitCreditDetails")) != list:
                temp = []
                temp.append(get_value_of(response_dict_card, "DebitCreditDetails"))
            else:
                temp = get_value_of(response_dict_card, "DebitCreditDetails")
            for x in temp:
                if (
                    x.get("CardInformation").get("CardType") == "C"
                    and x.get("CardInformation").get("CardStatus") == "NORMAL CARD"
                    and x.get("CardInformation").get("ActivationStatus") == "Active"
                ):
                    card_num_upper = x.get("CardInformation").get("CardNumber")
                    card_num = card_num_upper.lower()
                    slot_user_card_dict[card_num] = {
                        "card_num": card_num_upper,
                        "product_type": x.get(
                            "ProductType"
                        ),  # x.get("CardInformation").get("ProductType","Card"),
                        "due_date": x.get("PaymentDueDate"),
                        "outstanding_amt": x.get("OutstandingBalance"),
                        "minimum_amt": x.get("MinimumAmountDue"),
                        "ShadowAccountNumber": x.get("CardInformation").get(
                            "ShadowAccountNumber"
                        ),
                    }
                    # print("card information return type", x.get("CardInformation"))

                    masked_card = str(
                        mask_card_numbers(
                            base64.b64decode(
                                x.get("CardInformation").get("CardNumber")
                            ).decode("utf-8")
                        )
                    )
                    product_type = (
                        slot_user_card_dict[card_num]["product_type"]
                        if len(slot_user_card_dict[card_num]["product_type"]) < 15
                        else slot_user_card_dict[card_num]["product_type"][:12] + "..."
                    )
                    slot_card_list.append(
                        {
                            "title": product_type
                            + " ending with *"
                            + masked_card[-7:]
                            + "*              ",
                            "payload": x.get("CardInformation").get("CardNumber"),
                            "type": "payload",
                        }
                    )

            if len(slot_card_list) > 1:
                slot_card_list.extend(
                    [
                        {
                            "title": "Go Back",
                            "description": "",
                            "payload": "sub_menu",
                            "type": "payload",
                        },
                        {
                            "title": "Main Menu",
                            "description": "",
                            "payload": "main menu",
                            "type": "payload",
                        },
                    ]
                )

        elif get_value_of(response_dict_card, "FaultDetails").get("ErrorCode"):
            if (
                get_value_of(response_dict_card, "FaultDetails").get("ErrorCode")
                == "-1"
            ):
                slot_abort = "yes"
                slot_txn_log_to_producer = log_stage(
                    "Final Response",
                    "Goal Not Completed",
                    "Validation Failure: No Card Found",
                )
            else:
                slot_msg = get_value_of(response_dict_card, "ErrorDescription")
                slot_txn_log_to_producer = log_stage(
                    "Final Response", "System Aborted", "Get Card List API Failed"
                )

        if len(slot_user_card_dict) == 0:
            slot_abort = "yes"
            # slot_logging_to_producer = log_stage("Fetch Transaction Data","No Card Found")
            # slot_final_status="User Aborted"
            slot_txn_log_to_producer = log_stage(
                "Final Response",
                "Goal Not Completed",
                "Validation Failure: No Card Found",
            )
        elif len(slot_user_card_dict) == 1:
            # print("user has only one card...")
            slot_abort = "one_card"
            temp = list(slot_user_card_dict.keys())[0]
            slot_card_num = slot_user_card_dict[temp]["card_num"]
            slot_due_date = slot_user_card_dict[temp]["due_date"]
            slot_picsum_product_type = slot_user_card_dict[temp]["product_type"]
            slot_ShadowAccountNumber = slot_user_card_dict[temp]["ShadowAccountNumber"]
            slot_user_card_dict.pop(temp)

    # print("slot acc list",slot_card_list)
    # print("user acc dictionary",slot_user_card_dict)
    # print("response_dict_card",response_dict_card)
