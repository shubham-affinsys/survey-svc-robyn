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
    global slot_len_loan_types
    global slot_loan_details
    global slot_msg
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_final_log_to_producer
    global slot_skip_loans_type_input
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
    global slot_loan_details
    global slot_user_acc_dict
    global slot_user_acc_dict
    global channel_id
    global channel_id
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
    global slot_loan_details
    global slot_loan_details
    global slot_loan_details
    global channel_id
    global channel_id
    global channel_id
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
    # # print(json.dumps(response_dict_accounts, indent=4))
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
    
    
    
    # slot_get_finance_accounts_response = """<env:Envelope
    #     xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
    #     xmlns:wsa="http://www.w3.org/2005/08/addressing">
    #     <env:Header>
    #         <wsa:Action>http://xmlns.soa.dib.ae/wsdl/AccountService/GetFinanceAccountList</wsa:Action>
    #         <wsa:MessageID>urn:5c3f896a-54f2-11ed-863a-0021f68ea719</wsa:MessageID>
    #         <wsa:ReplyTo>
    #             <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #             <wsa:ReferenceParameters>
    #                 <instra:tracking.ecid
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005uyaWN5qVDg^T_I9h8if0084zi00001o
    #                 </instra:tracking.ecid>
    #                 <instra:tracking.FlowEventId
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">363812027
    #                 </instra:tracking.FlowEventId>
    #                 <instra:tracking.FlowId
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">17112057
    #                 </instra:tracking.FlowId>
    #                 <instra:tracking.CorrelationFlowId
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OGIqJPDDg^T_I9w0yf1ZLeLx0002wS
    #                 </instra:tracking.CorrelationFlowId>
    #                 <instra:tracking.quiescing.SCAEntityId
    #                     xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">10005
    #                 </instra:tracking.quiescing.SCAEntityId>
    #             </wsa:ReferenceParameters>
    #         </wsa:ReplyTo>
    #         <wsa:FaultTo>
    #             <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #         </wsa:FaultTo>
    #     </env:Header>
    #     <env:Body>
    #         <GetFinanceAccountListResponse
    #             xmlns:ns59="http://xmlns.oracle.com/AccountServiceApplication/GetFinanceListServiceComposite/GetFinanceListBpel"
    #             xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
    #             xmlns:ns58="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList"
    #             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList">
    #             <ns61:MessageHeader
    #                 xmlns:ns61="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    #                 <ns61:ServiceId>0311</ns61:ServiceId>
    #                 <ns61:ServiceRequestorId>DPA</ns61:ServiceRequestorId>
    #                 <ns61:ServiceProviderId>IBM</ns61:ServiceProviderId>
    #                 <ns61:RequestID>DPA1666763533626</ns61:RequestID>
    #                 <ns61:TimeStamp>20221026</ns61:TimeStamp>
    #                 <ns61:RequestLifeCycleStage>RESP</ns61:RequestLifeCycleStage>
    #                 <ns61:MessageStatus>Y</ns61:MessageStatus>
    #             </ns61:MessageHeader>
    #             <ns58:MessageResponseBody>
    #                 <ns60:FinanceAccountInformation
    #                     xmlns:ns60="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
    #                     <ns60:LoanDetailsContractSummary>
    #                         <ns60:FlexcubeContractRefNo>001MO41122470016</ns60:FlexcubeContractRefNo>
    #                         <ns60:ContractStatement>A</ns60:ContractStatement>
    #                         <ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    #                         <ns60:UnitReferenceIdentifier>1148822</ns60:UnitReferenceIdentifier>
    #                         <ns60:BranchIdentifier>001</ns60:BranchIdentifier>
    #                         <ns60:ProductIdentifier>MO41</ns60:ProductIdentifier>
    #                         <ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    #                         <ns60:AssetType>VEHIL</ns60:AssetType>
    #                         <ns60:ProductGroup>RA</ns60:ProductGroup>
    #                         <ns60:EventSequenceNo>180</ns60:EventSequenceNo>
    #                         <ns60:CPTY>0293337</ns60:CPTY>
    #                         <ns60:Amount>66000</ns60:Amount>
    #                         <ns60:Currency>AED</ns60:Currency>
    #                         <ns60:OriginalStartDate>20120811</ns60:OriginalStartDate>
    #                         <ns60:TransactionDate>20120903</ns60:TransactionDate>
    #                         <ns60:ValidityDate>20120815</ns60:ValidityDate>
    #                         <ns60:MaturityType>F</ns60:MaturityType>
    #                         <ns60:MaturityDate>20170711</ns60:MaturityDate>
    #                         <ns60:PaymentMethod>B</ns60:PaymentMethod>
    #                         <ns60:Tenor>1791</ns60:Tenor>
    #                         <ns60:DefaultAccountIdentifier>058520029333701</ns60:DefaultAccountIdentifier>
    #                         <ns60:DefaultAccountBranchIdentifier>058</ns60:DefaultAccountBranchIdentifier>
    #                         <ns60:TransactionDescription/>
    #                         <ns60:EventCode>CAMD</ns60:EventCode>
    #                         <ns60:EventDescription>Contract Amendment</ns60:EventDescription>
    #                         <ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    #                         <ns60:SettlementDebitAccountIdentifier>058520029333701</ns60:SettlementDebitAccountIdentifier>
    #                         <ns60:DefaultSettlementBranchIdentifier>058</ns60:DefaultSettlementBranchIdentifier>
    #                         <ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    #                         <ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    #                         <ns60:DisbursedAmount>52800</ns60:DisbursedAmount>
    #                         <ns60:OutstandingBalanceAmount>26916</ns60:OutstandingBalanceAmount>
    #                         <ns60:NextPaymentAmount/>
    #                         <ns60:NextPaymentDate/>
    #                         <ns60:Prepay>
    #                             <ns60:PaymentFlag>Y</ns60:PaymentFlag>
    #                         </ns60:Prepay>
    #                     </ns60:LoanDetailsContractSummary>
    #                     <ns60:LoanDetailsContractSummary>
    #                         <ns60:FlexcubeContractRefNo>036MO59121120001</ns60:FlexcubeContractRefNo>
    #                         <ns60:ContractStatement>A</ns60:ContractStatement>
    #                         <ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    #                         <ns60:UnitReferenceIdentifier>1025081</ns60:UnitReferenceIdentifier>
    #                         <ns60:BranchIdentifier>036</ns60:BranchIdentifier>
    #                         <ns60:ProductIdentifier>MO59</ns60:ProductIdentifier>
    #                         <ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    #                         <ns60:AssetType>GOODS</ns60:AssetType>
    #                         <ns60:ProductGroup>RA</ns60:ProductGroup>
    #                         <ns60:EventSequenceNo>144</ns60:EventSequenceNo>
    #                         <ns60:CPTY>0293337</ns60:CPTY>
    #                         <ns60:Amount>50800</ns60:Amount>
    #                         <ns60:Currency>AED</ns60:Currency>
    #                         <ns60:OriginalStartDate>20120408</ns60:OriginalStartDate>
    #                         <ns60:TransactionDate>20120421</ns60:TransactionDate>
    #                         <ns60:ValidityDate>20120412</ns60:ValidityDate>
    #                         <ns60:MaturityType>F</ns60:MaturityType>
    #                         <ns60:MaturityDate>20160412</ns60:MaturityDate>
    #                         <ns60:PaymentMethod>B</ns60:PaymentMethod>
    #                         <ns60:Tenor>1461</ns60:Tenor>
    #                         <ns60:DefaultAccountIdentifier>058520029333701</ns60:DefaultAccountIdentifier>
    #                         <ns60:DefaultAccountBranchIdentifier>058</ns60:DefaultAccountBranchIdentifier>
    #                         <ns60:TransactionDescription/>
    #                         <ns60:EventCode>CAMD</ns60:EventCode>
    #                         <ns60:EventDescription>Contract Amendment</ns60:EventDescription>
    #                         <ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    #                         <ns60:SettlementDebitAccountIdentifier>058520029333701</ns60:SettlementDebitAccountIdentifier>
    #                         <ns60:DefaultSettlementBranchIdentifier>058</ns60:DefaultSettlementBranchIdentifier>
    #                         <ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    #                         <ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    #                         <ns60:DisbursedAmount>50800</ns60:DisbursedAmount>
    #                         <ns60:OutstandingBalanceAmount>56138</ns60:OutstandingBalanceAmount>
    #                         <ns60:NextPaymentAmount/>
    #                         <ns60:NextPaymentDate/>
    #                         <ns60:Prepay>
    #                             <ns60:PaymentFlag>Y</ns60:PaymentFlag>
    #                         </ns60:Prepay>
    #                     </ns60:LoanDetailsContractSummary>
    #                 </ns60:FinanceAccountInformation>
    #                 <ns58:TransactionInformation>
    #                     <ns58:TransactionReference>DPA1666763533626</ns58:TransactionReference>
    #                     <ns58:TransactionFlag>S</ns58:TransactionFlag>
    #                 </ns58:TransactionInformation>
    #             </ns58:MessageResponseBody>
    #         </GetFinanceAccountListResponse>
    #     </env:Body>
    # </env:Envelope>"""
    
    
    
    # slot_get_finance_accounts_response = """<?xml version="1.0" encoding="UTF-8"?>\n
    # <env:Envelope
    #   xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
    #   xmlns:wsa="http://www.w3.org/2005/08/addressing">
    #   <env:Header>
    #       <wsa:Action>http://xmlns.soa.dib.ae/wsdl/AccountService/GetFinanceAccountList</wsa:Action>
    #       <wsa:MessageID>urn:e421de41-2da2-11ed-888f-0021f6efda0a</wsa:MessageID>
    #       <wsa:ReplyTo>
    #           <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #           <wsa:ReferenceParameters>
    #               <instra:tracking.ecid
    #                   xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005tzh7xKtoDg^T_I9k3yf000jaq0008yQ
    #               </instra:tracking.ecid>
    #               <instra:tracking.FlowEventId
    #                   xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">329169415
    #               </instra:tracking.FlowEventId>
    #               <instra:tracking.FlowId
    #                   xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">15751006
    #               </instra:tracking.FlowId>
    #               <instra:tracking.CorrelationFlowId
    #                   xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OCHELM1Dg^T_I9p2if1Z2U6j0007^c
    #               </instra:tracking.CorrelationFlowId>
    #               <instra:tracking.quiescing.SCAEntityId
    #                   xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">10005
    #               </instra:tracking.quiescing.SCAEntityId>
    #           </wsa:ReferenceParameters>
    #       </wsa:ReplyTo>
    #       <wsa:FaultTo>
    #           <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    #       </wsa:FaultTo>
    #   </env:Header>
    #   <env:Body>
    #       <GetFinanceAccountListResponse
    #           xmlns:ns59="http://xmlns.oracle.com/AccountServiceApplication/GetFinanceListServiceComposite/GetFinanceListBpel"
    #           xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
    #           xmlns:ns58="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList"
    #           xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetFinanceAccountList">
    #           <ns61:MessageHeader
    #               xmlns:ns61="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
    #               <ns61:ServiceId>0311</ns61:ServiceId>
    #               <ns61:ServiceRequestorId>DPA</ns61:ServiceRequestorId>
    #               <ns61:ServiceProviderId>IBM</ns61:ServiceProviderId>
    #               <ns61:RequestID>DPA1662441312394</ns61:RequestID>
    #               <ns61:TimeStamp>20220906</ns61:TimeStamp>
    #               <ns61:RequestLifeCycleStage>RESP</ns61:RequestLifeCycleStage>
    #               <ns61:MessageStatus>Y</ns61:MessageStatus>
    #           </ns61:MessageHeader>
    #           <ns58:MessageResponseBody>
    #               <ns60:FinanceAccountInformation
    #                   xmlns:ns60="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/FinanceAccount">
    #                   <ns60:LoanDetailsContractSummary>
    #                       <ns60:FlexcubeContractRefNo>997HF52212090702</ns60:FlexcubeContractRefNo>
    #                       <ns60:ContractStatement>A</ns60:ContractStatement>
    #                       <ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    #                       <ns60:UnitReferenceIdentifier>MF117049</ns60:UnitReferenceIdentifier>
    #                       <ns60:BranchIdentifier>997</ns60:BranchIdentifier>
    #                       <ns60:ProductIdentifier>HF52</ns60:ProductIdentifier>
    #                       <ns60:ServiceTypeCode>IJAR</ns60:ServiceTypeCode>
    #                       <ns60:AssetType>PROPT</ns60:AssetType>
    #                       <ns60:ProductGroup>RA</ns60:ProductGroup>
    #                       <ns60:EventSequenceNo>33</ns60:EventSequenceNo>
    #                       <ns60:CPTY>0197989</ns60:CPTY>
    #                       <ns60:Amount>644147</ns60:Amount>
    #                       <ns60:Currency>AED</ns60:Currency>
    #                       <ns60:OriginalStartDate/>
    #                       <ns60:TransactionDate>20210728</ns60:TransactionDate>
    #                       <ns60:ValidityDate>20210808</ns60:ValidityDate>
    #                       <ns60:MaturityType>F</ns60:MaturityType>
    #                       <ns60:MaturityDate>20360808</ns60:MaturityDate>
    #                       <ns60:PaymentMethod>B</ns60:PaymentMethod>
    #                       <ns60:Tenor>5479</ns60:Tenor>
    #                       <ns60:DefaultAccountIdentifier>051520019798901</ns60:DefaultAccountIdentifier>
    #                       <ns60:DefaultAccountBranchIdentifier>051</ns60:DefaultAccountBranchIdentifier>
    #                       <ns60:TransactionDescription/>
    #                       <ns60:EventCode>PACR</ns60:EventCode>
    #                       <ns60:EventDescription>Principal Accrual</ns60:EventDescription>
    #                       <ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    #                       <ns60:SettlementDebitAccountIdentifier>051520019798901</ns60:SettlementDebitAccountIdentifier>
    #                       <ns60:DefaultSettlementBranchIdentifier>051</ns60:DefaultSettlementBranchIdentifier>
    #                       <ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    #                       <ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    #                       <ns60:DisbursedAmount>322063</ns60:DisbursedAmount>
    #                       <ns60:OutstandingBalanceAmount>308503</ns60:OutstandingBalanceAmount>
    #                       <ns60:NextPaymentAmount>2197</ns60:NextPaymentAmount>
    #                       <ns60:NextPaymentDate>01-JUN-2022</ns60:NextPaymentDate>
    #                       <ns60:Prepay>
    #                           <ns60:PaymentFlag>Y</ns60:PaymentFlag>
    #                       </ns60:Prepay>
    #                   </ns60:LoanDetailsContractSummary>
    #                   <ns60:LoanDetailsContractSummary>
    #                       <ns60:FlexcubeContractRefNo>027MO66212990001</ns60:FlexcubeContractRefNo>
    #                       <ns60:ContractStatement>A</ns60:ContractStatement>
    #                       <ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    #                       <ns60:UnitReferenceIdentifier>8012013</ns60:UnitReferenceIdentifier>
    #                       <ns60:BranchIdentifier>027</ns60:BranchIdentifier>
    #                       <ns60:ProductIdentifier>MO66</ns60:ProductIdentifier>
    #                       <ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    #                       <ns60:AssetType>GOODS</ns60:AssetType>
    #                       <ns60:ProductGroup>RA</ns60:ProductGroup>
    #                       <ns60:EventSequenceNo>15</ns60:EventSequenceNo>
    #                       <ns60:CPTY>0197989</ns60:CPTY>
    #                       <ns60:Amount>150000</ns60:Amount>
    #                       <ns60:Currency>AED</ns60:Currency>
    #                       <ns60:OriginalStartDate>20211019</ns60:OriginalStartDate>
    #                       <ns60:TransactionDate>20211026</ns60:TransactionDate>
    #                       <ns60:ValidityDate>20211019</ns60:ValidityDate>
    #                       <ns60:MaturityType>F</ns60:MaturityType>
    #                       <ns60:MaturityDate>20261201</ns60:MaturityDate>
    #                       <ns60:PaymentMethod>B</ns60:PaymentMethod>
    #                       <ns60:Tenor>1869</ns60:Tenor>
    #                       <ns60:DefaultAccountIdentifier>051520019798901</ns60:DefaultAccountIdentifier>
    #                       <ns60:DefaultAccountBranchIdentifier>051</ns60:DefaultAccountBranchIdentifier>
    #                       <ns60:TransactionDescription/>
    #                       <ns60:EventCode>LIQD</ns60:EventCode>
    #                       <ns60:EventDescription>Liquidation</ns60:EventDescription>
    #                       <ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    #                       <ns60:SettlementDebitAccountIdentifier>051520019798901</ns60:SettlementDebitAccountIdentifier>
    #                       <ns60:DefaultSettlementBranchIdentifier>051</ns60:DefaultSettlementBranchIdentifier>
    #                       <ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    #                       <ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    #                       <ns60:DisbursedAmount>150000</ns60:DisbursedAmount>
    #                       <ns60:OutstandingBalanceAmount>162424</ns60:OutstandingBalanceAmount>
    #                       <ns60:NextPaymentAmount>2953</ns60:NextPaymentAmount>
    #                       <ns60:NextPaymentDate>01-JUN-2022</ns60:NextPaymentDate>
    #                       <ns60:Prepay>
    #                           <ns60:PaymentFlag>Y</ns60:PaymentFlag>
    #                       </ns60:Prepay>
    #                   </ns60:LoanDetailsContractSummary>
    #                   <ns60:LoanDetailsContractSummary>
    #                       <ns60:FlexcubeContractRefNo>027MO66203350101</ns60:FlexcubeContractRefNo>
    #                       <ns60:ContractStatement>A</ns60:ContractStatement>
    #                       <ns60:AuthorisationStatement>A</ns60:AuthorisationStatement>
    #                       <ns60:UnitReferenceIdentifier>7031959</ns60:UnitReferenceIdentifier>
    #                       <ns60:BranchIdentifier>027</ns60:BranchIdentifier>
    #                       <ns60:ProductIdentifier>MO66</ns60:ProductIdentifier>
    #                       <ns60:ServiceTypeCode>MURA</ns60:ServiceTypeCode>
    #                       <ns60:AssetType>GOODS</ns60:AssetType>
    #                       <ns60:ProductGroup>RA</ns60:ProductGroup>
    #                       <ns60:EventSequenceNo>37</ns60:EventSequenceNo>
    #                       <ns60:CPTY>0197989</ns60:CPTY>
    #                       <ns60:Amount>100000</ns60:Amount>
    #                       <ns60:Currency>AED</ns60:Currency>
    #                       <ns60:OriginalStartDate>20201130</ns60:OriginalStartDate>
    #                       <ns60:TransactionDate>20201130</ns60:TransactionDate>
    #                       <ns60:ValidityDate>20201130</ns60:ValidityDate>
    #                       <ns60:MaturityType>F</ns60:MaturityType>
    #                       <ns60:MaturityDate>20250101</ns60:MaturityDate>
    #                       <ns60:PaymentMethod>B</ns60:PaymentMethod>
    #                       <ns60:Tenor>1493</ns60:Tenor>
    #                       <ns60:DefaultAccountIdentifier>051520019798901</ns60:DefaultAccountIdentifier>
    #                       <ns60:DefaultAccountBranchIdentifier>051</ns60:DefaultAccountBranchIdentifier>
    #                       <ns60:TransactionDescription/>
    #                       <ns60:EventCode>LIQD</ns60:EventCode>
    #                       <ns60:EventDescription>Liquidation</ns60:EventDescription>
    #                       <ns60:DefaultCurrency>AED</ns60:DefaultCurrency>
    #                       <ns60:SettlementDebitAccountIdentifier>051520019798901</ns60:SettlementDebitAccountIdentifier>
    #                       <ns60:DefaultSettlementBranchIdentifier>051</ns60:DefaultSettlementBranchIdentifier>
    #                       <ns60:TRKRECALIQ>Y</ns60:TRKRECALIQ>
    #                       <ns60:TRKRECMLIQ>Y</ns60:TRKRECMLIQ>
    #                       <ns60:DisbursedAmount>100000</ns60:DisbursedAmount>
    #                       <ns60:OutstandingBalanceAmount>77975</ns60:OutstandingBalanceAmount>
    #                       <ns60:NextPaymentAmount>2438</ns60:NextPaymentAmount>
    #                       <ns60:NextPaymentDate>01-JUN-2022</ns60:NextPaymentDate>
    #                       <ns60:Prepay>
    #                           <ns60:PaymentFlag>Y</ns60:PaymentFlag>
    #                       </ns60:Prepay>
    #                   </ns60:LoanDetailsContractSummary>
    #               </ns60:FinanceAccountInformation>
    #               <ns58:TransactionInformation>
    #                   <ns58:TransactionReference>DPA1662441312394</ns58:TransactionReference>
    #                   <ns58:TransactionFlag>S</ns58:TransactionFlag>
    #               </ns58:TransactionInformation>
    #           </ns58:MessageResponseBody>
    #       </GetFinanceAccountListResponse>
    #   </env:Body>
    # </env:Envelope>
    # """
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
                slot_loan_details = {
                        "acc_num": loan_details['FlexcubeContractRefNo'],
                        "date": loan_details['NextPaymentDate'] if loan_details['NextPaymentDate'] else "",
                        "amount": loan_details['NextPaymentAmount'] if loan_details['NextPaymentAmount'] else "",
                        "ccy": loan_details['Currency'],
                        "product_type": LOAN_TYPES[loan_details["ProductIdentifier"].strip()],
                        "product_code": loan_details["ProductIdentifier"].strip(),
                        "start_date": loan_details["OriginalStartDate"],
                        "maturity_date": loan_details["MaturityDate"],
                        "outstanding_amount": loan_details["OutstandingBalanceAmount"]
                        
                        
                }
                slot_user_acc_dict = {
                        loan_details['FlexcubeContractRefNo']: {
                            "acc_num": loan_details['FlexcubeContractRefNo'],
                            "product_code": loan_details["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[loan_details["ProductIdentifier"].strip()],
                            "date": loan_details['NextPaymentDate'] if loan_details['NextPaymentDate'] else "",
                            "amount": loan_details['NextPaymentAmount'] if loan_details['NextPaymentAmount'] else "",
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
                        USER_LOAN_TYPES.add(LOAN_TYPES[account["ProductIdentifier"].strip()])
                        slot_user_acc_dict[account["FlexcubeContractRefNo"]] = {
                            "acc_num": account["FlexcubeContractRefNo"],
                            "product_code": account["ProductIdentifier"].strip(),
                            "product_type": LOAN_TYPES[account["ProductIdentifier"].strip()],
                            "date": account["NextPaymentDate"] if account["NextPaymentDate"] else "",
                            "amount": account["NextPaymentAmount"] if account['NextPaymentAmount'] else "",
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
        # print("Loans dict ==============> ", slot_user_acc_dict)
        if len(slot_user_acc_dict) == 0:
            slot_abort = "yes"
            slot_msg = "You don't have any Finance in DIB"
            slot_txn_log_to_producer = log_stage("Fetch Transaction Data","No Finance Account Found")
            slot_final_log_to_producer = log_stage("Final Response","Goal Not Completed","No Finance Account Found")
        elif len(slot_user_acc_dict) == 1:
            slot_abort = "no"
            slot_loan_selected = "yes"
            slot_skip_loans_type_input= "true"
            # print("setting loan numbers, amount, date etc...")
            loan_number = slot_user_acc_dict[list(slot_user_acc_dict.keys())[0]]
            # print(f'loan number: {loan_number} of type {type(loan_number)}')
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
                        "title": k + " " * 10,
                        "payload": k.lower(),
                        "type": "payload",
                    })
                elif v['product_type'] == "Personal Finance":
                    slot_personal_finance_accounts.append({
                        "title": k + " " * 10,
                        "payload": k.lower(),
                        "type": "payload",
                    })
                else:
                    slot_auto_finance_accounts.append({
                        "title": k + " " * 10,
                        "payload": k.lower(),
                        "type": "payload",
                    })
        slot_len_loan_types = len(USER_LOAN_TYPES)
        if slot_loan_details:
            slot_skip_loans_type_input = "true"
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
        
        
    # print("slot acc list =========> ",slot_user_acc_dict)
    # print("slot slot_personal_finance_accounts ===> ", slot_personal_finance_accounts)
    # print("slot_skip_loans_type_input ====> ", slot_skip_loans_type_input)
    
