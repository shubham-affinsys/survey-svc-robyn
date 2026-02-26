def run():
    global slot_loan_selected
    global slot_abort
    global slot_msg
    global slot_user_loans_dict
    global slot_user_loans_buttons
    global slot_loan_details
    global slot_loan_number
    global slot_loans_length
    global slot_get_finance_accounts_response
    global slot_user_loans_dict
    global slot_loan_details
    global slot_msg
    global slot_abort
    global slot_user_loans_dict
    global slot_user_loans_dict
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_final_log_to_producer
    global slot_loan_due_ccy
    global slot_loan_due_amount
    global slot_loan_due_date
    global slot_user_loan_type
    global slot_loan_number
    global slot_loan_start_date
    global slot_loan_maturity_date
    global slot_loan_outstanding_amount
    global slot_msg
    global slot_txn_log_to_producer
    global slot_final_log_to_producer
    global slot_txn_log_to_producer
    global slot_final_log_to_producer
    global slot_user_loans_dict
    global slot_user_loans_dict
    global channel_id
    global channel_id
    global slot_abort
    global slot_loan_selected
    global slot_loan_number
    global slot_loan_details
    global slot_abort
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global channel_id
    global channel_id
    global channel_id
    global channel_id
    global slot_user_loans_dict
    global slot_user_loans_dict
    global slot_user_loans_dict
    global slot_msg
    global slot_user_loans_dict
    global slot_user_loans_buttons
    global slot_user_loans_buttons
    global slot_user_loans_buttons
    global slot_user_loans_dict
    from collections import OrderedDict
    import lxml
    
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
    
    slot_loan_selected = "no"
    # response_dict_accounts=xml_to_dict(slot_get_finance_accounts_response)
    # # print(json.dumps(response_dict_accounts, indent=4))
    slot_abort = "yes"
    slot_msg = ""
    slot_user_loans_dict = {}
    slot_user_loans_buttons = []
    slot_loan_details ={}
    slot_loan_number = ""
    # slot_get_finance_accounts_response = """<?xml version="1.0" encoding="UTF-8"?>\n
    # <env:Envelope
    # 	xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
    # 	xmlns:wsa="http://www.w3.org/2005/08/addressing">
    # 	<env:Header>
    # 		<wsa:Action>http://xmlns.soa.dib.ae/wsdl/AccountService/GetFinanceAccountList</wsa:Action>
    # 		<wsa:MessageID>urn:db674019-5c1c-11ed-804a-0021f68ea719</wsa:MessageID>
    # 		<wsa:ReplyTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 			<wsa:ReferenceParameters>
    # 				<instra:tracking.ecid
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005vA4JrMAmDg^T_I9k3yf008ZV30002lB
    # 				</instra:tracking.ecid>
    # 				<instra:tracking.FlowEventId
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">373190258
    # 				</instra:tracking.FlowEventId>
    # 				<instra:tracking.FlowId
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">17398968
    # 				</instra:tracking.FlowId>
    # 				<instra:tracking.CorrelationFlowId
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OH1nxQ0Dg^T_I9w0yf1ZO_Zf00074h
    # 				</instra:tracking.CorrelationFlowId>
    # 				<instra:tracking.quiescing.SCAEntityId
    # 					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">10005
    # 				</instra:tracking.quiescing.SCAEntityId>
    # 			</wsa:ReferenceParameters>
    # 		</wsa:ReplyTo>
    # 		<wsa:FaultTo>
    # 			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    # 		</wsa:FaultTo>
    # 	</env:Header>
    # 	<env:Body>
    # 		<GetFinanceAccountListResponse
    # 			xmlns:ns59="http://xmlns.oracle.com/AccountServiceApplication/GetFinanceListServiceComposite/GetFinanceListBpel"
    # 			xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
    # 			xmlns:ns58="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList"
    # 			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList">
    # 			<ns61:MessageHeader
    # 				xmlns:ns61="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    # 				<ns61:ServiceId>0311</ns61:ServiceId>
    # 				<ns61:ServiceRequestorId>DPA</ns61:ServiceRequestorId>
    # 				<ns61:ServiceProviderId>IBM</ns61:ServiceProviderId>
    # 				<ns61:RequestID>DPA1667551450518</ns61:RequestID>
    # 				<ns61:TimeStamp>20221104</ns61:TimeStamp>
    # 				<ns61:RequestLifeCycleStage>RESP</ns61:RequestLifeCycleStage>
    # 				<ns61:MessageStatus>Y</ns61:MessageStatus>
    # 			</ns61:MessageHeader>
    # 			<ns58:MessageResponseBody>
    # 				<ns60:FinanceAccountInformation
    # 					xmlns:ns60="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
    # 					<ns60:LoanDetailsContractSummary>
    # 						<ns60:FlexcubeContractRefNo>XXXXXXX</ns60:FlexcubeContractRefNo>XXXXXXX
    # 						<ns60:ContractStatement>A</ns60:ContractStatement>
    # 						<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 						<ns60:UnitReferenceIdentifier>3468483</ns60:UnitReferenceIdentifier>
    # 						<ns60:BranchId>XXXXXXX</ns60:BranchId>XXXXXXX
    # 						<ns60:ProductIdentifier>XXXXXXX</ns60:ProductIdentifier>XXXXXXX
    # 						<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 						<ns60:AssetType>VEHIL</ns60:AssetType>
    # 						<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 						<ns60:EventSequenceNo>227</ns60:EventSequenceNo>
    # 						<ns60:CPTY>XXXXXXX</ns60:CPTY>XXXXXXX
    # 						<ns60:Amount>XXXXXXX</ns60:Amount>XXXXXXX
    # 						<ns60:Currency>XXXXXXX</ns60:Currency>XXXXXXX
    # 						<ns60:OriginalStartDate>20160817</ns60:OriginalStartDate>
    # 						<ns60:TransactionDate>XXXXXXX</ns60:TransactionDate>XXXXXXX
    # 						<ns60:ValidityDate>20160823</ns60:ValidityDate>
    # 						<ns60:MaturityType>F</ns60:MaturityType>
    # 						<ns60:MaturityDate>XXXXXXX</ns60:MaturityDate>XXXXXXX
    # 						<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 						<ns60:Tenor>XXXXXXX</ns60:Tenor>XXXXXXX
    # 						<ns60:DefaultAccountIdentifier>XXXXXXX</ns60:DefaultAccountIdentifier>XXXXXXX
    # 						<ns60:DefaultAccountBranchIdentifier>001</ns60:DefaultAccountBranchIdentifier>
    # 						<ns60:TransactionDescription>XXXXXXX
    # 							<ns60:EventCode>ACCR</ns60:EventCode>
    # 							<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 							<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 							<ns60:SettlementDebitAccountIdentifier>XXXXXXX</ns60:SettlementDebitAccountIdentifier>XXXXXXX
    # 							<ns60:DefaultSettlementBranchIdentifier>001</ns60:DefaultSettlementBranchIdentifier>
    # 							<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 							<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 							<ns60:DisbursedAmount>XXXXXXX</ns60:DisbursedAmount>XXXXXXX
    # 							<ns60:OutstandingBalance>XXXXXXX</ns60:OutstandingBalance>XXXXXXX
    # 							<ns60:NextPaymentAmount>XXXXXXX</ns60:NextPaymentAmount>XXXXXXX
    # 							<ns60:NextPaymentDate>XXXXXXX</ns60:NextPaymentDate>XXXXXXX
    # 							<ns60:Prepay>
    # 								<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 							</ns60:Prepay>
    # 						</ns60:LoanDetailsContractSummary>
    # 						<ns60:LoanDetailsContractSummary>
    # 							<ns60:FlexcubeContractRefNo>XXXXXXX</ns60:FlexcubeContractRefNo>XXXXXXX
    # 							<ns60:ContractStatement>A</ns60:ContractStatement>
    # 							<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 							<ns60:UnitReferenceIdentifier>5777415</ns60:UnitReferenceIdentifier>
    # 							<ns60:BranchId>XXXXXXX</ns60:BranchId>XXXXXXX
    # 							<ns60:ProductIdentifier>XXXXXXX</ns60:ProductIdentifier>XXXXXXX
    # 							<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 							<ns60:AssetType>VEHIL</ns60:AssetType>
    # 							<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 							<ns60:EventSequenceNo>103</ns60:EventSequenceNo>
    # 							<ns60:CPTY>XXXXXXX</ns60:CPTY>XXXXXXX
    # 							<ns60:Amount>XXXXXXX</ns60:Amount>XXXXXXX
    # 							<ns60:Currency>XXXXXXX</ns60:Currency>XXXXXXX
    # 							<ns60:OriginalStartDate>20190825</ns60:OriginalStartDate>
    # 							<ns60:TransactionDate>XXXXXXX</ns60:TransactionDate>XXXXXXX
    # 							<ns60:ValidityDate>20190905</ns60:ValidityDate>
    # 							<ns60:MaturityType>F</ns60:MaturityType>
    # 							<ns60:MaturityDate>XXXXXXX</ns60:MaturityDate>XXXXXXX
    # 							<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 							<ns60:Tenor>XXXXXXX</ns60:Tenor>XXXXXXX
    # 							<ns60:DefaultAccountIdentifier>XXXXXXX</ns60:DefaultAccountIdentifier>XXXXXXX
    # 							<ns60:DefaultAccountBranchIdentifier>001</ns60:DefaultAccountBranchIdentifier>
    # 							<ns60:TransactionDescription>XXXXXXX
    # 								<ns60:EventCode>ACCR</ns60:EventCode>
    # 								<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 								<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 								<ns60:SettlementDebitAccountIdentifier>XXXXXXX</ns60:SettlementDebitAccountIdentifier>XXXXXXX
    # 								<ns60:DefaultSettlementBranchIdentifier>001</ns60:DefaultSettlementBranchIdentifier>
    # 								<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 								<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 								<ns60:DisbursedAmount>XXXXXXX</ns60:DisbursedAmount>XXXXXXX
    # 								<ns60:OutstandingBalance>XXXXXXX</ns60:OutstandingBalance>XXXXXXX
    # 								<ns60:NextPaymentAmount>XXXXXXX</ns60:NextPaymentAmount>XXXXXXX
    # 								<ns60:NextPaymentDate>XXXXXXX</ns60:NextPaymentDate>XXXXXXX
    # 								<ns60:Prepay>
    # 									<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 								</ns60:Prepay>
    # 							</ns60:LoanDetailsContractSummary>
    # 							<ns60:LoanDetailsContractSummary>
    # 								<ns60:FlexcubeContractRefNo>XXXXXXX</ns60:FlexcubeContractRefNo>XXXXXXX
    # 								<ns60:ContractStatement>A</ns60:ContractStatement>
    # 								<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 								<ns60:UnitReferenceIdentifier>8288801</ns60:UnitReferenceIdentifier>
    # 								<ns60:BranchId>XXXXXXX</ns60:BranchId>XXXXXXX
    # 								<ns60:ProductIdentifier>XXXXXXX</ns60:ProductIdentifier>XXXXXXX
    # 								<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 								<ns60:AssetType>GOODS</ns60:AssetType>
    # 								<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 								<ns60:EventSequenceNo>11</ns60:EventSequenceNo>
    # 								<ns60:CPTY>XXXXXXX</ns60:CPTY>XXXXXXX
    # 								<ns60:Amount>XXXXXXX</ns60:Amount>XXXXXXX
    # 								<ns60:Currency>XXXXXXX</ns60:Currency>XXXXXXX
    # 								<ns60:OriginalStartDate>20220119</ns60:OriginalStartDate>
    # 								<ns60:TransactionDate>XXXXXXX</ns60:TransactionDate>XXXXXXX
    # 								<ns60:ValidityDate>20220120</ns60:ValidityDate>
    # 								<ns60:MaturityType>F</ns60:MaturityType>
    # 								<ns60:MaturityDate>XXXXXXX</ns60:MaturityDate>XXXXXXX
    # 								<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 								<ns60:Tenor>XXXXXXX</ns60:Tenor>XXXXXXX
    # 								<ns60:DefaultAccountIdentifier>XXXXXXX</ns60:DefaultAccountIdentifier>XXXXXXX
    # 								<ns60:DefaultAccountBranchIdentifier>001</ns60:DefaultAccountBranchIdentifier>
    # 								<ns60:TransactionDescription>XXXXXXX
    # 									<ns60:EventCode>ACCR</ns60:EventCode>
    # 									<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 									<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 									<ns60:SettlementDebitAccountIdentifier>XXXXXXX</ns60:SettlementDebitAccountIdentifier>XXXXXXX
    # 									<ns60:DefaultSettlementBranchIdentifier>001</ns60:DefaultSettlementBranchIdentifier>
    # 									<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 									<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 									<ns60:DisbursedAmount>XXXXXXX</ns60:DisbursedAmount>XXXXXXX
    # 									<ns60:OutstandingBalance>XXXXXXX</ns60:OutstandingBalance>XXXXXXX
    # 									<ns60:NextPaymentAmount>XXXXXXX</ns60:NextPaymentAmount>XXXXXXX
    # 									<ns60:NextPaymentDate>XXXXXXX</ns60:NextPaymentDate>XXXXXXX
    # 									<ns60:Prepay>
    # 										<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 									</ns60:Prepay>
    # 								</ns60:LoanDetailsContractSummary>
    # 								<ns60:LoanDetailsContractSummary>
    # 									<ns60:FlexcubeContractRefNo>XXXXXXX</ns60:FlexcubeContractRefNo>XXXXXXX
    # 									<ns60:ContractStatement>A</ns60:ContractStatement>
    # 									<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 									<ns60:UnitReferenceIdentifier>6746099</ns60:UnitReferenceIdentifier>
    # 									<ns60:BranchId>XXXXXXX</ns60:BranchId>XXXXXXX
    # 									<ns60:ProductIdentifier>XXXXXXX</ns60:ProductIdentifier>XXXXXXX
    # 									<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 									<ns60:AssetType>GOODS</ns60:AssetType>
    # 									<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 									<ns60:EventSequenceNo>62</ns60:EventSequenceNo>
    # 									<ns60:CPTY>XXXXXXX</ns60:CPTY>XXXXXXX
    # 									<ns60:Amount>XXXXXXX</ns60:Amount>XXXXXXX
    # 									<ns60:Currency>XXXXXXX</ns60:Currency>XXXXXXX
    # 									<ns60:OriginalStartDate>20200827</ns60:OriginalStartDate>
    # 									<ns60:TransactionDate>XXXXXXX</ns60:TransactionDate>XXXXXXX
    # 									<ns60:ValidityDate>20200830</ns60:ValidityDate>
    # 									<ns60:MaturityType>F</ns60:MaturityType>
    # 									<ns60:MaturityDate>XXXXXXX</ns60:MaturityDate>XXXXXXX
    # 									<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 									<ns60:Tenor>XXXXXXX</ns60:Tenor>XXXXXXX
    # 									<ns60:DefaultAccountIdentifier>XXXXXXX</ns60:DefaultAccountIdentifier>XXXXXXX
    # 									<ns60:DefaultAccountBranchIdentifier>001</ns60:DefaultAccountBranchIdentifier>
    # 									<ns60:TransactionDescription>XXXXXXX
    # 										<ns60:EventCode>ACCR</ns60:EventCode>
    # 										<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 										<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 										<ns60:SettlementDebitAccountIdentifier>XXXXXXX</ns60:SettlementDebitAccountIdentifier>XXXXXXX
    # 										<ns60:DefaultSettlementBranchIdentifier>001</ns60:DefaultSettlementBranchIdentifier>
    # 										<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 										<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 										<ns60:DisbursedAmount>XXXXXXX</ns60:DisbursedAmount>XXXXXXX
    # 										<ns60:OutstandingBalance>XXXXXXX</ns60:OutstandingBalance>XXXXXXX
    # 										<ns60:NextPaymentAmount>XXXXXXX</ns60:NextPaymentAmount>XXXXXXX
    # 										<ns60:NextPaymentDate>XXXXXXX</ns60:NextPaymentDate>XXXXXXX
    # 										<ns60:Prepay>
    # 											<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 										</ns60:Prepay>
    # 									</ns60:LoanDetailsContractSummary>
    # 									<ns60:LoanDetailsContractSummary>
    # 										<ns60:FlexcubeContractRefNo>XXXXXXX</ns60:FlexcubeContractRefNo>XXXXXXX
    # 										<ns60:ContractStatement>A</ns60:ContractStatement>
    # 										<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 										<ns60:UnitReferenceIdentifier>4171110</ns60:UnitReferenceIdentifier>
    # 										<ns60:BranchId>XXXXXXX</ns60:BranchId>XXXXXXX
    # 										<ns60:ProductIdentifier>XXXXXXX</ns60:ProductIdentifier>XXXXXXX
    # 										<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 										<ns60:AssetType>GOODS</ns60:AssetType>
    # 										<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 										<ns60:EventSequenceNo>181</ns60:EventSequenceNo>
    # 										<ns60:CPTY>XXXXXXX</ns60:CPTY>XXXXXXX
    # 										<ns60:Amount>XXXXXXX</ns60:Amount>XXXXXXX
    # 										<ns60:Currency>XXXXXXX</ns60:Currency>XXXXXXX
    # 										<ns60:OriginalStartDate>20170813</ns60:OriginalStartDate>
    # 										<ns60:TransactionDate>XXXXXXX</ns60:TransactionDate>XXXXXXX
    # 										<ns60:ValidityDate>20170816</ns60:ValidityDate>
    # 										<ns60:MaturityType>F</ns60:MaturityType>
    # 										<ns60:MaturityDate>XXXXXXX</ns60:MaturityDate>XXXXXXX
    # 										<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 										<ns60:Tenor>XXXXXXX</ns60:Tenor>XXXXXXX
    # 										<ns60:DefaultAccountIdentifier>XXXXXXX</ns60:DefaultAccountIdentifier>XXXXXXX
    # 										<ns60:DefaultAccountBranchIdentifier>001</ns60:DefaultAccountBranchIdentifier>
    # 										<ns60:TransactionDescription>XXXXXXX
    # 											<ns60:EventCode>ACCR</ns60:EventCode>
    # 											<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 											<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 											<ns60:SettlementDebitAccountIdentifier>XXXXXXX</ns60:SettlementDebitAccountIdentifier>XXXXXXX
    # 											<ns60:DefaultSettlementBranchIdentifier>001</ns60:DefaultSettlementBranchIdentifier>
    # 											<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 											<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 											<ns60:DisbursedAmount>XXXXXXX</ns60:DisbursedAmount>XXXXXXX
    # 											<ns60:OutstandingBalance>XXXXXXX</ns60:OutstandingBalance>XXXXXXX
    # 											<ns60:NextPaymentAmount>XXXXXXX</ns60:NextPaymentAmount>XXXXXXX
    # 											<ns60:NextPaymentDate>XXXXXXX</ns60:NextPaymentDate>XXXXXXX
    # 											<ns60:Prepay>
    # 												<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 											</ns60:Prepay>
    # 										</ns60:LoanDetailsContractSummary>
    # 										<ns60:LoanDetailsContractSummary>
    # 											<ns60:FlexcubeContractRefNo>XXXXXXX</ns60:FlexcubeContractRefNo>XXXXXXX
    # 											<ns60:ContractStatement>A</ns60:ContractStatement>
    # 											<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 											<ns60:UnitReferenceIdentifier>5777399</ns60:UnitReferenceIdentifier>
    # 											<ns60:BranchId>XXXXXXX</ns60:BranchId>XXXXXXX
    # 											<ns60:ProductIdentifier>XXXXXXX</ns60:ProductIdentifier>XXXXXXX
    # 											<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 											<ns60:AssetType>GOODS</ns60:AssetType>
    # 											<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 											<ns60:EventSequenceNo>130</ns60:EventSequenceNo>
    # 											<ns60:CPTY>XXXXXXX</ns60:CPTY>XXXXXXX
    # 											<ns60:Amount>XXXXXXX</ns60:Amount>XXXXXXX
    # 											<ns60:Currency>XXXXXXX</ns60:Currency>XXXXXXX
    # 											<ns60:OriginalStartDate>20190825</ns60:OriginalStartDate>
    # 											<ns60:TransactionDate>XXXXXXX</ns60:TransactionDate>XXXXXXX
    # 											<ns60:ValidityDate>20190829</ns60:ValidityDate>
    # 											<ns60:MaturityType>F</ns60:MaturityType>
    # 											<ns60:MaturityDate>XXXXXXX</ns60:MaturityDate>XXXXXXX
    # 											<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 											<ns60:Tenor>XXXXXXX</ns60:Tenor>XXXXXXX
    # 											<ns60:DefaultAccountIdentifier>XXXXXXX</ns60:DefaultAccountIdentifier>XXXXXXX
    # 											<ns60:DefaultAccountBranchIdentifier>001</ns60:DefaultAccountBranchIdentifier>
    # 											<ns60:TransactionDescription>XXXXXXX
    # 												<ns60:EventCode>ACCR</ns60:EventCode>
    # 												<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 												<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 												<ns60:SettlementDebitAccountIdentifier>XXXXXXX</ns60:SettlementDebitAccountIdentifier>XXXXXXX
    # 												<ns60:DefaultSettlementBranchIdentifier>001</ns60:DefaultSettlementBranchIdentifier>
    # 												<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 												<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 												<ns60:DisbursedAmount>XXXXXXX</ns60:DisbursedAmount>XXXXXXX
    # 												<ns60:OutstandingBalance>XXXXXXX</ns60:OutstandingBalance>XXXXXXX
    # 												<ns60:NextPaymentAmount>XXXXXXX</ns60:NextPaymentAmount>XXXXXXX
    # 												<ns60:NextPaymentDate>XXXXXXX</ns60:NextPaymentDate>XXXXXXX
    # 												<ns60:Prepay>
    # 													<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 												</ns60:Prepay>
    # 											</ns60:LoanDetailsContractSummary>
    # 											<ns60:LoanDetailsContractSummary>
    # 												<ns60:FlexcubeContractRefNo>XXXXXXX</ns60:FlexcubeContractRefNo>XXXXXXX
    # 												<ns60:ContractStatement>A</ns60:ContractStatement>
    # 												<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 												<ns60:UnitReferenceIdentifier>3924985</ns60:UnitReferenceIdentifier>
    # 												<ns60:BranchId>XXXXXXX</ns60:BranchId>XXXXXXX
    # 												<ns60:ProductIdentifier>XXXXXXX</ns60:ProductIdentifier>XXXXXXX
    # 												<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 												<ns60:AssetType>GOODS</ns60:AssetType>
    # 												<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 												<ns60:EventSequenceNo>194</ns60:EventSequenceNo>
    # 												<ns60:CPTY>XXXXXXX</ns60:CPTY>XXXXXXX
    # 												<ns60:Amount>XXXXXXX</ns60:Amount>XXXXXXX
    # 												<ns60:Currency>XXXXXXX</ns60:Currency>XXXXXXX
    # 												<ns60:OriginalStartDate>20170415</ns60:OriginalStartDate>
    # 												<ns60:TransactionDate>XXXXXXX</ns60:TransactionDate>XXXXXXX
    # 												<ns60:ValidityDate>20170419</ns60:ValidityDate>
    # 												<ns60:MaturityType>F</ns60:MaturityType>
    # 												<ns60:MaturityDate>XXXXXXX</ns60:MaturityDate>XXXXXXX
    # 												<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 												<ns60:Tenor>XXXXXXX</ns60:Tenor>XXXXXXX
    # 												<ns60:DefaultAccountIdentifier>XXXXXXX</ns60:DefaultAccountIdentifier>XXXXXXX
    # 												<ns60:DefaultAccountBranchIdentifier>001</ns60:DefaultAccountBranchIdentifier>
    # 												<ns60:TransactionDescription>XXXXXXX
    # 													<ns60:EventCode>ACCR</ns60:EventCode>
    # 													<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 													<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 													<ns60:SettlementDebitAccountIdentifier>XXXXXXX</ns60:SettlementDebitAccountIdentifier>XXXXXXX
    # 													<ns60:DefaultSettlementBranchIdentifier>001</ns60:DefaultSettlementBranchIdentifier>
    # 													<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 													<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 													<ns60:DisbursedAmount>XXXXXXX</ns60:DisbursedAmount>XXXXXXX
    # 													<ns60:OutstandingBalance>XXXXXXX</ns60:OutstandingBalance>XXXXXXX
    # 													<ns60:NextPaymentAmount>XXXXXXX</ns60:NextPaymentAmount>XXXXXXX
    # 													<ns60:NextPaymentDate>XXXXXXX</ns60:NextPaymentDate>XXXXXXX
    # 													<ns60:Prepay>
    # 														<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 													</ns60:Prepay>
    # 												</ns60:LoanDetailsContractSummary>
    # 												<ns60:LoanDetailsContractSummary>
    # 													<ns60:FlexcubeContractRefNo>XXXXXXX</ns60:FlexcubeContractRefNo>XXXXXXX
    # 													<ns60:ContractStatement>A</ns60:ContractStatement>
    # 													<ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    # 													<ns60:UnitReferenceIdentifier>7759254</ns60:UnitReferenceIdentifier>
    # 													<ns60:BranchId>XXXXXXX</ns60:BranchId>XXXXXXX
    # 													<ns60:ProductIdentifier>XXXXXXX</ns60:ProductIdentifier>XXXXXXX
    # 													<ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    # 													<ns60:AssetType>GOODS</ns60:AssetType>
    # 													<ns60:ProductGroup>RA</ns60:ProductGroup>
    # 													<ns60:EventSequenceNo>25</ns60:EventSequenceNo>
    # 													<ns60:CPTY>XXXXXXX</ns60:CPTY>XXXXXXX
    # 													<ns60:Amount>XXXXXXX</ns60:Amount>XXXXXXX
    # 													<ns60:Currency>XXXXXXX</ns60:Currency>XXXXXXX
    # 													<ns60:OriginalStartDate>20210805</ns60:OriginalStartDate>
    # 													<ns60:TransactionDate>XXXXXXX</ns60:TransactionDate>XXXXXXX
    # 													<ns60:ValidityDate>20210909</ns60:ValidityDate>
    # 													<ns60:MaturityType>F</ns60:MaturityType>
    # 													<ns60:MaturityDate>XXXXXXX</ns60:MaturityDate>XXXXXXX
    # 													<ns60:PaymentMethod>B</ns60:PaymentMethod>
    # 													<ns60:Tenor>XXXXXXX</ns60:Tenor>XXXXXXX
    # 													<ns60:DefaultAccountIdentifier>XXXXXXX</ns60:DefaultAccountIdentifier>XXXXXXX
    # 													<ns60:DefaultAccountBranchIdentifier>001</ns60:DefaultAccountBranchIdentifier>
    # 													<ns60:TransactionDescription>XXXXXXX
    # 														<ns60:EventCode>ACCR</ns60:EventCode>
    # 														<ns60:EventDescription>Accrual</ns60:EventDescription>
    # 														<ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    # 														<ns60:SettlementDebitAccountIdentifier>XXXXXXX</ns60:SettlementDebitAccountIdentifier>XXXXXXX
    # 														<ns60:DefaultSettlementBranchIdentifier>001</ns60:DefaultSettlementBranchIdentifier>
    # 														<ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    # 														<ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    # 														<ns60:DisbursedAmount>XXXXXXX</ns60:DisbursedAmount>XXXXXXX
    # 														<ns60:OutstandingBalance>XXXXXXX</ns60:OutstandingBalance>XXXXXXX
    # 														<ns60:NextPaymentAmount>XXXXXXX</ns60:NextPaymentAmount>XXXXXXX
    # 														<ns60:NextPaymentDate>XXXXXXX</ns60:NextPaymentDate>XXXXXXX
    # 														<ns60:Prepay>
    # 															<ns60:PaymentFlag>Y</ns60:PaymentFlag>
    # 														</ns60:Prepay>
    # 													</ns60:LoanDetailsContractSummary>
    # 												</ns60:FinanceAccountInformation>
    # 												<ns58:TransactionInformation>
    # 													<ns58:TransactionReference>XXXXXXX</ns58:TransactionReference>XXXXXXX
    # 													<ns58:TransactionFlag>S</ns58:TransactionFlag>
    # 												</ns58:TransactionInformation>
    # 											</ns58:MessageResponseBody>
    # 										</GetFinanceAccountListResponse>
    # 									</env:Body>
    # 								</env:Envelope>"""
    temp_response_dict_accounts = remove_namespace(slot_get_finance_accounts_response)
    # print("***********************************************")
    response_dict_accounts = {}
    response_dict_accounts = temp_response_dict_accounts["Envelope"]["Body"]["GetFinanceAccountListResponse"]["MessageResponseBody"]
    # print("checking loans response....")
    
    if response_dict_accounts['TransactionInformation']['TransactionFlag'] == "S":
        if type(response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']) == OrderedDict:
            # print("single loan account....")
            loan_details = response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']
            if loan_details["ProductIdentifier"].strip() in LOAN_TYPES:
                slot_user_loans_dict = {
                        loan_details['FlexcubeContractRefNo']: {
                            "acc_num": loan_details['FlexcubeContractRefNo'],
                            "product_code": loan_details["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[loan_details["ProductIdentifier"].strip()],
                            "date": loan_details['NextPaymentDate'],
                            "amount": loan_details['NextPaymentAmount'],
                            "ccy": loan_details['Currency'],
                            "start_date": loan_details["OriginalStartDate"],
                            "maturity_date": loan_details["MaturityDate"],
                            "outstanding_amount": loan_details["OutstandingBalanceAmount"]
                        }
                }
            else:
                # print("loan is not in given list....")
                # slot_msg = "Oops! invalid finance type. Transaction aborted."
                # slot_abort = "yes"
                pass
        else:
            # print("Multiple loans ================>")
            for account in response_dict_accounts['FinanceAccountInformation']['LoanDetailsContractSummary']:
                if account["ProductIdentifier"].strip() in LOAN_TYPES:
                        slot_user_loans_dict[account["FlexcubeContractRefNo"]] = {
                            "acc_num": account["FlexcubeContractRefNo"],
                            "product_code": account["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[account["ProductIdentifier"].strip()],
                            "date": account["NextPaymentDate"],
                            "amount": account["NextPaymentAmount"],
                            "ccy": account["Currency"],
                            "start_date": account["OriginalStartDate"],
                            "maturity_date": account["MaturityDate"],
                            "outstanding_amount": account["OutstandingBalanceAmount"]
                        }
                else:
                    # print("loan is not in given list...")
                    # slot_msg = "Oops! invalid finance type. Transaction aborted"
                    # slot_abort = "yes"
                    pass
        print("Loans dict ==============> ", slot_user_loans_dict)
        if len(slot_user_loans_dict) == 0:
            slot_abort = "yes"
            slot_msg = "You don't have any Finance in DIB"
            slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Finance Account Found")
            slot_final_log_to_producer = log_stage("Final Response","Goal Not Completed","No Finance Account Found")
        elif len(slot_user_loans_dict) == 1:
            slot_abort = "no"
            slot_loan_selected = "yes"
            print("setting loan numbers, amount, date etc...")
            loan_number = slot_user_loans_dict[list(slot_user_loans_dict.keys())[0]]
            print(f'loan number: {loan_number} of type {type(loan_number)}')
            slot_loan_number = loan_number
            slot_loan_details = {
                "acc_num": loan_number["acc_num"],
                "date": loan_number['date'],
                "amount": loan_number['amount'],
                "ccy": loan_number['ccy'],
                "product_type": loan_number['product_type'],
                "start_date": loan_number["start_date"],
                "maturity_date": loan_number["maturity_date"],
                "outstanding_amount": loan_number["outstanding_amount"]
            }
        else:
            slot_abort = "no"
        
        if slot_user_loans_dict:
            for k,v in slot_user_loans_dict.items():
                if v['product_type'] == "Home Finance":
                    slot_user_loans_buttons.append({
                        "title": "Home Finance : " + k,
                        "payload": k.lower(),
                        "type": "payload",
                    })
                elif v['product_type'] == "Personal Finance":
                    slot_user_loans_buttons.append({
                        "title": "Personal Finance: " + k,
                        "payload": k.lower(),
                        "type": "payload",
                    })
                else:
                    slot_user_loans_buttons.append({
                        "title": "Auto Finance: " + k,
                        "payload": k.lower(),
                        "type": "payload",
                    })
    
        if slot_loan_details:
            slot_loan_due_ccy = slot_loan_details["ccy"]
            slot_loan_due_amount = slot_loan_details["amount"]
            slot_loan_due_date = slot_loan_details["date"]
            slot_user_loan_type = slot_loan_details["product_type"]
            slot_loan_number = slot_loan_details["acc_num"]
            slot_loan_start_date = slot_loan_details["start_date"]
            slot_loan_maturity_date = slot_loan_details["maturity_date"]
            slot_loan_outstanding_amount = slot_loan_details["outstanding_amount"]
    else:
        slot_msg = response_dict_accounts['FaultDetails']['ErrorDescription']
        if "no " in slot_msg.lower():
            slot_msg = "You don't have any Finance in DIB"
            slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Finance Account Found")
            slot_final_log_to_producer = log_stage("Final Response","Goal Not Completed","No Finance Account Found")
        else:
            slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Finance List API Failed")
            slot_final_log_to_producer = log_stage("Final Response","System Aborted")
        slot_abort = "yes"
        
    slot_loans_length = len(slot_user_loans_dict)
    # print(f"slot_loan_selected ---> {slot_loan_selected}")
    # print(f"Lonas length ---> {len(slot_user_loans_dict)}")
