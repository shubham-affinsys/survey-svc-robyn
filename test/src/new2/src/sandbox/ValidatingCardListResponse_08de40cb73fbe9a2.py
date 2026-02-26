def run():
    global slot_card_replacement_reason
    global slot_abort
    global slot_card_list
    global slot_msg
    global slot_user_card_dict
    global slot_available_cash_limit
    global slot_card_num
    global slot_picsum_product_type
    global slot_card_list_response
    global slot_card_list_response
    global slot_msg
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
    global slot_expiry_date
    global channel_id
    global slot_user_card_dict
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

    slot_card_replacement_reason = "RL"
    # slot_card_list_response = """<soapenv:Envelope
    # 	xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    # 	<env:Header
    # 		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    # 		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    # 		<wsa:Action>http://xmlns.soa.dib.ae/wsdl/CardService/getCardList</wsa:Action>
    # 		<wsa:MessageID>urn:b32dd662-3ff0-11ed-affe-0021f68ea719</wsa:MessageID>
    # 		<wsa:ReplyTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005uSzSXAjyDg^T_I9k3yf000jaq000rO9
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.FlowEventId
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">338216421
    # 				</instra:tracking.FlowEventId>
    # 				<instra:tracking.FlowId
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">16271170
    # 				</instra:tracking.FlowId>
    # 				<instra:tracking.CorrelationFlowId
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OE9B^OwDg^T_I9w0yf1ZBm2v0007e^
    # 				</instra:tracking.CorrelationFlowId>
    # 				<instra:tracking.quiescing.SCAEntityId
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">11365
    # 				</instra:tracking.quiescing.SCAEntityId>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:ReplyTo>
    # 		<wsa:FaultTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 		</wsa:FaultTo>
    # 	</env:Header>
    # 	<env:Body
    # 		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    # 		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    # 		<RetrieveResponse
    # 			xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/RetrieveCardInfo"
    # 			xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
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
    # 					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1664453850557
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
    # 									<ns3:CardNumber>NDU3ODI2MDExNTMzNTYwMA==</ns3:CardNumber>
    # 									<ns3:CardType>D</ns3:CardType>
    # 									<ns3:CardCategory>Debit Card</ns3:CardCategory>
    # 									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    # 									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    # 									<ns3:CardExpiryDate>072023</ns3:CardExpiryDate>
    # 									<ns3:CardPreviousExpiryDate>082020</ns3:CardPreviousExpiryDate>
    # 									<ns3:ActivationStatus>Active</ns3:ActivationStatus>
    # 									<ns3:ShadowAccountNumber>001520280360701</ns3:ShadowAccountNumber>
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
    # 								<ns3:ProductType>ELEC CHIP PLAT NONE PVT BANKING</ns3:ProductType>
    # 								<ns3:TotalPendingTransactionAmount/>
    # 								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    # 								<ns3:StatusReason>NM</ns3:StatusReason>
    # 								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    # 								<ns3:Reserved1>Y</ns3:Reserved1>
    # 								<ns3:TokenStatus/>
    # 							</ns3:DebitCreditDetails>
    # 							<ns3:DebitCreditDetails>
    # 								<ns3:TotalApprovedTransaction>23774.53</ns3:TotalApprovedTransaction>
    # 								<ns3:CardInformation>
    # 									<ns3:CardNumber>NDI0OTg1MDExMTU5MzYwNQ==</ns3:CardNumber>
    # 									<ns3:CardType>C</ns3:CardType>
    # 									<ns3:CardCategory>Credit Card</ns3:CardCategory>
    # 									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    # 									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    # 									<ns3:CardExpiryDate>112025</ns3:CardExpiryDate>
    # 									<ns3:CardPreviousExpiryDate>112020</ns3:CardPreviousExpiryDate>
    # 									<ns3:ActivationStatus>Active</ns3:ActivationStatus>
    # 									<ns3:ShadowAccountNumber>4200012803607000</ns3:ShadowAccountNumber>
    # 									<ns3:PrimaryCardNumber/>
    # 									<ns3:Supplimentary>1</ns3:Supplimentary>
    # 								</ns3:CardInformation>
    # 								<ns3:AvailableCashLimit>6953.02</ns3:AvailableCashLimit>
    # 								<ns3:AvailableCreditLimit>44917.44</ns3:AvailableCreditLimit>
    # 								<ns3:Billingaccount>0</ns3:Billingaccount>
    # 								<ns3:CashLimit>40000</ns3:CashLimit>
    # 								<ns3:LastStatementDate>2022-08-09</ns3:LastStatementDate>
    # 								<ns3:MinimumAmountDue>0</ns3:MinimumAmountDue>
    # 								<ns3:OutstandingBalance>23774.53</ns3:OutstandingBalance>
    # 								<ns3:PaymentDueDate>2022-09-03</ns3:PaymentDueDate>
    # 								<ns3:PaymentSinceLastStatement>40000</ns3:PaymentSinceLastStatement>
    # 								<ns3:TotalCreditLimit>40000</ns3:TotalCreditLimit>
    # 								<ns3:Redemmable>Y</ns3:Redemmable>
    # 								<ns3:ProductType>ISLAMIC CR_CHIP - GOLD</ns3:ProductType>
    # 								<ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
    # 								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    # 								<ns3:StatusReason>NM</ns3:StatusReason>
    # 								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    # 								<ns3:Reserved1>Y</ns3:Reserved1>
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
    slot_available_cash_limit = ""
    slot_card_num = ""
    slot_picsum_product_type = ""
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
                if (
                    x.get("CardInformation").get("CardType") == "D"
                    and x.get("CardInformation").get("CardStatus") == "BLOCKED CARD"
                ):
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
                        "expiry_date": x.get("CardInformation").get("CardExpiryDate"),
                    }
                    # print("card information return type", x.get("CardInformation"))

                    masked_card = str(
                        mask_card_numbers(
                            base64.b64decode(
                                x.get("CardInformation").get("CardNumber")
                            ).decode("utf-8")
                        )
                    )
                    product_type = slot_user_card_dict[card_num]["product_type"]
                    product_type = (
                        slot_user_card_dict[card_num]["product_type"]
                        if len(slot_user_card_dict[card_num]["product_type"]) < 15
                        else slot_user_card_dict[card_num]["product_type"][:12] + "..."
                    )
                    slot_card_list.append(
                        {
                            "title": product_type
                            + " ending with "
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
            slot_expiry_date = slot_user_card_dict[temp]["expiry_date"]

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
    # print("response_dict_card",response_dict_card)
