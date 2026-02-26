def run():
    global slot_abort
    global slot_card_list
    global slot_msg
    global slot_user_card_dict
    global slot_available_cash_limit
    global slot_card_num
    global slot_picsum_product_type
    global slot_product_logo
    global slot_card_list_response
    global slot_card_list_response
    global slot_msg
    global slot_product_logo
    global slot_abort
    global slot_abort
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_user_card_dict
    global channel_id
    global slot_abort
    global slot_card_num
    global slot_available_cash_limit
    global slot_picsum_product_type
    global slot_product_logo
    global channel_id
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_card_list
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
    slot_available_cash_limit = ""
    slot_card_num = ""
    slot_picsum_product_type = ""
    slot_product_logo = ""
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
        if get_value_of(response_dict_card, "DebitCreditDetails"):
            slot_abort = "no"
            # print("debugging for credit card",slot_abort)
            if type(get_value_of(response_dict_card, "DebitCreditDetails")) != list:
                temp = []
                temp.append(get_value_of(response_dict_card, "DebitCreditDetails"))
            else:
                temp = get_value_of(response_dict_card, "DebitCreditDetails")
            for x in temp:
                product_type = x.get(
                    "ProductType"
                )  # x.get("CardInformation").get("ProductType","Prime Signature Credit Card")
                product_logo = x.get("ProductType").replace(" ", "")
                if product_type.replace(" ", "") not in CARD_TYPES.split(","):
                    product_logo = "DefaultImageCard"

                if (
                    x.get("CardInformation").get("CardType") == "C"
                    and x.get("CardInformation").get("CardStatus") == "NORMAL CARD"
                    and x.get("CardInformation").get("ActivationStatus") == "Active"
                ):

                    temps = x.get("AvailableCashLimit")
                    if float(temps) > 0 and float(temps) >= 1000:

                        card_num_upper = x.get("CardInformation").get("CardNumber")
                        card_num = card_num_upper.lower()
                        slot_user_card_dict[card_num] = {
                            "card_num": card_num_upper,
                            "product_type": x.get(
                                "ProductType"
                            ),  # x.get("CardInformation").get("ProductType","Card"),
                            "due_date": x.get("PaymentDueDate"),
                            "available_cashlimit": x.get("AvailableCashLimit"),
                            "minimum_amt": x.get("MinimumAmountDue"),
                            "product_logo": product_logo,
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
                            else slot_user_card_dict[card_num]["product_type"][:12]
                            + "..."
                        )
                        slot_card_list.append(
                            {
                                "title": product_type
                                + "ending with "
                                + "*"
                                + masked_card[-7:]
                                + "*"
                                + "              ",
                                "payload": x.get("CardInformation").get("CardNumber"),
                                "type": "payload",
                            }
                        )
        elif get_value_of(response_dict_card, "FaultDetails").get("ErrorCode"):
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
            # slot_due_date = slot_user_card_dict[temp]["due_date"]
            slot_available_cash_limit = slot_user_card_dict[temp]["available_cashlimit"]
            slot_picsum_product_type = slot_user_card_dict[temp]["product_type"]
            slot_product_logo = slot_user_card_dict[temp]["product_logo"]

        else:
            slot_card_list.extend(
                [
                    {
                        "title": "Go Back",
                        "description": "",
                        "payload": "sub menu",
                        "type": "payload",
                    },
                    {
                        "title": "Main Menu",
                        "description": "",
                        "payload": "mainmenu",
                        "type": "payload",
                    },
                ]
            )

    # print("slot acc list",slot_card_list)
    # print("user acc dictionary",slot_user_card_dict)
    print("slot_product_logo ==>", slot_product_logo)
