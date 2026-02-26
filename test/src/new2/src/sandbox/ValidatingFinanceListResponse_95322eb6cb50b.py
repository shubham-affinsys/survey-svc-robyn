def run():
    global slot_user_loan_type
    global slot_skip_loans_type_input
    global slot_loan_selected
    global slot_abort
    global slot_acc_list
    global slot_msg
    global slot_user_acc_dict
    global slot_home_finance_accounts
    global slot_personal_finance_accounts
    global slot_auto_finance_accounts
    global slot_loan_details
    global slot_loan_type_buttons
    global slot_loan_type
    global slot_get_finance_accounts_response
    global slot_user_acc_dict
    global slot_loan_details
    global slot_msg
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_skip_loans_type_input
    global slot_loan_due_ccy
    global slot_loan_due_amount
    global slot_loan_due_date
    global slot_user_loan_type
    global slot_loan_number
    global slot_msg
    global slot_txn_log_to_producer
    global slot_loan_details
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_abort
    global slot_loan_selected
    global slot_skip_loans_type_input
    global slot_loan_number
    global slot_loan_details
    global slot_abort
    global slot_loan_selected
    global slot_abort
    global slot_loan_selected
    global slot_skip_loans_type_input
    global slot_loan_type
    global slot_skip_loans_type_input
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global channel_id
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_msg
    global slot_user_acc_dict
    global slot_loan_type_buttons
    global slot_home_finance_accounts
    global slot_personal_finance_accounts
    global slot_auto_finance_accounts
    global slot_user_acc_dict
    from collections import OrderedDict
    import lxml
    slot_user_loan_type = ""
    slot_skip_loans_type_input = "false"
    LOAN_TYPES = {
    "HF41": "Home Finance",
    "HF42": "Home Finance",
    "HF43": "Home Finance",
    "HF44": "Home Finance",
    "HF45": "Home Finance",
    "HF46": "Home Finance",
    "HF47": "Home Finance",
    "HF49": "Home Finance",
    "NB21": "Home Finance",
    "NB22": "Home Finance",
    "NB23": "Home Finance",
    "NB24": "Home Finance",
    "NB25": "Home Finance",
    "NB26": "Home Finance",
    "NB27": "Home Finance",
    "HF52": "Home Finance",
    "MO51": "Home Finance",
    "MO52": "Home Finance",
    "MO53": "Home Finance",
    "MO54": "Home Finance",
    "MO81": "Personal Finance",
    "MO82": "Personal Finance",
    "MO44": "Personal Finance",
    "MO56": "Personal Finance",
    "MO59": "Personal Finance",
    "MO60": "Personal Finance",
    "MO62": "Personal Finance",
    "MO66": "Personal Finance",
    "MO67": "Personal Finance",
    "MO76": "Personal Finance",
    "MO68": "Personal Finance",
    "MO73": "Personal Finance",
    "MO76": "Personal Finance",
    "MO55": "Personal Finance",
    "MO56": "Personal Finance",
    "MO57": "Personal Finance",
    "MO58": "Personal Finance",
    "MO41": "Auto Finance",
    "MO42": "Auto Finance",
    "MO43": "Auto Finance",
    "MO55": "Auto Finance",
    }
    USER_LOAN_TYPES = set()
    slot_loan_selected = "yes"
    # response_dict_accounts=xml_to_dict(slot_get_finance_accounts_response)
    # print(json.dumps(response_dict_accounts, indent=4))
    slot_abort = "yes"
    slot_acc_list=[]
    slot_msg = ""
    slot_user_acc_dict = {}
    slot_home_finance_accounts = []
    slot_personal_finance_accounts = []
    slot_auto_finance_accounts = []
    slot_loan_details ={}
    slot_loan_type_buttons = []
    slot_loan_type = ""
    # removing namespace from response..
    # slot_get_finance_accounts_response="""<?xml version="1.0" encoding="UTF-8"?>
    # <env:Envelope
    # 	xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
    # 	xmlns:wsa="http://www.w3.org/2005/08/addressing">
    # 	<env:Header>
    # 		<wsa:MessageID>urn:C8F8B7B0A1D211ECBFCF9527B33B82EF</wsa:MessageID>
    # 		<wsa:ReplyTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">LV0000S1200000000
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.compositeInstanceCreatedTime
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-12T11:05:22.606+04:00
    # 				</instra:tracking.compositeInstanceCreatedTime>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:ReplyTo>
    # 		<wsa:FaultTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">LV0000S1200000000
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.compositeInstanceCreatedTime
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2022-03-12T11:05:22.606+04:00
    # 				</instra:tracking.compositeInstanceCreatedTime>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:FaultTo>
    # 	</env:Header>
    # 	<env:Body>
    # 		<GetFinanceAccountListResponse
    # 			xmlns:ns59="http://xmlns.oracle.com/AccountServiceApplication/GetFinanceListServiceComposite/GetFinanceListBpel"
    # 			xmlns:ns58="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList"
    # 			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList">
    # 			<ns61:MessageHeader
    # 				xmlns:ns61="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    # 				<ns61:ServiceId>0311</ns61:ServiceId>
    # 				<ns61:ServiceRequestorId>DPA</ns61:ServiceRequestorId>
    # 				<ns61:ServiceProviderId>IBM</ns61:ServiceProviderId>
    # 				<ns61:RequestID>1647068722181219</ns61:RequestID>
    # 				<ns61:TimeStamp>20220312</ns61:TimeStamp>
    # 				<ns61:RequestLifeCycleStage>RESP</ns61:RequestLifeCycleStage>
    # 				<ns61:MessageStatus>Y</ns61:MessageStatus>
    # 			</ns61:MessageHeader>
    # 			<ns58:MessageResponseBody>
    # 				<ns60:FinanceAccountInformation
    # 					xmlns:ns60="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
    # 					<ns60:LoanDetailsContractSummary>
    # 						<ns60:FlexcubeContractRefNo>007MO66212080403</ns60:FlexcubeContractRefNo>
    # 						<ns60:ContractStatement>A</ns60:ContractStatement>
    # 						<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 						<ns60:UnitReferenceIdentifier>7699234</ns60:UnitReferenceIdentifier>
    # 						<ns60:BranchIdentifier>007</ns60:BranchIdentifier>
    # 						<ns60:ProductIdentifier>MO66</ns60:ProductIdentifier>
    # 						<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 						<ns60:AssetType>GOODS</ns60:AssetType>
    # 						<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 						<ns60:EventSequenceNo>11</ns60:EventSequenceNo>
    # 						<ns60:CPTY>0190068</ns60:CPTY>
    # 						<ns60:Amount>70000</ns60:Amount>
    # 						<ns60:Currency>AED</ns60:Currency>
    # 						<ns60:OriginalStartDate>20210712</ns60:OriginalStartDate>
    # 						<ns60:TransactionDate>20210727</ns60:TransactionDate>
    # 						<ns60:ValidityDate>20210724</ns60:ValidityDate>
    # 						<ns60:MaturityType>F</ns60:MaturityType>
    # 						<ns60:MaturityDate>20250811</ns60:MaturityDate>
    # 						<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 						<ns60:Tenor>1479</ns60:Tenor>
    # 						<ns60:DefaultAccountIdentifier>030520019006801</ns60:DefaultAccountIdentifier>
    # 						<ns60:DefaultAccountBranchIdentifier>030</ns60:DefaultAccountBranchIdentifier>
    # 						<ns60:TransactionDescription/>
    # 						<ns60:EventCode>ACCR</ns60:EventCode>
    # 						<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 						<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 						<ns60:SettlementDebitAccountIdentifier>030520019006801</ns60:SettlementDebitAccountIdentifier>
    # 						<ns60:DefaultSettlementBranchIdentifier>030</ns60:DefaultSettlementBranchIdentifier>
    # 						<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 						<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 						<ns60:DisbursedAmount>70000</ns60:DisbursedAmount>
    # 						<ns60:OutstandingBalanceAmount>86458</ns60:OutstandingBalanceAmount>
    # 						<ns60:NextPaymentAmount>1880</ns60:NextPaymentAmount>
    # 						<ns60:NextPaymentDate>11-NOV-2021</ns60:NextPaymentDate>
    # 						<ns60:Prepay>
    # 							<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 						</ns60:Prepay>
    # 					</ns60:LoanDetailsContractSummary>
    # 					<ns60:LoanDetailsContractSummary>
    # 						<ns60:FlexcubeContractRefNo>007MO66212089403</ns60:FlexcubeContractRefNo>
    # 						<ns60:ContractStatement>A</ns60:ContractStatement>
    # 						<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 						<ns60:UnitReferenceIdentifier>7699234</ns60:UnitReferenceIdentifier>
    # 						<ns60:BranchIdentifier>007</ns60:BranchIdentifier>
    # 						<ns60:ProductIdentifier>HF45</ns60:ProductIdentifier>
    # 						<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 						<ns60:AssetType>GOODS</ns60:AssetType>
    # 						<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 						<ns60:EventSequenceNo>11</ns60:EventSequenceNo>
    # 						<ns60:CPTY>0190068</ns60:CPTY>
    # 						<ns60:Amount>70000</ns60:Amount>
    # 						<ns60:Currency>AED</ns60:Currency>
    # 						<ns60:OriginalStartDate>20210712</ns60:OriginalStartDate>
    # 						<ns60:TransactionDate>20210727</ns60:TransactionDate>
    # 						<ns60:ValidityDate>20210724</ns60:ValidityDate>
    # 						<ns60:MaturityType>F</ns60:MaturityType>
    # 						<ns60:MaturityDate>20250811</ns60:MaturityDate>
    # 						<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 						<ns60:Tenor>1479</ns60:Tenor>
    # 						<ns60:DefaultAccountIdentifier>030520019006801</ns60:DefaultAccountIdentifier>
    # 						<ns60:DefaultAccountBranchIdentifier>030</ns60:DefaultAccountBranchIdentifier>
    # 						<ns60:TransactionDescription/>
    # 						<ns60:EventCode>ACCR</ns60:EventCode>
    # 						<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 						<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 						<ns60:SettlementDebitAccountIdentifier>030520019006801</ns60:SettlementDebitAccountIdentifier>
    # 						<ns60:DefaultSettlementBranchIdentifier>030</ns60:DefaultSettlementBranchIdentifier>
    # 						<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 						<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 						<ns60:DisbursedAmount>70000</ns60:DisbursedAmount>
    # 						<ns60:OutstandingBalanceAmount>86458</ns60:OutstandingBalanceAmount>
    # 						<ns60:NextPaymentAmount>1880</ns60:NextPaymentAmount>
    # 						<ns60:NextPaymentDate>11-NOV-2021</ns60:NextPaymentDate>
    # 						<ns60:Prepay>
    # 							<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 						</ns60:Prepay>
    # 					</ns60:LoanDetailsContractSummary>
    # 					<ns60:LoanDetailsContractSummary>
    # 						<ns60:FlexcubeContractRefNo>007MO66212080803</ns60:FlexcubeContractRefNo>
    # 						<ns60:ContractStatement>A</ns60:ContractStatement>
    # 						<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 						<ns60:UnitReferenceIdentifier>7699234</ns60:UnitReferenceIdentifier>
    # 						<ns60:BranchIdentifier>007</ns60:BranchIdentifier>
    # 						<ns60:ProductIdentifier>HF45</ns60:ProductIdentifier>
    # 						<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 						<ns60:AssetType>GOODS</ns60:AssetType>
    # 						<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 						<ns60:EventSequenceNo>11</ns60:EventSequenceNo>
    # 						<ns60:CPTY>0190068</ns60:CPTY>
    # 						<ns60:Amount>70000</ns60:Amount>
    # 						<ns60:Currency>AED</ns60:Currency>
    # 						<ns60:OriginalStartDate>20210712</ns60:OriginalStartDate>
    # 						<ns60:TransactionDate>20210727</ns60:TransactionDate>
    # 						<ns60:ValidityDate>20210724</ns60:ValidityDate>
    # 						<ns60:MaturityType>F</ns60:MaturityType>
    # 						<ns60:MaturityDate>20250811</ns60:MaturityDate>
    # 						<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 						<ns60:Tenor>1479</ns60:Tenor>
    # 						<ns60:DefaultAccountIdentifier>030520019006801</ns60:DefaultAccountIdentifier>
    # 						<ns60:DefaultAccountBranchIdentifier>030</ns60:DefaultAccountBranchIdentifier>
    # 						<ns60:TransactionDescription/>
    # 						<ns60:EventCode>ACCR</ns60:EventCode>
    # 						<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 						<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 						<ns60:SettlementDebitAccountIdentifier>030520019006801</ns60:SettlementDebitAccountIdentifier>
    # 						<ns60:DefaultSettlementBranchIdentifier>030</ns60:DefaultSettlementBranchIdentifier>
    # 						<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 						<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 						<ns60:DisbursedAmount>70000</ns60:DisbursedAmount>
    # 						<ns60:OutstandingBalanceAmount>86458</ns60:OutstandingBalanceAmount>
    # 						<ns60:NextPaymentAmount>1880</ns60:NextPaymentAmount>
    # 						<ns60:NextPaymentDate>11-NOV-2021</ns60:NextPaymentDate>
    # 						<ns60:Prepay>
    # 							<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 						</ns60:Prepay>
    # 					</ns60:LoanDetailsContractSummary>
    # 				</ns60:FinanceAccountInformation>
    # 				<ns58:TransactionInformation>
    # 					<ns58:TransactionReference>DAP1647068722181</ns58:TransactionReference>
    # 					<ns58:TransactionFlag>S</ns58:TransactionFlag>
    # 				</ns58:TransactionInformation>
    # 			</ns58:MessageResponseBody>
    # 		</GetFinanceAccountListResponse>
    # 	</env:Body>
    # </env:Envelope>"""
    
    temp_response_dict_accounts = remove_namespace(slot_get_finance_accounts_response)
    #print("***********************************************")
    response_dict_accounts = {}
    response_dict_accounts = temp_response_dict_accounts["Envelope"]["Body"]["GetFinanceAccountListResponse"]["MessageResponseBody"]
    #print("checking loans response....")
    
    if response_dict_accounts['TransactionInformation']['TransactionFlag'] == "S":
        if type(response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']) == OrderedDict:
            #print("single loan account....")
            loan_details = response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']
            if loan_details["ProductIdentifier"].strip() in LOAN_TYPES:
                slot_loan_details = {
                        "acc_num": loan_details['FlexcubeContractRefNo'],
                        "date": loan_details['NextPaymentDate'],
                        "amount": loan_details['NextPaymentAmount'],
                        "ccy": loan_details['Currency'],
                        "product_type": LOAN_TYPES[loan_details["ProductIdentifier"].strip()],
                        "product_code": loan_details["ProductIdentifier"].strip()
                        
                }
                slot_user_acc_dict = {
                        loan_details['FlexcubeContractRefNo']: {
                            "acc_num": loan_details['FlexcubeContractRefNo'],
                            "product_code": loan_details["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[loan_details["ProductIdentifier"].strip()],
                            "date": loan_details['NextPaymentDate'],
                            "amount": loan_details['NextPaymentAmount'],
                            "ccy": loan_details['Currency']
                        }
                }
            else:
                # slot_msg = "Oops! invalid finance type. Transaction aborted."
                # slot_abort = "yes"
                pass
        else:
            #print("Multiple loans ================>")
            for account in response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']:
                if account["ProductIdentifier"].strip() in LOAN_TYPES:
                        USER_LOAN_TYPES.add(LOAN_TYPES[account["ProductIdentifier"].strip()])
                        slot_user_acc_dict[account["FlexcubeContractRefNo"]] = {
                            "acc_num": account["FlexcubeContractRefNo"],
                            "product_code": account["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[account["ProductIdentifier"].strip()],
                            "date": account["NextPaymentDate"],
                            "amount": account["NextPaymentAmount"],
                            "ccy": account["Currency"]
                        }
                else:
                    # slot_msg = "Oops! invalid finance type. Transaction aborted"
                    # slot_abort = "yes"
                    pass
        #print("Loans dict ==============> ", slot_user_acc_dict)
        if len(slot_user_acc_dict) == 0:
            slot_abort = "yes"
            slot_msg = "You don't have any Finance in DIB"
        elif len(slot_user_acc_dict) == 1:
            slot_abort = "no"
            slot_loan_selected = "yes"
            slot_skip_loans_type_input= "true"
            #print("setting loan numbers, amount, date etc...")
            loan_number = slot_user_acc_dict[list(slot_user_acc_dict.keys())[0]]
            #print(f'loan number: {loan_number} of type {type(loan_number)}')
            slot_loan_number = loan_number
            slot_loan_details = {
                "acc_num": loan_number["acc_num"],
                "date": loan_number['date'],
                "amount": loan_number['amount'],
                "ccy": loan_number['ccy'],
                "product_type": loan_number['product_type']
            }
        else:
            slot_abort = "no"
            slot_loan_selected = "no"
        
        if slot_abort == "no" and slot_loan_selected == "no":
            for item in USER_LOAN_TYPES:
                slot_loan_type_buttons.append({
                    "title": item,
                    "payload": item.lower()
                })
            
            if len(USER_LOAN_TYPES) == 1:
                slot_skip_loans_type_input = "true"
                slot_loan_type = list(USER_LOAN_TYPES)[0].lower()
            else:
                slot_skip_loans_type_input = "false"
        
        if slot_user_acc_dict:
            for k,v in slot_user_acc_dict.items():
                if v['product_type'] == "Home Finance":
                    slot_home_finance_accounts.append({
                        "title": k,
                        "payload": k.lower(),
                        "type": "payload",
                    })
                elif v['product_type'] == "Personal Finance":
                    slot_personal_finance_accounts.append({
                        "title": k,
                        "payload": k.lower(),
                        "type": "payload",
                    })
                else:
                    slot_auto_finance_accounts.append({
                        "title": k,
                        "payload": k.lower(),
                        "type": "payload",
                    })
        if slot_loan_details:
            slot_skip_loans_type_input = "true"
            slot_loan_due_ccy = slot_loan_details["ccy"]
            slot_loan_due_amount = slot_loan_details["amount"]
            slot_loan_due_date = slot_loan_details["date"]
            slot_user_loan_type = slot_loan_details["product_type"]
            slot_loan_number = slot_loan_details["acc_num"]
    else:
        slot_msg = response_dict_accounts['FaultDetails']['ErrorDescription']
        if "no " in slot_msg.lower():
            slot_msg = "You don't have any Finance in DIB"
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Finance Account Found")
        slot_abort = "yes"
    #print("slot acc list =========> ",slot_user_acc_dict)
    #print("slot slot_personal_finance_accounts ===> ", slot_personal_finance_accounts)
    #print("slot_skip_loans_type_input ====> ", slot_skip_loans_type_input)
    
