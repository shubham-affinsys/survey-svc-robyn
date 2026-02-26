def run():
    global slot_abort
    global slot_card_list
    global slot_msg
    global slot_user_card_dict
    global slot_card_list_response
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_msg
    global slot_txn_log_to_producer
    global slot_len_user_card_dict
    global slot_user_card_dict
    global channel_id
    global slot_abort
    global slot_user_card_choice
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_final_log_to_producer
    global slot_msg
    global slot_logging_to_producer
    global slot_final_log_to_producer
    global slot_user_card_dict
    global slot_user_card_dict
    global channel_id
    global channel_id
    global channel_id
    global channel_id
    global slot_user_card_dict
    global slot_card_list
    global slot_card_list
    global slot_user_card_dict
    import json
    import base64

    # slot_card_list_response = """<?xml version="1.0" encoding="UTF-8"?>\n
    # <soapenv:Envelope
    # 	xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    # 	<env:Header
    # 		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    # 		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    # 		<wsa:MessageID>urn:E3570B70A1C311ECAF58E73D2DE115F2</wsa:MessageID>
    # 		<wsa:ReplyTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">j72000Kp100000000
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.compositeInstanceCreatedTime
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-12T09:18:44.147+04:00
    # 				</instra:tracking.compositeInstanceCreatedTime>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:ReplyTo>
    # 		<wsa:FaultTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">j72000Kp100000000
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.compositeInstanceCreatedTime
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-12T09:18:44.147+04:00
    # 				</instra:tracking.compositeInstanceCreatedTime>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:FaultTo>
    # 	</env:Header>
    # 	<env:Body
    # 		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    # 		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    # 		<RetrieveResponse
    # 			xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/RetrieveCardInfo"
    # 			xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve"
    # 			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve">
    # 			<ns5:MessageResponseHeader>
    # 				<ns1:ServiceId
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0701
    # 				</ns1:ServiceId>
    # 				<ns1:ServiceRequestorId
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    # 				</ns1:ServiceRequestorId>
    # 				<ns1:ServiceProviderId
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IVM
    # 				</ns1:ServiceProviderId>
    # 				<ns1:RequestID
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">123232323
    # 				</ns1:RequestID>
    # 				<Language
    # 					xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
    # 				</Language>
    # 				<ns1:TimeStamp
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
    # 					<ns1:RequestLifeCycleStage
    # 						xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    # 					</ns1:RequestLifeCycleStage>
    # 					<ns1:MessageStatus
    # 						xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    # 					</ns1:MessageStatus>
    # 				</ns5:MessageResponseHeader>
    # 				<ns5:MessageResponseBody>
    # 					<ns5:ResponseDetails>
    # 						<ns5:SourceCode/>
    # 						<ns5:ReturnValue>0</ns5:ReturnValue>
    # 						<ns3:CardData
    # 							xmlns:ns3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData">
    # 							<ns3:DebitCreditDetails>
    # 								<ns3:TotalApprovedTransaction/>
    # 								<ns3:CardInformation>
    # 									<ns3:CardNumber>NDU5MDQyMDcwMDY3MjE1NQ==</ns3:CardNumber>
    # 									<ns3:CardType>D</ns3:CardType>
    # 									<ns3:CardCategory>Debit Card</ns3:CardCategory>
    # 									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    # 									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    # 									<ns3:CardExpiryDate>052023</ns3:CardExpiryDate>
    # 									<ns3:CardPreviousExpiryDate>062018</ns3:CardPreviousExpiryDate>
    # 									<ns3:ActivationStatus>Active</ns3:ActivationStatus>
    # 									<ns3:ShadowAccountNumber>001520000515901</ns3:ShadowAccountNumber>
    # 									<ns3:PrimaryCardNumber/>
    # 									<ns3:Supplimentary>1</ns3:Supplimentary>
    # 								</ns3:CardInformation>
    # 								<ns3:AvailableCashLimit/>
    # 								<ns3:AvailableCreditLimit/>
    # 								<ns3:Billingaccount/>
    # 								<ns3:CashLimit/>
    # 								<ns3:LastStatementDate/>
    # 								<ns3:MinimumAmountDue/>
    # 								<ns3:OutstandingBalance/>
    # 								<ns3:PaymentDueDate/>
    # 								<ns3:PaymentSinceLastStatement/>
    # 								<ns3:TotalCreditLimit/>
    # 								<ns3:Redemmable>N</ns3:Redemmable>
    # 								<ns3:ProductType>VISA ELEC-CHIP PLATINUM DEBIT</ns3:ProductType>
    # 								<ns3:TotalPendingTransactionAmount/>
    # 								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    # 								<ns3:StatusReason>NM</ns3:StatusReason>
    # 								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    # 								<ns3:Reserved1>Y</ns3:Reserved1>
    # 								<ns3:TokenStatus/>
    # 							</ns3:DebitCreditDetails>
    # 							<ns3:DebitCreditDetails>
    # 								<ns3:TotalApprovedTransaction/>
    # 								<ns3:CardInformation>
    # 									<ns3:CardNumber>NDU5MDQyMDU4MDA3NjE1NA==</ns3:CardNumber>
    # 									<ns3:CardType>D</ns3:CardType>
    # 									<ns3:CardCategory>Debit Card</ns3:CardCategory>
    # 									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    # 									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    # 									<ns3:CardExpiryDate>052023</ns3:CardExpiryDate>
    # 									<ns3:CardPreviousExpiryDate>062018</ns3:CardPreviousExpiryDate>
    # 									<ns3:ActivationStatus>Active</ns3:ActivationStatus>
    # 									<ns3:ShadowAccountNumber>001580000515901</ns3:ShadowAccountNumber>
    # 									<ns3:PrimaryCardNumber/>
    # 									<ns3:Supplimentary>1</ns3:Supplimentary>
    # 								</ns3:CardInformation>
    # 								<ns3:AvailableCashLimit/>
    # 								<ns3:AvailableCreditLimit/>
    # 								<ns3:Billingaccount/>
    # 								<ns3:CashLimit/>
    # 								<ns3:LastStatementDate/>
    # 								<ns3:MinimumAmountDue/>
    # 								<ns3:OutstandingBalance/>
    # 								<ns3:PaymentDueDate/>
    # 								<ns3:PaymentSinceLastStatement/>
    # 								<ns3:TotalCreditLimit/>
    # 								<ns3:Redemmable>N</ns3:Redemmable>
    # 								<ns3:ProductType>VISA ELEC-CHIP PLATINUM DEBIT</ns3:ProductType>
    # 								<ns3:TotalPendingTransactionAmount/>
    # 								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    # 								<ns3:StatusReason>NM</ns3:StatusReason>
    # 								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    # 								<ns3:Reserved1>Y</ns3:Reserved1>
    # 								<ns3:TokenStatus/>
    # 							</ns3:DebitCreditDetails>
    # 							<ns3:DebitCreditDetails>
    # 								<ns3:TotalApprovedTransaction>11091.36</ns3:TotalApprovedTransaction>
    # 								<ns3:CardInformation>
    # 									<ns3:CardNumber>NDI0OTg0MDk1MDE1MzE1Nw==</ns3:CardNumber>
    # 									<ns3:CardType>C</ns3:CardType>
    # 									<ns3:CardCategory>Credit Card</ns3:CardCategory>
    # 									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    # 									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    # 									<ns3:CardExpiryDate>102023</ns3:CardExpiryDate>
    # 									<ns3:CardPreviousExpiryDate>102019</ns3:CardPreviousExpiryDate>
    # 									<ns3:ActivationStatus>Active</ns3:ActivationStatus>
    # 									<ns3:ShadowAccountNumber>4200010005159000</ns3:ShadowAccountNumber>
    # 									<ns3:PrimaryCardNumber/>
    # 									<ns3:Supplimentary>1</ns3:Supplimentary>
    # 								</ns3:CardInformation>
    # 								<ns3:AvailableCashLimit>8000</ns3:AvailableCashLimit>
    # 								<ns3:AvailableCreditLimit>7998744.64</ns3:AvailableCreditLimit>
    # 								<ns3:Billingaccount>11091.36</ns3:Billingaccount>
    # 								<ns3:CashLimit>8000</ns3:CashLimit>
    # 								<ns3:LastStatementDate>2021-09-09</ns3:LastStatementDate>
    # 								<ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
    # 								<ns3:OutstandingBalance>-11091.36</ns3:OutstandingBalance>
    # 								<ns3:PaymentDueDate>2021-10-04</ns3:PaymentDueDate>
    # 								<ns3:PaymentSinceLastStatement>8000000</ns3:PaymentSinceLastStatement>
    # 								<ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
    # 								<ns3:Redemmable>Y</ns3:Redemmable>
    # 								<ns3:ProductType>ISLAMIC CR_CHIP - CLASSIC</ns3:ProductType>
    # 								<ns3:TotalPendingTransactionAmount>164</ns3:TotalPendingTransactionAmount>
    # 								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    # 								<ns3:StatusReason>NM</ns3:StatusReason>
    # 								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    # 								<ns3:Reserved1>Y</ns3:Reserved1>
    # 								<ns3:TokenStatus/>
    # 							</ns3:DebitCreditDetails>
    # 							<ns3:DebitCreditDetails>
    # 								<ns3:TotalApprovedTransaction>11091.36</ns3:TotalApprovedTransaction>
    # 								<ns3:CardInformation>
    # 									<ns3:CardNumber>NTU2Njc3ODg5OTA5ODc2NQ==</ns3:CardNumber>
    # 									<ns3:CardType>C</ns3:CardType>
    # 									<ns3:CardCategory>Credit Card</ns3:CardCategory>
    # 									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    # 									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    # 									<ns3:CardExpiryDate>102023</ns3:CardExpiryDate>
    # 									<ns3:CardPreviousExpiryDate>102019</ns3:CardPreviousExpiryDate>
    # 									<ns3:ActivationStatus>Active</ns3:ActivationStatus>
    # 									<ns3:ShadowAccountNumber>4200010005159000</ns3:ShadowAccountNumber>
    # 									<ns3:PrimaryCardNumber/>
    # 									<ns3:Supplimentary>1</ns3:Supplimentary>
    # 								</ns3:CardInformation>
    # 								<ns3:AvailableCashLimit>8000</ns3:AvailableCashLimit>
    # 								<ns3:AvailableCreditLimit>7998744.64</ns3:AvailableCreditLimit>
    # 								<ns3:Billingaccount>11091.36</ns3:Billingaccount>
    # 								<ns3:CashLimit>8000</ns3:CashLimit>
    # 								<ns3:LastStatementDate>2021-09-09</ns3:LastStatementDate>
    # 								<ns3:MinimumAmountDue>3951.74</ns3:MinimumAmountDue>
    # 								<ns3:OutstandingBalance>11091.36</ns3:OutstandingBalance>
    # 								<ns3:PaymentDueDate>2021-10-04</ns3:PaymentDueDate>
    # 								<ns3:PaymentSinceLastStatement>8000000</ns3:PaymentSinceLastStatement>
    # 								<ns3:TotalCreditLimit>10000</ns3:TotalCreditLimit>
    # 								<ns3:Redemmable>Y</ns3:Redemmable>
    # 								<ns3:ProductType>ISLAMIC CR_CHIP - CLASSIC</ns3:ProductType>
    # 								<ns3:TotalPendingTransactionAmount>164</ns3:TotalPendingTransactionAmount>
    # 								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    # 								<ns3:StatusReason>NM</ns3:StatusReason>
    # 								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    # 								<ns3:Reserved1>Y</ns3:Reserved1>
    # 								<ns3:TokenStatus/>
    # 							</ns3:DebitCreditDetails>
    # 							<ns3:DebitCreditDetails>
    # 								<ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
    # 								<ns3:CardInformation>
    # 									<ns3:CardNumber>NDEwNTIxMDAwMjI0NjE1Ng==</ns3:CardNumber>
    # 									<ns3:CardType>C</ns3:CardType>
    # 									<ns3:CardCategory>Internet Card</ns3:CardCategory>
    # 									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    # 									<ns3:CardStatus>BLOCKED CARD</ns3:CardStatus>
    # 									<ns3:CardExpiryDate>102023</ns3:CardExpiryDate>
    # 									<ns3:CardPreviousExpiryDate>102019</ns3:CardPreviousExpiryDate>
    # 									<ns3:ActivationStatus>InActive</ns3:ActivationStatus>
    # 									<ns3:ShadowAccountNumber>4200010005159001</ns3:ShadowAccountNumber>
    # 									<ns3:PrimaryCardNumber>4249840106201157</ns3:PrimaryCardNumber>
    # 									<ns3:Supplimentary>0</ns3:Supplimentary>
    # 								</ns3:CardInformation>
    # 								<ns3:AvailableCashLimit>1600</ns3:AvailableCashLimit>
    # 								<ns3:AvailableCreditLimit>2000</ns3:AvailableCreditLimit>
    # 								<ns3:Billingaccount/>
    # 								<ns3:CashLimit>1600</ns3:CashLimit>
    # 								<ns3:LastStatementDate>2021-09-09</ns3:LastStatementDate>
    # 								<ns3:MinimumAmountDue/>
    # 								<ns3:OutstandingBalance>0</ns3:OutstandingBalance>
    # 								<ns3:PaymentDueDate/>
    # 								<ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
    # 								<ns3:TotalCreditLimit>2000</ns3:TotalCreditLimit>
    # 								<ns3:Redemmable>N</ns3:Redemmable>
    # 								<ns3:ProductType>INTERNET - VISA CARD</ns3:ProductType>
    # 								<ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
    # 								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    # 								<ns3:StatusReason>P3</ns3:StatusReason>
    # 								<ns3:StatusDescription>DELINQUENT - PERMANENT BLOCK</ns3:StatusDescription>
    # 								<ns3:Reserved1>N</ns3:Reserved1>
    # 								<ns3:TokenStatus/>
    # 							</ns3:DebitCreditDetails>
    # 						</ns3:CardData>
    # 					</ns5:ResponseDetails>
    # 				</ns5:MessageResponseBody>
    # 			</RetrieveResponse>
    # 		</env:Body>
    # 	</soapenv:Envelope>"""
    response_dict_card = xml_to_dict(slot_card_list_response)
    # print(json.dumps(response_dict_card, indent=4))
    slot_abort = "yes"
    slot_card_list = []
    slot_msg = ""
    slot_user_card_dict = {}

    if get_value_of(response_dict_card, "FaultDetails").get("ErrorCode"):
        temp_msg = get_value_of(response_dict_card, "ErrorDescription")
        if "does not have" in temp_msg:
            slot_msg = "You don't have any DIB Credit Card."
            # slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Cards Found")
            # slot_final_log_to_producer = log_stage("Final Response","User Aborted")
            slot_txn_log_to_producer = log_stage(
                "Final Response",
                "Goal Not Completed",
                "Validation Failure: No Cards Found",
            )
        else:
            slot_msg = "Unable to process your request as " + temp_msg
            # slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Cards List API Failed")
            # slot_final_log_to_producer = log_stage("Final Response","System Aborted")
            slot_txn_log_to_producer = log_stage(
                "Final Response", "System Aborted", "Get Card List API Failed"
            )

    elif get_value_of(response_dict_card, "DebitCreditDetails"):
        # print("debugging for credit card...")
        # print("Type ... ", type(get_value_of(response_dict_card,"DebitCreditDetails")))
        if type(get_value_of(response_dict_card, "DebitCreditDetails")) != list:
            # print("details ===> ", get_value_of(response_dict_card,"DebitCreditDetails"))
            tempp = []
            tempp.append(get_value_of(response_dict_card, "DebitCreditDetails"))
        else:
            tempp = get_value_of(response_dict_card, "DebitCreditDetails")
        # print("temppp ==> ", tempp)
        for x in tempp:
            # print("x in temppp =====> ", x.get("CardInformation"))
            if x.get("CardInformation") == None:
                temp_msg = response_dict_card["Envelope"]["Body"]["RetrieveResponse"][
                    "MessageResponseBody"
                ]["ResponseDetails"]["ErrorMessage"]
                # print("Temp message ===> ", temp_msg)
                if "does not have" in temp_msg:
                    slot_msg = "You don't have any DIB Credit Card."
                    slot_txn_log_to_producer = log_stage(
                        "Fetch Transaction Data", "No Cards Found"
                    )
                    slot_final_log_to_producer = log_stage(
                        "Final Response", "User Aborted"
                    )
                else:
                    slot_msg = "Unable to process your request as " + temp_msg
                    slot_logging_to_producer = log_stage(
                        "Fetch Transaction Data", "Cards List API Failed"
                    )
                    slot_final_log_to_producer = log_stage(
                        "Final Response", "System Aborted"
                    )
                break
            else:
                if (
                    x.get("CardInformation").get("CardType") == "C"
                    and x.get("CardInformation").get("CardStatus") == "NORMAL CARD"
                    and x.get("CardInformation").get("ActivationStatus") == "Active"
                ):
                    temp_type = x.get("ProductType")
                    # print("Card info ===> ", x)
                    outstanding_amount = ""
                    dues = "yes"
                    if x.get("Billingaccount"):
                        outstanding_amount = x.get("Billingaccount")
                        dues = "no" if float(x.get("Billingaccount")) == 0.0 else "yes"
                        dues = "no" if "-" in x.get("Billingaccount") else "yes"
                    else:
                        outstanding_amount = "0.0"
                        dues = "no"

                    slot_user_card_dict[
                        str(
                            base64.b64decode(x.get("CardInformation").get("CardNumber"))
                        )[2:-1]
                    ] = {
                        "card_num": str(
                            base64.b64decode(x.get("CardInformation").get("CardNumber"))
                        )[2:-1],
                        "due_date": (
                            datetime.strptime(
                                x.get("PaymentDueDate"), "%Y-%m-%d"
                            ).strftime("%d/%m/%Y")
                            if x.get("PaymentDueDate")
                            else "-"
                        ),
                        "outstanding_amt": outstanding_amount,
                        "minimum_amt": x.get("MinimumAmountDue"),
                        "base64": x.get("CardInformation").get("CardNumber"),
                        "dues": dues,
                        "card_type": temp_type,
                    }
                    slot_card_list.append(
                        {
                            "title": temp_type[:12]
                            + "...ending with *XX-"
                            + str(
                                base64.b64decode(
                                    x.get("CardInformation").get("CardNumber")
                                )
                            )[2:-1][-4:]
                            + "*",
                            "payload": str(
                                base64.b64decode(
                                    x.get("CardInformation").get("CardNumber")
                                )
                            )[2:-1],
                            "type": "payload",
                        }
                    )
                else:
                    # print("skipping card....")
                    # print("CardType ===> ", x.get("CardInformation").get("CardType"))
                    # print("CardStatus ===> ", x.get("CardInformation").get("CardStatus"))
                    # print("ActivationStatus ===> ", x.get("CardInformation").get("ActivationStatus"))
                    pass

                slot_len_user_card_dict = len(slot_user_card_dict)
                # print(f"User cards count ===> {slot_len_user_card_dict}")
        if len(slot_user_card_dict) == 0:
            slot_msg = "You don't have any DIB Credit Card."
            # slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Cards Found")
            # slot_final_log_to_producer = log_stage("Final Response","User Aborted")
            slot_txn_log_to_producer = log_stage(
                "Final Response",
                "Goal Not Completed",
                "Validation Failure: No Cards Found",
            )

        elif len(slot_user_card_dict) == 1:
            slot_abort = "no"
            # print("user has one card... setting details..")
            slot_user_card_choice = list(slot_user_card_dict.keys())[0]
        else:
            slot_abort = "no"
            slot_card_list.extend(
                [
                    {
                        "title": "Go Back",
                        "description": "",
                        "payload": "submenu",
                        "type": "payload",
                    },
                    {
                        "title": "Main Menu",
                        "description": "",
                        "payload": "menu",
                        "type": "payload",
                    },
                ]
            )
            # print("user has multiple cards.. ask user to select one..")

    # print("slot cards list",slot_card_list)
    # print("user cards dictionary",slot_user_card_dict)
    # print("response_dict_card",response_dict_card)
