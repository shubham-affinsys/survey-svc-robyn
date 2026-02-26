def run():
    global slot_eligible_finances
    global slot_emi_deferment_fees
    global slot_eligible_contract_numbers
    global slot_emi_deferment_fees_total
    global slot_emi_deferral_response
    global slot_financeInformation
    global slot_abort
    global slot_bypass_2408
    global slot_emi_deferral_response
    global slot_emi_deferral_response
    global slot_emi_deferral_response
    global slot_txn_log_to_producer
    global slot_abort
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_abort
    global slot_financeInformation
    global slot_financeInformation
    global slot_user_acc_dict
    global slot_txn_log_to_producer
    global slot_emi_deferral_response
    global slot_emi_deferment_fees
    global slot_emi_deferment_fees_total
    global channel_id
    global slot_emi_deferment_fees
    global slot_eligible_contract_numbers
    global slot_eligible_finances
    global slot_user_acc_dict
    global slot_eligible_contract_numbers
    global slot_user_acc_dict
    global slot_eligible_finances
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    if slot_bypass_2408 == "yes":
        slot_emi_deferral_response = {
          "Data": {
          "financeInformation": [
            {
              "contractReferenceNumber": "997HF52212090702",
              "installment": [
                {
                  "nextPaymentDate": "2026-01-01",
                  "nextPaymentAmount": "2428.37",
                  "finalPaymentDate": None,
                  "discountAmount": None
                }
              ],
              "FeeDetails": [
                {
                  "feeAmount": "210",
                  "feeDesc": "POSTPONEMENT - AF",
                  "feeCurrency": "AED"
                }
              ]
            }
          ]
        },
        "APIStatus": {
          "statusType": "FUNCTIONAL",
          "identifier": "application.Customer.GetEMIDeferalEligibilityCheck",
          "statusCode": "000",
          "statusMessage": "Success",
          "statusDescription": "Success",
          "appStatusDetails": [
            {
              "appStatusCode": "000",
              "appStatusMessage": "SUCCESS",
              "appStatusDescription": "SUCCESS"
            }
          ]
        }
      }
    
    slot_eligible_finances = []
    slot_emi_deferment_fees = 0
    slot_eligible_contract_numbers = []
    slot_emi_deferment_fees_total = 0
    
    slot_emi_deferral_response = replace_nulls(slot_emi_deferral_response)
    
    api_status = get_element_from_dict(slot_emi_deferral_response, "APIStatus")
    statusCode = get_element_from_dict(api_status, "statusCode")
    slot_financeInformation = {}
    slot_abort = "yes"
    
    if statusCode in ["000", "LOS08"]:
        statusMessage = get_element_from_dict(api_status, "statusMessage").lower()
    
        if "no record" in statusMessage:
            slot_abort = "no_finances"
            slot_txn_log_to_producer = log_stage(channel_id,"Final Response","System Aborted", "No Eligibile Finances")
    
        elif statusMessage == "success":
            slot_abort = "no"
            slot_financeInformation = get_element_from_dict(slot_emi_deferral_response, "financeInformation")
    
            for item in slot_financeInformation:
                slot_eligible_finances.append({
                    "id": item["contractReferenceNumber"],
                    "title": slot_user_acc_dict[item["contractReferenceNumber"]]["product_type"],
                    "description": f"Emi Amount: AED {customize_amount(item['installment'][0]['nextPaymentAmount'])} , Mrbh No. {item['contractReferenceNumber']} , Due Date: {datetime.strptime(item['installment'][0]['nextPaymentDate'], '%Y-%m-%d').strftime('%d/%m/%Y')}",
                    "image": finances_icons_base64(slot_user_acc_dict[item["contractReferenceNumber"]]["product_type"]),
                    "enabled": True
                })
    
                slot_user_acc_dict[item["contractReferenceNumber"]]["date"] = datetime.strptime(item['installment'][0]['nextPaymentDate'], "%Y-%m-%d").strftime("%d-%b-%Y").upper()
    
                slot_eligible_contract_numbers.append(item["contractReferenceNumber"])
                slot_emi_deferment_fees = item["FeeDetails"][0]["feeAmount"]
                slot_emi_deferment_fees_total += int(slot_emi_deferment_fees)
    
            for contract in slot_user_acc_dict:
                if contract not in slot_eligible_contract_numbers:
                    temp_date = slot_user_acc_dict[contract]['date']
                    if temp_date:
                        temp_date = datetime.strptime(temp_date, '%d-%b-%Y').strftime('%d/%m/%Y')
    
                    slot_eligible_finances.append({
                        "id": contract,
                        "title": slot_user_acc_dict[contract]["product_type"],
                        "description": f"Emi Amount: AED {customize_amount(slot_user_acc_dict[contract]['amount'])} , Mrbh No. {contract} , Due Date: {temp_date}",
                        "image": finances_icons_base64(slot_user_acc_dict[item["contractReferenceNumber"]]["product_type"]),
                        "enabled": False
                    })
        else:
            slot_txn_log_to_producer = log_stage(channel_id,"Final Response","System Aborted",f"EMI Deferment Eligibility API Invalid Response")
    
    else:
        slot_txn_log_to_producer = log_stage(channel_id,"Final Response","System Aborted",f"EMI Deferment Eligibility API Invalid Status Code - {statusCode}")
