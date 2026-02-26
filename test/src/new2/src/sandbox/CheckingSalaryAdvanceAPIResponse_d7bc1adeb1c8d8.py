def run():
    global slot_txn_status
    global slot_logo
    global slot_submit_advance_response
    global slot_msg
    global slot_final_log_to_producer
    global channel_id
    global slot_txn_reference_number
    global slot_txn_status
    global slot_advance_required
    global slot_bank_charges
    global slot_msg
    global slot_final_log_to_producer
    global slot_advance_required
    global channel_id
    global slot_advance_ccy
    global slot_final_charges_for_advance
    #print(f"Apply salary advance response ==============> {slot_submit_advance_response}")
    # slot_submit_advance_response="""<?xml version="1.0" encoding="UTF-8"?>
    # <env:Envelope
    #   xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
    #   xmlns:wsa="http://www.w3.org/2005/08/addressing">
    #   <env:Header>
    #     <wsa:MessageID>urn:CC271EE0A10F11ECBFCF9527B33B82EF</wsa:MessageID>
    #     <wsa:ReplyTo>
    #       <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #       <wsa:ReferenceParameters>
    #         <instra:tracking.ecid
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">Fw6000pl100000000
    #         </instra:tracking.ecid>
    #         <instra:tracking.compositeInstanceCreatedTime
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-11T11:49:34.644+04:00
    #         </instra:tracking.compositeInstanceCreatedTime>
    #       </wsa:ReferenceParameters>
    #     </wsa:ReplyTo>
    #     <wsa:FaultTo>
    #       <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #       <wsa:ReferenceParameters>
    #         <instra:tracking.ecid
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">Fw6000pl100000000
    #         </instra:tracking.ecid>
    #         <instra:tracking.compositeInstanceCreatedTime
    #           xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-11T11:49:34.644+04:00
    #         </instra:tracking.compositeInstanceCreatedTime>
    #       </wsa:ReferenceParameters>
    #     </wsa:FaultTo>
    #   </env:Header>
    #   <env:Body>
    #     <UpdateAccountResponse
    #       xmlns:ns51="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/UpdateAccount"
    #       xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/UpdateAccount">
    #       <ns52:MessageHeader
    #         xmlns:ns52="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    #         <ns52:ServiceId>0339</ns52:ServiceId>
    #         <ns52:ServiceRequestorId>DPA</ns52:ServiceRequestorId>
    #         <ns52:ServiceProviderId>IBM</ns52:ServiceProviderId>
    #         <ns52:RequestID>1646984974178646</ns52:RequestID>
    #         <ns52:TimeStamp>20220311</ns52:TimeStamp>
    #         <ns52:RequestLifeCycleStage>RESP</ns52:RequestLifeCycleStage>
    #         <ns52:MessageStatus>Y</ns52:MessageStatus>
    #       </ns52:MessageHeader>
    #       <ns51:MessageResponseBody>
    #         <ns51:TransactionInformation>
    #           <ns51:TransactionReference>DAP1646984974178</ns51:TransactionReference>
    #           <ns51:TransactionFlag>S</ns51:TransactionFlag>
    #           <ns51:AccountNumber>030520019006801</ns51:AccountNumber>
    #           <ns51:CommissionCharge>309.75</ns51:CommissionCharge>
    #           <ns51:TayseerAmount>1000</ns51:TayseerAmount>
    #         </ns51:TransactionInformation>
    #       </ns51:MessageResponseBody>
    #     </UpdateAccountResponse>
    #   </env:Body>
    # </env:Envelope>"""
    temp_details = remove_namespace(slot_submit_advance_response)
    account_details = temp_details["Envelope"]["Body"]["UpdateAccountResponse"]["MessageResponseBody"]
    slot_txn_status = "failed"
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/salary_adv.png"
    if "FaultDetails" in account_details:
        #slot_msg = "Unable to process your request as " + account_details["FaultDetails"]["ErrorDescription"]
        slot_msg = "Unable to process your request. Please try after some time."
        slot_final_log_to_producer = log_stage("Final Response","Submit Salary Advance API Failed")
    else:
        details = account_details["TransactionInformation"]
        if details["TransactionFlag"] == "S":
            slot_txn_reference_number = details["TransactionReference"]
            slot_txn_status = "success"
            slot_advance_required = customize_amount(slot_advance_required)
            slot_bank_charges = slot_advance_ccy + " " + customize_amount(slot_final_charges_for_advance)
            #print("transaction completed ====> ", slot_txn_reference_number)
            # slot_salary_advance_success_picsum_request = {
            #     "client": "dib",
            #     "txn_template": "success_payment",
            #     "data": {
            #       "success_message":"Your application has been successfully processed",
            #       "logo": MINIO_URL_INTERNAL + "/files/ig9ccrl3a0djayyw4muydq/picsumicons/salary.png",
            #       "logo_title":"Salary in advance",
            #       "logo_subtitle":slot_advance_expiry_date,
            #       "currency":slot_advance_ccy,
            #       "amount":slot_advance_required,
            #       "reference_no":slot_txn_reference_number,
            #       "bank_charges":slot_advance_ccy + " " + slot_final_charges_for_advance
            #     }
            # }
            # import json
            # slot_salary_advance_success_picsum_request = json.dumps(slot_salary_advance_success_picsum_request)
            # print(f"slot_salary_advance_success_picsum_request ======> {slot_salary_advance_success_picsum_request}")
        else:
            slot_msg = "Unable to process your request. Please try after some time."
            slot_final_log_to_producer = log_stage("Final Response","Submit Salary Advance API Failed")
    
    # account_details = {}
    # temp_details = remove_namespace(slot_get_salay_accounts_response)
    # account_details = temp_details["Envelope"]["Body"]
    # slot_abort = "no"
    # if "GetAccountDetailsResponse" in account_details:
    #     account_details = account_details["GetAccountDetailsResponse"]["MessageResponseBody"]["AccountInformation"]["TayseerDetails"]
    #     if account_details["TODFacility"].upper() == "Y":
    #         print("eligible for salary advance...")
    #         slot_max_advance = account_details["TODAmount"]
    #         slot_advance_max_charges = account_details["TODCharge"]
    #         slot_advance_expiry_date = account_details["ExpiryDate"]
    #         slot_advance_ccy = "AED"
    #         slot_user_acc_num = account_details["AccountIdentifier"]
    #         # if int(datetime.strptime(slot_advance_expiry_date,'%d-%b-%Y').strftime('%Y%m%d')) < int(datetime.today().strftime('%Y%m%d')):
    #         #     slot_msg = "Oops! salary advance date expired..."
    #         #     slot_abort = "yes"
    #         #     print(slot_msg)
    #         # else:
    #         print(f"Max Amount --> {slot_max_advance}, charges ---> {slot_advance_max_charges}, expiry date---> {slot_advance_expiry_date}")
    #     else:
    #         slot_msg = "Oops! you dont have this facility.."
    # else:
    #     slot_msg = "yes"
    #     print("failure case...")
    #     msg = account_details["GetCustomerInformationResponse"]["MessageResponseBody"]['CustomersDetails']['FaultDetails']['ErrorDescription']
    #     print(msg)
