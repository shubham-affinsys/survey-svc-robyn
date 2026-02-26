def run():
    global slot_txn_completed
    global slot_msg
    global slot_card_num_tt
    global slot_submit_card_payment_response
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global channel_id
    global slot_txn_completed
    global slot_txn_reference_number
    global slot_card_name
    global slot_card_num_tt
    global slot_due_date
    global slot_picsum_data
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_card_num_tt
    global slot_card_name
    global slot_card_num_tt
    global slot_due_date
    global slot_txn_reference_number
    global slot_txn_reference_number
    global channel_id
    global slot_msg
    global slot_card_num
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_payment_amount_choice
    global slot_msg
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_payment_amount_choice
    global slot_acc_num
    global slot_user_card_dict
    global slot_user_card_choice
    global slot_card_name
    global slot_acc_num
    global slot_acc_num
    global slot_acc_num
    # # print(f"slot_submit_card_payment_response ===> {slot_submit_card_payment_response}")
    
    # slot_submit_card_payment_response="""<?xml version="1.0" encoding="UTF-8"?>
    # <soapenv:Envelope
    # 	xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    # 	<env:Header
    # 		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    # 		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    # 		<wsa:MessageID>urn:6B792480A1FA11ECAF58E73D2DE115F2</wsa:MessageID>
    # 		<wsa:ReplyTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">h51000fQ100000000
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.compositeInstanceCreatedTime
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-12T15:49:05.079+04:00
    # 				</instra:tracking.compositeInstanceCreatedTime>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:ReplyTo>
    # 		<wsa:FaultTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">h51000fQ100000000
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.compositeInstanceCreatedTime
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-12T15:49:05.079+04:00
    # 				</instra:tracking.compositeInstanceCreatedTime>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:FaultTo>
    # 	</env:Header>
    # 	<env:Body
    # 		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    # 		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    # 		<UpdateResponse
    # 			xmlns:ns15="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update"
    # 			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update">
    # 			<ns15:MessageResponseHeader>
    # 				<ns1:ServiceId
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0331
    # 				</ns1:ServiceId>
    # 				<ns1:ServiceRequestorId
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    # 				</ns1:ServiceRequestorId>
    # 				<ns1:ServiceProviderId
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">CCM
    # 				</ns1:ServiceProviderId>
    # 				<ns1:RequestID
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1646986356580533
    # 				</ns1:RequestID>
    # 				<Language
    # 					xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
    # 					<ns1:TimeStamp
    # 						xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220311
    # 					</ns1:TimeStamp>
    # 					<ns1:RequestLifeCycleStage
    # 						xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    # 					</ns1:RequestLifeCycleStage>
    # 					<ns1:MessageStatus
    # 						xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    # 					</ns1:MessageStatus>
    # 				</ns15:MessageResponseHeader>
    # 				<ns15:MessageResponseBody>
    # 					<ns15:ResponseDetails>
    # 						<ns15:ErrorCode>0</ns15:ErrorCode>
    # 						<ns15:TransactionRefNumber>1646986356580533</ns15:TransactionRefNumber>
    # 						<ns15:ErrorMessage>SUCCESS</ns15:ErrorMessage>
    # 					</ns15:ResponseDetails>
    # 				</ns15:MessageResponseBody>
    # 			</UpdateResponse>
    # 		</env:Body>
    # </soapenv:Envelope>
    # """
    
    
    
    import base64
    res = remove_namespace(slot_submit_card_payment_response)
    slot_txn_completed = "no"
    slot_msg = ""
    txn_details = {}
    slot_card_num_tt=""
    try:
        if "Envelope" in res:
            txn_details = res['Envelope']['Body']["UpdateResponse"]["MessageResponseBody"]
        else:
            txn_details = res["UpdateResponse"]["MessageResponseBody"]
        if "FaultDetails" in txn_details:
            slot_msg = "Unable to process your request as " + txn_details["FaultDetails"]["ErrorDescription"]
            #slot_final_log_to_producer = log_stage("Final Response","Card Payment Failed")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Card Payment API Failed")
            # print("slot_msg ===> ", slot_msg)
        else:
            # for x in temp:
            # product_type = x.get("ProductType") #x.get("CardInformation").get("ProductType","Prime Signature Credit Card")
            is_success = txn_details["ResponseDetails"]["ErrorCode"]
            if is_success == "0":
                product_logo = slot_user_card_dict[slot_user_card_choice]["card_type"].replace(" ","")
                if slot_user_card_dict[slot_user_card_choice]["card_type"].replace(" ","") not in CARD_TYPES.split(","):
                    product_logo = "DefaultImageCard"
                slot_txn_completed = "yes"
                # print("card payment done successfull...")
                slot_txn_reference_number = txn_details["ResponseDetails"]["TransactionRefNumber"]
                slot_card_name = slot_user_card_dict[slot_user_card_choice]["card_type"][:12] + "..."
                # slot_card_num_tt = str(mask_card_numbers(base64.b64decode(slot_card_num).decode('utf-8')))
                slot_card_num_tt = str(mask_card_numbers(slot_card_num))
                print("slot_card_num_tt",slot_card_num_tt)
                slot_due_date = slot_user_card_dict[slot_user_card_choice]["due_date"]
                slot_picsum_data = {
                  "success_message":"Your payment has been processed",
                  "logo": f"{MINIO_URL_INTERNAL}/files/picsum_assets/{product_logo}.png",
                  "logo_title": slot_card_name,
                  "logo_subtitle": slot_card_num_tt,
                  "currency":"AED",
                  "amount": customize_amount(slot_payment_amount_choice),
                  "due_on":slot_due_date,
                  "reference_no":slot_txn_reference_number
                  #"bank_charges": "AED 0.00"
                    }
                # import json
                # slot_picsum_data = json.dumps(slot_picsum_data)
                # print("Picsum data ====> ", slot_picsum_data)
                slot_msg = "Your card " + slot_card_name + " payment of AED " + customize_amount(slot_payment_amount_choice) + " is processed successfully with reference number " + slot_txn_reference_number
                # # print("Creating payload for picsum....")
                # slot_card_payment_success_picsum_request = {
                #             "client": "dib",
                #             "txn_template": "success_payment",
                #             "data": {
                #               "success_message":"Your payment has been processed",
                #               "logo": MINIO_URL_INTERNAL + "/files/ig9ccrl3a0djayyw4muydq/picsumicons/Emirates%20Skywards%20DIB%20Signature%20Credit%20Card.png",
                #               "logo_title": slot_card_name,
                #               "logo_subtitle":slot_due_date,
                #               "currency":"AED",
                #               "amount": customize_amount(slot_payment_amount_choice),
                #               "reference_no":slot_txn_reference_number,
                #               "bank_charges": "AED 0.00"
                #             }
                #         }
                # # print(f"slot_card_payment_success_picsum_request ======> {slot_card_payment_success_picsum_request}")
        
            else:
                # print("bill payment failed...")
                #slot_final_log_to_producer = log_stage("Final Response","Card Payment Failed")
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Card Payment API Failed")
                slot_msg = "Unable to process your request as " + txn_details["ResponseDetails"]["ErrorMessage"]
                if "closed" in slot_msg.lower():
                    slot_msg = "Unable to process your request as account " + slot_acc_num[:3] + "-" + slot_acc_num[3:6] + "-" + slot_acc_num[6:8]+"X"*5 +  "-" + slot_acc_num[-2:] + " has closed"
                # print("slot_msg ===> ", slot_msg)
        # print("txn_completed ===> ", slot_txn_completed)
        # print("slot_msg ===> ", slot_msg)
    except Exception as e:
        print("exception.... ", e)
        # print("slot_txn_completed ===> ", slot_txn_completed)
        slot_msg = "Unable to process your request. Please try after some time."
