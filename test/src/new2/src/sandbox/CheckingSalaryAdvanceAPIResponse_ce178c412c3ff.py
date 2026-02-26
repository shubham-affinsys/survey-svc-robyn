def run():
    global slot_abort
    global slot_get_salay_accounts_response
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_max_advance
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_max_advance
    global slot_advance_max_charges
    global slot_advance_expiry_date
    global slot_advance_ccy
    global slot_user_acc_num
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_abort
    global slot_max_advance
    global slot_advance_max_charges
    global slot_advance_expiry_date
    global slot_advance_ccy
    global slot_user_acc_num
    global channel_id
    global channel_id
    #print(f"Get Salary Accounts Response ==============> {slot_get_salay_accounts_response}")
    
    # slot_get_salay_accounts_response="""<?xml version="1.0" encoding="UTF-8"?>
    # <env:Envelope
    # 	xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
    # 	xmlns:wsa="http://www.w3.org/2005/08/addressing">
    # 	<env:Header>
    # 		<wsa:MessageID>urn:85AA5E90A10B11ECBFCF9527B33B82EF</wsa:MessageID>
    # 		<wsa:ReplyTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">Ni7000H0500000000
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.compositeInstanceCreatedTime
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-11T11:18:58.254+04:00
    # 				</instra:tracking.compositeInstanceCreatedTime>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:ReplyTo>
    # 		<wsa:FaultTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">Ni7000H0500000000
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.compositeInstanceCreatedTime
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-11T11:18:58.254+04:00
    # 				</instra:tracking.compositeInstanceCreatedTime>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:FaultTo>
    # 	</env:Header>
    # 	<env:Body>
    # 		<GetAccountDetailsResponse
    # 			xmlns:ns54="http://xmlns.oracle.com/AccountServiceApplication/GetAccountListServiceComposite/GetAccountListBpel"
    # 			xmlns:client="http://xmlns.oracle.com/UtilitiesApplication/CoreBankingDataServiceComposite/CoreBankingDataServiceBpel"
    # 			xmlns:ns53="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetAccountDetails"
    # 			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetAccountDetails">
    # 			<ns60:MessageHeader
    # 				xmlns:ns60="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    # 				<ns60:ServiceId>0351</ns60:ServiceId>
    # 				<ns60:ServiceRequestorId>DPA</ns60:ServiceRequestorId>
    # 				<ns60:ServiceProviderId>ESB</ns60:ServiceProviderId>
    # 				<ns60:RequestID>1646983137922480</ns60:RequestID>
    # 				<ns60:TimeStamp>20220311</ns60:TimeStamp>
    # 				<ns60:RequestLifeCycleStage>RESP</ns60:RequestLifeCycleStage>
    # 				<ns60:MessageStatus>Y</ns60:MessageStatus>
    # 			</ns60:MessageHeader>
    # 			<ns53:MessageResponseBody>
    # 				<ns65:AccountInformation
    # 					xmlns:ns65="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/AccountInformation">
    # 					<ns65:TayseerDetails>
    # 						<ns65:AccountIdentifier>001520783502701</ns65:AccountIdentifier>
    # 						<ns65:TODFacility>Y</ns65:TODFacility>
    # 						<ns65:TODCharge>525</ns65:TODCharge>
    # 						<ns65:TODAmount>30000</ns65:TODAmount>
    # 						<ns65:ExpiryDate>04-DEC-2021</ns65:ExpiryDate>
    # 					</ns65:TayseerDetails>
    # 					<ns65:TayseerDetails>
    # 						<ns65:AccountIdentifier>011580783502701</ns65:AccountIdentifier>
    # 						<ns65:TODFacility>Y</ns65:TODFacility>
    # 						<ns65:TODCharge>0</ns65:TODCharge>
    # 						<ns65:TODAmount>0</ns65:TODAmount>
    # 						<ns65:ExpiryDate>04-DEC-2021</ns65:ExpiryDate>
    # 					</ns65:TayseerDetails>
    # 				</ns65:AccountInformation>
    # 				<ns53:TransactionInformation>
    # 					<ns53:TransactionReference>DAP1646983137922</ns53:TransactionReference>
    # 					<ns53:TransactionFlag>S</ns53:TransactionFlag>
    # 					<ns53:MaximumAmount>30000</ns53:MaximumAmount>
    # 					<ns53:MininimumAmount>1000</ns53:MininimumAmount>
    # 				</ns53:TransactionInformation>
    # 				<ns53:TayseerInformation>
    # 					<ns53:LowerLimit>1000</ns53:LowerLimit>
    # 					<ns53:UpperLimit>13500</ns53:UpperLimit>
    # 					<ns53:Charges>309.75</ns53:Charges>
    # 				</ns53:TayseerInformation>
    # 				<ns53:TayseerInformation>
    # 					<ns53:LowerLimit>13501</ns53:LowerLimit>
    # 					<ns53:UpperLimit>27000</ns53:UpperLimit>
    # 					<ns53:Charges>525</ns53:Charges>
    # 				</ns53:TayseerInformation>
    # 				<ns53:TayseerInformation>
    # 					<ns53:LowerLimit>27001</ns53:LowerLimit>
    # 					<ns53:UpperLimit>30000</ns53:UpperLimit>
    # 					<ns53:Charges>525</ns53:Charges>
    # 				</ns53:TayseerInformation>
    # 			</ns53:MessageResponseBody>
    # 		</GetAccountDetailsResponse>
    # 	</env:Body>
    # </env:Envelope>"""
    
    
    account_details = {}
    temp_details = remove_namespace(slot_get_salay_accounts_response)
    account_details = temp_details['Envelope']['Body']["GetAccountDetailsResponse"]["MessageResponseBody"]
    slot_abort = "yes"
    import json
    #print(json.dumps(account_details, indent=4))
    
    if "FaultDetails" not in account_details:
        account_details = account_details["AccountInformation"]["TayseerDetails"]
        if type(account_details) == list:
            #print("got list of accounts...")
            for account in account_details:
                if account["TODFacility"] == "Y" and int(account["TODAmount"]) > 0:
                    slot_abort = "no"
                    #print("found valid account....")
                    slot_max_advance = account["TODAmount"]
                    slot_advance_max_charges = account["TODCharge"]
                    slot_advance_expiry_date = customize_mmm_to_mm_date(account["ExpiryDate"])
                    slot_advance_ccy = "AED"
                    slot_user_acc_num = account["AccountIdentifier"]
                else:
                    pass
            if not slot_max_advance:        
                slot_msg = "Unfortunately there are no salary in advance available to you. Please try again later."
                slot_abort = "yes"
                slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Salary Advance Found")
                #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Salary Advance Found")
                #slot_final_log_to_producer = log_stage("Final Response","User Aborted")
                
        else:
            if account_details["TODFacility"].upper() == "Y":
                slot_abort = "no"
                #print("eligible for salary advance...")
                slot_max_advance = account_details["TODAmount"]
                slot_advance_max_charges = account_details["TODCharge"]
                slot_advance_expiry_date = customize_mmm_to_mm_date(account_details["ExpiryDate"])
                slot_advance_ccy = "AED"
                slot_user_acc_num = account_details["AccountIdentifier"]
                # if int(datetime.strptime(slot_advance_expiry_date,'%d-%b-%Y').strftime('%Y%m%d')) < int(datetime.today().strftime('%Y%m%d')):
                #     slot_msg = "Oops! salary advance date expired..."
                #     slot_abort = "yes"
                #     print(slot_msg)
                # else:
                #print(f"Max Amount --> {slot_max_advance} type --> {type(slot_max_advance)}, charges ---> {slot_advance_max_charges}, expiry date---> {slot_advance_expiry_date}")
            else:
                slot_msg = "Unfortunately there are no salary in advance available to you. Please try again later."
                slot_abort = "yes"
                slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Salary Advance Found")
                #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Salary Advance Found")
                #slot_final_log_to_producer = log_stage("Final Response","User Aborted")
    
    else:
        #print("failure case...")
        if "Amount" in account_details["FaultDetails"]["ErrorDescription"]:
            slot_msg = "Unfortunately there are no salary in advance available to you. Please try again later."
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Salary Advance Found")
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Salary Advance Found")
            #slot_final_log_to_producer = log_stage("Final Response","User Aborted")
        else:
            slot_msg = "Unable to process request as " + account_details['FaultDetails']['ErrorDescription']
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Fetch Salary Advance Details API Failed")
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Fetch Salary Advance Details API Failed")
            #slot_final_log_to_producer = log_stage("Final Response","System Aborted")
        #print(slot_msg)
        
    #print(f"Abort Value where we are setting salary details ====> {slot_abort}")
