def run():
    global slot_bypass_0701
    global slot_abort
    global slot_card_list
    global slot_msg
    global slot_card_found
    global slot_card_list_response
    global slot_card_list_response
    global slot_abort
    global slot_card_found
    global slot_abort
    global slot_msg
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_abort
    global slot_abort
    global slot_user_has_credit_card
    global slot_card_list
    global slot_card_list
    if slot_bypass_0701:
        slot_card_list_response = """
        <soapenv:Envelope
    	xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    	<env:Header
    		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    		<wsa:Action>http://xmlns.soa.dib.ae/wsdl/CardService/getCardList</wsa:Action>
    		<wsa:MessageID>urn:5bacd47f-2d0a-11ee-b1e8-0021f68ea719</wsa:MessageID>
    		<wsa:ReplyTo>
    			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    			<wsa:ReferenceParameters>
    				<instra:tracking.ecid
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0060OMWfihlDg^T_I9k3yf002Wav000Dxi
    				</instra:tracking.ecid>
    				<instra:tracking.FlowEventId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">483219520
    				</instra:tracking.FlowEventId>
    				<instra:tracking.FlowId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">22649480
    				</instra:tracking.FlowId>
    				<instra:tracking.CorrelationFlowId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OaR2b96Dg^T_I9w0yf1^kOuW0002K4
    				</instra:tracking.CorrelationFlowId>
    				<instra:tracking.quiescing.SCAEntityId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">1760120
    				</instra:tracking.quiescing.SCAEntityId>
    			</wsa:ReferenceParameters>
    		</wsa:ReplyTo>
    		<wsa:FaultTo>
    			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    		</wsa:FaultTo>
    	</env:Header>
    	<env:Body
    		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    		<RetrieveResponse
    			xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/RetrieveCardInfo"
    			xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
    			xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve"
    			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve">
    			<ns5:MessageResponseHeader>
    				<ns1:ServiceId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0701
    				</ns1:ServiceId>
    				<ns1:ServiceRequestorId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    				</ns1:ServiceRequestorId>
    				<ns1:ServiceProviderId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IVM
    				</ns1:ServiceProviderId>
    				<ns1:RequestID
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1690523298152
    				</ns1:RequestID>
    				<Language
    					xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
    				</Language>
    				<ns1:TimeStamp
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
    					<ns1:RequestLifeCycleStage
    						xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    					</ns1:RequestLifeCycleStage>
    					<ns1:MessageStatus
    						xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    					</ns1:MessageStatus>
    				</ns5:MessageResponseHeader>
    				<ns5:MessageResponseBody>
    					<ns5:ResponseDetails>
    						<ns5:SourceCode>DPASYSTEM</ns5:SourceCode>
    						<ns5:ReturnValue>0</ns5:ReturnValue>
    						<ns3:CardData
    							xmlns:ns3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData">
    							<ns3:DebitCreditDetails>
    								<ns3:TotalApprovedTransaction/>
    								<ns3:CardInformation>
    									<ns3:CardNumber>NDU3ODI2MDExNDI1NTY5Mg==</ns3:CardNumber>
    									<ns3:CardType>D</ns3:CardType>
    									<ns3:CardCategory>Debit Card</ns3:CardCategory>
    									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    									<ns3:CardExpiryDate>122023</ns3:CardExpiryDate>
    									<ns3:CardPreviousExpiryDate>122019</ns3:CardPreviousExpiryDate>
    									<ns3:ActivationStatus>InActive</ns3:ActivationStatus>
    									<ns3:ShadowAccountNumber>001520000334201</ns3:ShadowAccountNumber>
    									<ns3:PrimaryCardNumber>4578260114255692</ns3:PrimaryCardNumber>
    									<ns3:Supplimentary>0</ns3:Supplimentary>
    								</ns3:CardInformation>
    								<ns3:AvailableCashLimit/>
    								<ns3:AvailableCreditLimit/>
    								<ns3:Billingaccount/>
    								<ns3:CashLimit/>
    								<ns3:LastStatementDate/>
    								<ns3:MinimumAmountDue/>
    								<ns3:OutstandingBalance/>
    								<ns3:PaymentDueDate/>
    								<ns3:PaymentSinceLastStatement/>
    								<ns3:TotalCreditLimit/>
    								<ns3:Redemmable>N</ns3:Redemmable>
    								<ns3:ProductType>ELEC CHIP PLAT NONE PVT BANKING</ns3:ProductType>
    								<ns3:TotalPendingTransactionAmount/>
    								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    								<ns3:StatusReason>NM</ns3:StatusReason>
    								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    								<ns3:Reserved1>N</ns3:Reserved1>
    								<ns3:TokenStatus/>
    							</ns3:DebitCreditDetails>
    							<ns3:DebitCreditDetails>
    								<ns3:TotalApprovedTransaction>0</ns3:TotalApprovedTransaction>
    								<ns3:CardInformation>
    									<ns3:CardNumber>NDI2MTA1NTAwMDEwMzg0Ng==</ns3:CardNumber>
    									<ns3:CardType>C</ns3:CardType>
    									<ns3:CardCategory>Credit Card</ns3:CardCategory>
    									<ns3:EmbrossedName>TEST NAME</ns3:EmbrossedName>
    									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    									<ns3:CardExpiryDate>112027</ns3:CardExpiryDate>
    									<ns3:CardPreviousExpiryDate/>
    									<ns3:ActivationStatus>Active</ns3:ActivationStatus>
    									<ns3:ShadowAccountNumber>4200160003342000</ns3:ShadowAccountNumber>
    									<ns3:PrimaryCardNumber/>
    									<ns3:Supplimentary>1</ns3:Supplimentary>
    								</ns3:CardInformation>
    								<ns3:AvailableCashLimit>4800</ns3:AvailableCashLimit>
    								<ns3:AvailableCreditLimit>6000</ns3:AvailableCreditLimit>
    								<ns3:Billingaccount/>
    								<ns3:CashLimit>4800</ns3:CashLimit>
    								<ns3:LastStatementDate/>
    								<ns3:MinimumAmountDue/>
    								<ns3:OutstandingBalance>0</ns3:OutstandingBalance>
    								<ns3:PaymentDueDate/>
    								<ns3:PaymentSinceLastStatement>0</ns3:PaymentSinceLastStatement>
    								<ns3:TotalCreditLimit>6000</ns3:TotalCreditLimit>
    								<ns3:Redemmable>Y</ns3:Redemmable>
    								<ns3:ProductType>DED-COBRAND VISA REWARDS</ns3:ProductType>
    								<ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
    								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    								<ns3:StatusReason>NM</ns3:StatusReason>
    								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    								<ns3:Reserved1>Y</ns3:Reserved1>
    								<ns3:TokenStatus/>
    							</ns3:DebitCreditDetails>
    							<ns3:DebitCreditDetails>
    								<ns3:TotalApprovedTransaction/>
    								<ns3:CardInformation>
    									<ns3:CardNumber>NDU3ODI2MDExNDI1NTY5Mg==</ns3:CardNumber>
    									<ns3:CardType>C</ns3:CardType>
    									<ns3:CardCategory>Debit Card</ns3:CardCategory>
    									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    									<ns3:CardExpiryDate>122023</ns3:CardExpiryDate>
    									<ns3:CardPreviousExpiryDate>122019</ns3:CardPreviousExpiryDate>
    									<ns3:ActivationStatus>InActive</ns3:ActivationStatus>
    									<ns3:ShadowAccountNumber>001520000334201</ns3:ShadowAccountNumber>
    									<ns3:PrimaryCardNumber>4578260114255692</ns3:PrimaryCardNumber>
    									<ns3:Supplimentary>0</ns3:Supplimentary>
    								</ns3:CardInformation>
    								<ns3:AvailableCashLimit/>
    								<ns3:AvailableCreditLimit/>
    								<ns3:Billingaccount/>
    								<ns3:CashLimit/>
    								<ns3:LastStatementDate/>
    								<ns3:MinimumAmountDue/>
    								<ns3:OutstandingBalance/>
    								<ns3:PaymentDueDate/>
    								<ns3:PaymentSinceLastStatement/>
    								<ns3:TotalCreditLimit/>
    								<ns3:Redemmable>N</ns3:Redemmable>
    								<ns3:ProductType>EMIRATES</ns3:ProductType>
    								<ns3:TotalPendingTransactionAmount/>
    								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    								<ns3:StatusReason>NM</ns3:StatusReason>
    								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    								<ns3:Reserved1>N</ns3:Reserved1>
    								<ns3:TokenStatus/>
    							</ns3:DebitCreditDetails>
                                <ns3:DebitCreditDetails>
    								<ns3:TotalApprovedTransaction/>
    								<ns3:CardInformation>
    									<ns3:CardNumber>NDU3ODI2MDExNDI1NTY5Mg==</ns3:CardNumber>
    									<ns3:CardType>C</ns3:CardType>
    									<ns3:CardCategory>Debit Card</ns3:CardCategory>
    									<ns3:EmbrossedName>XXXXXXXXX</ns3:EmbrossedName>
    									<ns3:CardStatus>NORMAL CARD</ns3:CardStatus>
    									<ns3:CardExpiryDate>122023</ns3:CardExpiryDate>
    									<ns3:CardPreviousExpiryDate>122019</ns3:CardPreviousExpiryDate>
    									<ns3:ActivationStatus>InActive</ns3:ActivationStatus>
    									<ns3:ShadowAccountNumber>001520000334201</ns3:ShadowAccountNumber>
    									<ns3:PrimaryCardNumber>4578260114255692</ns3:PrimaryCardNumber>
    									<ns3:Supplimentary>0</ns3:Supplimentary>
    								</ns3:CardInformation>
    								<ns3:AvailableCashLimit/>
    								<ns3:AvailableCreditLimit/>
    								<ns3:Billingaccount/>
    								<ns3:CashLimit/>
    								<ns3:LastStatementDate/>
    								<ns3:MinimumAmountDue/>
    								<ns3:OutstandingBalance/>
    								<ns3:PaymentDueDate/>
    								<ns3:PaymentSinceLastStatement/>
    								<ns3:TotalCreditLimit/>
    								<ns3:Redemmable>N</ns3:Redemmable>
    								<ns3:ProductType>PRIME</ns3:ProductType>
    								<ns3:TotalPendingTransactionAmount/>
    								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    								<ns3:StatusReason>NM</ns3:StatusReason>
    								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    								<ns3:Reserved1>N</ns3:Reserved1>
    								<ns3:TokenStatus/>
    							</ns3:DebitCreditDetails>
    						</ns3:CardData>
    					</ns5:ResponseDetails>
    				</ns5:MessageResponseBody>
    			</RetrieveResponse>
    		</env:Body>
    	</soapenv:Envelope>
        """
    
    
    import json
    import base64
    
    response_dict_card = xml_to_dict(slot_card_list_response)
    slot_abort = "yes"
    slot_card_list = []
    slot_msg = ""
    
    if get_value_of(response_dict_card, "FaultDetails").get("ErrorCode"):
        temp_msg = get_value_of(response_dict_card, "ErrorDescription")
        if "does not have" in temp_msg:
            slot_abort = "no"
            slot_msg = "Unable to process your request. Please try after some time."
            # slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Cards Found")
        else:
            slot_msg = "Unable to process your request as " + temp_msg
            slot_txn_log_to_producer = log_stage( "Final Response", "System Aborted", "Get Card List API Failed"
            )
    
    elif get_value_of(response_dict_card, "DebitCreditDetails"):
        if type(get_value_of(response_dict_card, "DebitCreditDetails")) != list:
            tempp = []
            tempp.append(get_value_of(response_dict_card, "DebitCreditDetails"))
        else:
            tempp = get_value_of(
                response_dict_card, "DebitCreditDetails"
            )  # print("temppp ==> ", tempp)
        for x in tempp:
    
            if x.get("CardInformation") == None:
                pass
    
            else:
                if (
                    x.get("CardInformation").get("CardType") == "C"
                    and x.get("CardInformation").get("CardStatus") == "NORMAL CARD"
                    and x.get("CardInformation").get("ActivationStatus") == "Active"
                ):
                    temp_type = x.get("ProductType")
    
                    outstanding_amount = ""
                    dues = "yes"
                    if x.get("Billingaccount"):
                        outstanding_amount = x.get("Billingaccount")
                        dues = "no" if float(x.get("Billingaccount")) == 0.0 else "yes"
                        dues = "no" if "-" in x.get("Billingaccount") else "yes"
                    else:
                        outstanding_amount = "0.0"
                        dues = "no"
    
                    slot_card_list.append(
                        {
                            "id": str(
                                base64.b64decode(x.get("CardInformation").get("CardNumber")).decode("utf-8")
                            ),
                            "title": "Ending with XX-"
                            + str(
                                base64.b64decode(x.get("CardInformation").get("CardNumber")).decode("utf-8")
                            )[-4:],
                            "description": (
                                temp_type
                                if len(temp_type) <= 300
                                else temp_type[:296] + "..."
                            ),
                        }
                    )
                else:
                    pass
    
        if len(slot_card_list) == 0:
            slot_abort = "yes"
    
        else:
            slot_abort = "no"
            slot_user_has_credit_card = "yes"
    
    
    slot_card_found = "no"
    if slot_abort == "no":
        slot_card_found = "yes"
    
