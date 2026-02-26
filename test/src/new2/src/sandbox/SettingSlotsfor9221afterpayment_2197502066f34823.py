def run():
    global slot_uae_pgs_callback_details
    global slot_uaepgs_TxnDateTime
    global slot_uaepgs_BillReference
    global slot_uaepgs_AuthCode
    global slot_uaepgs_BankID
    global slot_uaepgs_CustomerNo
    global slot_uaepgs_TxnFlowStatus
    global slot_uae_pgs_callback_details
    global slot_payment_processed
    global slot_uaepgs_TxnFlowStatus
    global slot_uaepgs_TxnDateTime
    global slot_uaepgs_BillReference
    global slot_uaepgs_AuthCode
    global slot_uaepgs_BankID
    global slot_uaepgs_CustomerNo
    global slot_uaepgs_CoreXref
    global slot_payment_reference_id
    global slot_masked_payment_reference_id
    global slot_uae_pgs_callback_details
    global slot_uae_pgs_callback_details
    global slot_uae_pgs_callback_details
    global slot_uae_pgs_callback_details
    global slot_uae_pgs_callback_details
    global slot_uae_pgs_callback_details
    global slot_payment_processed
    global slot_uaepgs_TxnFlowStatus
    global slot_uaepgs_TxnFlowStatus
    global slot_payment_reference_id
    global slot_payment_reference_id
    from datetime import datetime

    slot_uae_pgs_callback_details = replace_nulls(slot_uae_pgs_callback_details)

    # slot_uaepgs_TxnDateTime = slot_uae_pgs_callback_details["pp_TxnDateTime"]
    # slot_uaepgs_BillReference = slot_uae_pgs_callback_details["pp_BillReference"]
    # slot_uaepgs_AuthCode = slot_uae_pgs_callback_details["pp_AuthCode"]
    # slot_uaepgs_BankID = slot_uae_pgs_callback_details["pp_BankID"]
    # slot_uaepgs_ProductID = slot_uae_pgs_callback_details["WA_pp_ProductID"]
    # slot_uaepgs_CustomerNo = "NTB"
    # slot_uaepgs_CoreXref = slot_uae_pgs_callback_details["pp_TxnRefNo"]

    slot_uaepgs_TxnDateTime = ""
    slot_uaepgs_BillReference = ""
    slot_uaepgs_AuthCode = ""
    slot_uaepgs_BankID = ""
    slot_uaepgs_CustomerNo = "NTB"
    # slot_uaepgs_CoreXref = ""


    slot_uaepgs_TxnFlowStatus = ""

    if slot_payment_processed == "000":
        slot_uaepgs_TxnFlowStatus = "AUTHORIZED"
        slot_uaepgs_TxnDateTime = slot_uae_pgs_callback_details["pp_TxnDateTime"]
        slot_uaepgs_BillReference = slot_uae_pgs_callback_details["pp_BillReference"]
        slot_uaepgs_AuthCode = slot_uae_pgs_callback_details["pp_AuthCode"]
        slot_uaepgs_BankID = slot_uae_pgs_callback_details["pp_BankID"]
        slot_uaepgs_CustomerNo = "NTB"
        slot_uaepgs_CoreXref = slot_uae_pgs_callback_details["pp_TxnRefNo"]
        slot_payment_reference_id = slot_uae_pgs_callback_details["pp_TxnRefNo"]
        slot_masked_payment_reference_id = slot_payment_reference_id[:2] + "X"*6 + slot_payment_reference_id[-3:]

    elif slot_payment_processed == "201": # slot_payment_processed -- 201
        slot_uaepgs_TxnFlowStatus = "REFUSED"

    else:
        slot_uaepgs_TxnFlowStatus = "FAILED"
