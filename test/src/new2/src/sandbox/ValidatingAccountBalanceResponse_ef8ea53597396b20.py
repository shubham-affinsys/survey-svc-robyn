def run():
    global slot_bypass_0302
    global slot_abort
    global slot_row
    global slot_msg
    global slot_acc_buttons
    global slot_rand_acc_mapping
    global slot_clr_acc_rows_picsum
    global slot_row
    global slot_clr_acc_abort
    global slot_abort
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_row
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_account_selection
    global slot_user_selected_acc_num_liab
    global slot_acc_num
    global slot_abort
    global slot_msg
    global channel_id
    global slot_rand_acc_mapping
    global slot_abort
    global slot_account_selection
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_rand_acc_mapping
    global slot_rand_acc_mapping
    global channel_id
    global slot_abort
    global slot_row
    global slot_acc_buttons
    global slot_rand_acc_mapping
    if slot_bypass_0302:
        slot_acc_bal_response = """<?xml version="1.0" encoding="UTF-8"?>\n
    <env:Envelope
        xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:wsa="http://www.w3.org/2005/08/addressing">
        <env:Header>
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/AccountService/GetAccountList</wsa:Action>
            <wsa:MessageID>urn:05862214-c306-11ed-b4d0-0021f6efda0a</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005xiiOBV_7Dg^T_I9h8if00CGLK0000tf
                    </instra:tracking.ecid>
                    <instra:tracking.FlowEventId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">434318839
                    </instra:tracking.FlowEventId>
                    <instra:tracking.FlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">20402868
                    </instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OR^FsZXDg^T_I9p2if1^4BkQ0000go
                    </instra:tracking.CorrelationFlowId>
                    <instra:tracking.quiescing.SCAEntityId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">10005
                    </instra:tracking.quiescing.SCAEntityId>
                </wsa:ReferenceParameters>
            </wsa:ReplyTo>
            <wsa:FaultTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
            </wsa:FaultTo>
        </env:Header>
        <env:Body>
            <GetAccountDetailsResponse
                xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
                xmlns:ns51="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetAccountDetails"
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/Account/V1/GetAccountDetails">
                <ns52:MessageHeader
                    xmlns:ns52="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                    <ns52:ServiceId>0302</ns52:ServiceId>
                    <ns52:ServiceRequestorId>DPA</ns52:ServiceRequestorId>
                    <ns52:ServiceProviderId>CORE</ns52:ServiceProviderId>
                    <ns52:RequestID>DPA1678866614236</ns52:RequestID>
                    <ns52:TimeStamp>20220218</ns52:TimeStamp>
                    <ns52:RequestLifeCycleStage>RESP</ns52:RequestLifeCycleStage>
                    <ns52:MessageStatus>Y</ns52:MessageStatus>
                </ns52:MessageHeader>
                <ns51:MessageResponseBody>
                    <ns55:AccountInformation
                        xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/AccountInformation">
                        <ns55:AccountDetails>
                            <ns55:AccountDetail>
                                <ns55:BranchIdentifier>005</ns55:BranchIdentifier>
                                <ns55:AccountIdentifier>024101038744601</ns55:AccountIdentifier>
                                <ns55:Currency>AED</ns55:Currency>
                                <ns55:AdressDescription>HOVNONUPBFTYJPHBXCUVVSVJLLJDSH</ns55:AdressDescription>
                                <ns55:AcountStatement>NORM</ns55:AcountStatement>
                                <ns55:RecordStatement>O</ns55:RecordStatement>
                                <ns55:CustomerIdentifier>8795819</ns55:CustomerIdentifier>
                                <ns55:AccountClass>CA01</ns55:AccountClass>
                                <ns55:AccountOpeningDate>03-DEC-2016</ns55:AccountOpeningDate>
                                <ns62:PostalAddress
                                    xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                    <ns62:AddressLine>
                                        <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                        <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                        <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                        <ns62:AddressLine4>XXXXXXX</ns62:AddressLine4>
                                    </ns62:AddressLine>
                                </ns62:PostalAddress>
                                <ns55:AlternateAccountIdentifier>005520879581902</ns55:AlternateAccountIdentifier>
                                <ns55:AccountType>U</ns55:AccountType>
                                <ns55:ChequeBookFlag>Y</ns55:ChequeBookFlag>
                                <ns55:PassbookFlag>N</ns55:PassbookFlag>
                                <ns55:ATMFlag>Y</ns55:ATMFlag>
                                <ns55:AccountFrozenFlag>N</ns55:AccountFrozenFlag>
                                <ns55:AccountStatus>Y</ns55:AccountStatus>
                                <ns55:AccountStateBlacklistedFlag>N</ns55:AccountStateBlacklistedFlag>
                                <ns55:PostalAllowed>Y</ns55:PostalAllowed>
                                <ns55:AccountStatNoCredit>N</ns55:AccountStatNoCredit>
                                <ns55:AccountStatNoDebit>N</ns55:AccountStatNoDebit>
                                <ns55:AccountStatementInformation>
                                    <ns55:AccountStatementPay>N</ns55:AccountStatementPay>
                                    <ns55:AccountStatementCycles>
                                        <ns55:AccountStatementCycle/>
                                        <ns55:AccountStatementCycle>M</ns55:AccountStatementCycle>
                                        <ns55:AccountStatementCycle/>
                                    </ns55:AccountStatementCycles>
                                    <ns55:AccountStatementDays>
                                        <ns55:AccountStatementDay/>
                                        <ns55:AccountStatementDay>31</ns55:AccountStatementDay>
                                        <ns55:AccountStatementDay/>
                                    </ns55:AccountStatementDays>
                                    <ns55:AccountStatementTypes>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>D</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                    </ns55:AccountStatementTypes>
                                    <ns55:PreveousStatementBalances>
                                        <ns55:PreveousStatementBalance>0</ns55:PreveousStatementBalance>
                                        <ns55:PreveousStatementBalance/>
                                        <ns55:PreveousStatementBalance/>
                                    </ns55:PreveousStatementBalances>
                                    <ns55:PreveousStatementDates>
                                        <ns55:PreveousStatementDate>14-NOV-2017</ns55:PreveousStatementDate>
                                        <ns55:PreveousStatementDate/>
                                        <ns55:PreveousStatementDate/>
                                    </ns55:PreveousStatementDates>
                                    <ns55:PreveousStatementNumbers>
                                        <ns55:PreveousStatementNumber/>
                                        <ns55:PreveousStatementNumber/>
                                        <ns55:PreveousStatementNumber/>
                                    </ns55:PreveousStatementNumbers>
                                </ns55:AccountStatementInformation>
                                <ns55:ACYMTDToverCredit>0</ns55:ACYMTDToverCredit>
                                <ns55:AllowBackPeriodEntry>N</ns55:AllowBackPeriodEntry>
                                <ns55:DailyATMLimit>0</ns55:DailyATMLimit>
                                <ns55:ATMCountLimit>0</ns55:ATMCountLimit>
                                <ns55:AutoProvRequest/>
                                <ns55:AutoReorderCheque/>
                                <ns55:AutoReorderChequeRequest>N</ns55:AutoReorderChequeRequest>
                                <ns55:ClearingAccountNumber>0879581902</ns55:ClearingAccountNumber>
                                <ns55:ClearingBankCode>024</ns55:ClearingBankCode>
                                <ns55:AutoCreditExchangeRateLimit/>
                                <ns55:CreditGL>211110010</ns55:CreditGL>
                                <ns55:CreditHOLine>HO0000001</ns55:CreditHOLine>
                                <ns55:AccountDormantDate>12-NOV-2018</ns55:AccountDormantDate>
                                <ns55:AccountDormantDay>365</ns55:AccountDormantDay>
                                <ns55:DormacyRemoveFlag>M</ns55:DormacyRemoveFlag>
                                <ns55:CentralBankDebitLine>CB0000001</ns55:CentralBankDebitLine>
                                <ns55:DebitGL>172040005</ns55:DebitGL>
                                <ns55:DebitHOLine>HO0000001</ns55:DebitHOLine>
                                <ns55:SamedayStatementReversalFlag>N</ns55:SamedayStatementReversalFlag>
                                <ns55:ExposureCategory>N</ns55:ExposureCategory>
                                <ns55:IBANAccountNumber>AE800240005520879581902</ns55:IBANAccountNumber>
                                <ns55:InheritReporting/>
                                <ns55:LastCurrencyConvertionDate>0</ns55:LastCurrencyConvertionDate>
                                <ns55:LatestRunningBalance>N</ns55:LatestRunningBalance>
                                <ns55:MinimumRequiredBalance/>
                                <ns55:FundCreditAdvanceNotice>N</ns55:FundCreditAdvanceNotice>
                                <ns55:NettingRequiredFlag>N</ns55:NettingRequiredFlag>
                                <ns55:OfflineLimit>0</ns55:OfflineLimit>
                                <ns55:AutoDebitExchangeRateLimit/>
                                <ns55:ProductList/>
                                <ns55:ProvCurrencyType>L</ns55:ProvCurrencyType>
                                <ns55:ReferralRequiredFlag>N</ns55:ReferralRequiredFlag>
                                <ns55:RegCCAvailability/>
                                <ns55:RegCCAvailableFunds/>
                                <ns55:RegApplicable/>
                                <ns55:RegEndDate/>
                                <ns55:AutoStatusChangeFlag>N</ns55:AutoStatusChangeFlag>
                                <ns55:SubLimit>0</ns55:SubLimit>
                                <ns55:SweepType/>
                                <ns55:OverdraftLimit>0</ns55:OverdraftLimit>
                                <ns55:ReceivableTrackingFlag>Y</ns55:ReceivableTrackingFlag>
                                <ns55:TransactionCodeList/>
                                <ns55:TypeOfCheque/>
                                <ns55:UNCOLFundsLimit>0</ns55:UNCOLFundsLimit>
                                <ns55:PositivePayAccount/>
                                <ns55:OpeningBalance>0</ns55:OpeningBalance>
                                <ns55:CurrentBalance>0</ns55:CurrentBalance>
                                <ns55:AvailableBalance>0</ns55:AvailableBalance>
                                <ns55:UNCOLBalance>0</ns55:UNCOLBalance>
                                <ns55:DateLastCR>20170325</ns55:DateLastCR>
                                <ns55:DateLastDR>20171111</ns55:DateLastDR>
                                <ns55:JointAccountFlag>S</ns55:JointAccountFlag>
                                <ns55:InternetBankingFlag>N</ns55:InternetBankingFlag>
                                <ns55:SMSBankingFlag>Y</ns55:SMSBankingFlag>
                                <ns55:MobileBankingFlag>N</ns55:MobileBankingFlag>
                                <ns55:IVRFlag>Y</ns55:IVRFlag>
                                <ns55:EmailID/>
                                <ns55:ChequeBookType>MUMAYYAZ</ns55:ChequeBookType>
                                <ns55:CentralBankCreditLine>CB0000001</ns55:CentralBankCreditLine>
                                <ns55:ProfitRate/>
                                <ns55:ESTMTFlag>Y</ns55:ESTMTFlag>
                                <ns55:IOPSPayeeAccount/>
                                <ns55:MTDTOVDR>0</ns55:MTDTOVDR>
                                <ns55:ACY_BKD_AMT>0</ns55:ACY_BKD_AMT>
                                <ns55:ACCR_DR>0</ns55:ACCR_DR>
                                <ns55:ACCR_CR>0</ns55:ACCR_CR>
                                <ns55:LineIdentifier/>
                                <ns55:AutoReorderChequeLevel/>
                                <ns55:CreditLimitReversalDate>03-DEC-2016</ns55:CreditLimitReversalDate>
                                <ns55:CreditLimitStartDate>03-DEC-2016</ns55:CreditLimitStartDate>
                                <ns55:CreditTransactionLimit/>
                                <ns55:DisplayIBANInAdvance/>
                                <ns55:ExposeCategory/>
                                <ns55:SubmitLateralRunningBalance>0</ns55:SubmitLateralRunningBalance>
                                <ns55:SubmitLateralSerialNumber>0</ns55:SubmitLateralSerialNumber>
                                <ns55:OverDraftTime/>
                                <ns55:OverLineOverDraftTime/>
                                <ns55:PrintPreveousSerialNumber>0</ns55:PrintPreveousSerialNumber>
                                <ns55:PreveousSerialNumber>0</ns55:PreveousSerialNumber>
                                <ns55:PreveousOverDraftDate/>
                                <ns55:PreveousPGNumber>0</ns55:PreveousPGNumber>
                                <ns55:PrintPreveousRunningBalance>0</ns55:PrintPreveousRunningBalance>
                                <ns55:PreveousTermDipositOverDraftTime/>
                                <ns55:RegisterCreditCardAvailable/>
                                <ns55:RegisterCreditCardAvailableFunds/>
                                <ns55:RegisterEndDate/>
                                <ns55:RegisterStartDate/>
                                <ns55:TermDepositOverDraftEndDate/>
                                <ns55:TermDepositOverDraftLimitEndDate/>
                                <ns55:TermDepositOverDraftLimitStartDate/>
                                <ns55:TermDepositOverDraftTime/>
                                <ns55:TermDepositOverDraftStartDate/>
                                <ns55:LienAccount/>
                                <ns55:ProfitReturnAccount/>
                                <ns55:Nominees>
                                    <ns55:Nominee/>
                                    <ns55:Nominee/>
                                </ns55:Nominees>
                                <ns55:NameInCheques>
                                    <ns55:NameInCheque>CHECKBOOK_NAME_18795819</ns55:NameInCheque>
                                    <ns55:NameInCheque/>
                                </ns55:NameInCheques>
                                <ns55:GenerateStatmentMVs>
                                    <ns55:GenerateStatmentMV>N</ns55:GenerateStatmentMV>
                                    <ns55:GenerateStatmentMV>N</ns55:GenerateStatmentMV>
                                    <ns55:GenerateStatmentMV>N</ns55:GenerateStatmentMV>
                                </ns55:GenerateStatmentMVs>
                            </ns55:AccountDetail>
                            <ns55:AccountDetail>
                                <ns55:BranchIdentifier>005</ns55:BranchIdentifier>
                                <ns55:AccountIdentifier>005520879581901</ns55:AccountIdentifier>
                                <ns55:Currency>AED</ns55:Currency>
                                <ns55:AdressDescription>XOTGHRRIUIMYFTAPWKHAKHOJWGVAY</ns55:AdressDescription>
                                <ns55:AcountStatement>NORM</ns55:AcountStatement>
                                <ns55:RecordStatement>O</ns55:RecordStatement>
                                <ns55:CustomerIdentifier>8795819</ns55:CustomerIdentifier>
                                <ns55:AccountClass>CA01</ns55:AccountClass>
                                <ns55:AccountOpeningDate>21-JAN-2006</ns55:AccountOpeningDate>
                                <ns62:PostalAddress
                                    xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                    <ns62:AddressLine>
                                        <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                        <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                        <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                        <ns62:AddressLine4>XXXXXXX</ns62:AddressLine4>
                                    </ns62:AddressLine>
                                </ns62:PostalAddress>
                                <ns55:AlternateAccountIdentifier>005520879581901</ns55:AlternateAccountIdentifier>
                                <ns55:AccountType>U</ns55:AccountType>
                                <ns55:ChequeBookFlag>Y</ns55:ChequeBookFlag>
                                <ns55:PassbookFlag>N</ns55:PassbookFlag>
                                <ns55:ATMFlag>Y</ns55:ATMFlag>
                                <ns55:AccountFrozenFlag>N</ns55:AccountFrozenFlag>
                                <ns55:AccountStatus>N</ns55:AccountStatus>
                                <ns55:AccountStateBlacklistedFlag>N</ns55:AccountStateBlacklistedFlag>
                                <ns55:PostalAllowed>Y</ns55:PostalAllowed>
                                <ns55:AccountStatNoCredit>N</ns55:AccountStatNoCredit>
                                <ns55:AccountStatNoDebit>N</ns55:AccountStatNoDebit>
                                <ns55:AccountStatementInformation>
                                    <ns55:AccountStatementPay>N</ns55:AccountStatementPay>
                                    <ns55:AccountStatementCycles>
                                        <ns55:AccountStatementCycle/>
                                        <ns55:AccountStatementCycle>S</ns55:AccountStatementCycle>
                                        <ns55:AccountStatementCycle/>
                                    </ns55:AccountStatementCycles>
                                    <ns55:AccountStatementDays>
                                        <ns55:AccountStatementDay/>
                                        <ns55:AccountStatementDay>6</ns55:AccountStatementDay>
                                        <ns55:AccountStatementDay/>
                                    </ns55:AccountStatementDays>
                                    <ns55:AccountStatementTypes>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>D</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                    </ns55:AccountStatementTypes>
                                    <ns55:PreveousStatementBalances>
                                        <ns55:PreveousStatementBalance>28444.64</ns55:PreveousStatementBalance>
                                        <ns55:PreveousStatementBalance>0</ns55:PreveousStatementBalance>
                                        <ns55:PreveousStatementBalance>0</ns55:PreveousStatementBalance>
                                    </ns55:PreveousStatementBalances>
                                    <ns55:PreveousStatementDates>
                                        <ns55:PreveousStatementDate>30-JUN-2017</ns55:PreveousStatementDate>
                                        <ns55:PreveousStatementDate/>
                                        <ns55:PreveousStatementDate/>
                                    </ns55:PreveousStatementDates>
                                    <ns55:PreveousStatementNumbers>
                                        <ns55:PreveousStatementNumber>14</ns55:PreveousStatementNumber>
                                        <ns55:PreveousStatementNumber>0</ns55:PreveousStatementNumber>
                                        <ns55:PreveousStatementNumber>0</ns55:PreveousStatementNumber>
                                    </ns55:PreveousStatementNumbers>
                                </ns55:AccountStatementInformation>
                                <ns55:ACYMTDToverCredit>0</ns55:ACYMTDToverCredit>
                                <ns55:AllowBackPeriodEntry>Y</ns55:AllowBackPeriodEntry>
                                <ns55:DailyATMLimit>0</ns55:DailyATMLimit>
                                <ns55:ATMCountLimit>0</ns55:ATMCountLimit>
                                <ns55:AutoProvRequest>N</ns55:AutoProvRequest>
                                <ns55:AutoReorderCheque/>
                                <ns55:AutoReorderChequeRequest>N</ns55:AutoReorderChequeRequest>
                                <ns55:ClearingAccountNumber>0879581901</ns55:ClearingAccountNumber>
                                <ns55:ClearingBankCode>024</ns55:ClearingBankCode>
                                <ns55:AutoCreditExchangeRateLimit>0</ns55:AutoCreditExchangeRateLimit>
                                <ns55:CreditGL>211110010</ns55:CreditGL>
                                <ns55:CreditHOLine>HO0000001</ns55:CreditHOLine>
                                <ns55:AccountDormantDate/>
                                <ns55:AccountDormantDay>365</ns55:AccountDormantDay>
                                <ns55:DormacyRemoveFlag>M</ns55:DormacyRemoveFlag>
                                <ns55:CentralBankDebitLine>CB0000001</ns55:CentralBankDebitLine>
                                <ns55:DebitGL>172040005</ns55:DebitGL>
                                <ns55:DebitHOLine>HO0000001</ns55:DebitHOLine>
                                <ns55:SamedayStatementReversalFlag>N</ns55:SamedayStatementReversalFlag>
                                <ns55:ExposureCategory>Y</ns55:ExposureCategory>
                                <ns55:IBANAccountNumber>AE100240005520879581901</ns55:IBANAccountNumber>
                                <ns55:InheritReporting>Y</ns55:InheritReporting>
                                <ns55:LastCurrencyConvertionDate>0</ns55:LastCurrencyConvertionDate>
                                <ns55:LatestRunningBalance>N</ns55:LatestRunningBalance>
                                <ns55:MinimumRequiredBalance>0</ns55:MinimumRequiredBalance>
                                <ns55:FundCreditAdvanceNotice>N</ns55:FundCreditAdvanceNotice>
                                <ns55:NettingRequiredFlag>N</ns55:NettingRequiredFlag>
                                <ns55:OfflineLimit/>
                                <ns55:AutoDebitExchangeRateLimit>0</ns55:AutoDebitExchangeRateLimit>
                                <ns55:ProductList>D</ns55:ProductList>
                                <ns55:ProvCurrencyType>A</ns55:ProvCurrencyType>
                                <ns55:ReferralRequiredFlag>Y</ns55:ReferralRequiredFlag>
                                <ns55:RegCCAvailability>N</ns55:RegCCAvailability>
                                <ns55:RegCCAvailableFunds>N</ns55:RegCCAvailableFunds>
                                <ns55:RegApplicable>N</ns55:RegApplicable>
                                <ns55:RegEndDate>N</ns55:RegEndDate>
                                <ns55:AutoStatusChangeFlag>N</ns55:AutoStatusChangeFlag>
                                <ns55:SubLimit>0</ns55:SubLimit>
                                <ns55:SweepType>0</ns55:SweepType>
                                <ns55:OverdraftLimit>0</ns55:OverdraftLimit>
                                <ns55:ReceivableTrackingFlag>Y</ns55:ReceivableTrackingFlag>
                                <ns55:TransactionCodeList>D</ns55:TransactionCodeList>
                                <ns55:TypeOfCheque>C</ns55:TypeOfCheque>
                                <ns55:UNCOLFundsLimit>0</ns55:UNCOLFundsLimit>
                                <ns55:PositivePayAccount>N</ns55:PositivePayAccount>
                                <ns55:OpeningBalance>32088.64</ns55:OpeningBalance>
                                <ns55:CurrentBalance>29169.38</ns55:CurrentBalance>
                                <ns55:AvailableBalance>29061.91</ns55:AvailableBalance>
                                <ns55:UNCOLBalance>0</ns55:UNCOLBalance>
                                <ns55:DateLastCR>20220428</ns55:DateLastCR>
                                <ns55:DateLastDR>20220522</ns55:DateLastDR>
                                <ns55:JointAccountFlag>S</ns55:JointAccountFlag>
                                <ns55:InternetBankingFlag>N</ns55:InternetBankingFlag>
                                <ns55:SMSBankingFlag>Y</ns55:SMSBankingFlag>
                                <ns55:MobileBankingFlag>N</ns55:MobileBankingFlag>
                                <ns55:IVRFlag>Y</ns55:IVRFlag>
                                <ns55:EmailID/>
                                <ns55:ChequeBookType>MUMAYYAZ</ns55:ChequeBookType>
                                <ns55:CentralBankCreditLine>CB0000001</ns55:CentralBankCreditLine>
                                <ns55:ProfitRate/>
                                <ns55:ESTMTFlag>Y</ns55:ESTMTFlag>
                                <ns55:IOPSPayeeAccount>N</ns55:IOPSPayeeAccount>
                                <ns55:MTDTOVDR>19129.2</ns55:MTDTOVDR>
                                <ns55:ACY_BKD_AMT>107.47</ns55:ACY_BKD_AMT>
                                <ns55:ACCR_DR>0</ns55:ACCR_DR>
                                <ns55:ACCR_CR>0</ns55:ACCR_CR>
                                <ns55:LineIdentifier/>
                                <ns55:AutoReorderChequeLevel/>
                                <ns55:CreditLimitReversalDate/>
                                <ns55:CreditLimitStartDate/>
                                <ns55:CreditTransactionLimit/>
                                <ns55:DisplayIBANInAdvance/>
                                <ns55:ExposeCategory/>
                                <ns55:SubmitLateralRunningBalance/>
                                <ns55:SubmitLateralSerialNumber/>
                                <ns55:OverDraftTime/>
                                <ns55:OverLineOverDraftTime/>
                                <ns55:PrintPreveousSerialNumber/>
                                <ns55:PreveousSerialNumber/>
                                <ns55:PreveousOverDraftDate/>
                                <ns55:PreveousPGNumber/>
                                <ns55:PrintPreveousRunningBalance/>
                                <ns55:PreveousTermDipositOverDraftTime/>
                                <ns55:RegisterCreditCardAvailable/>
                                <ns55:RegisterCreditCardAvailableFunds/>
                                <ns55:RegisterEndDate/>
                                <ns55:RegisterStartDate/>
                                <ns55:TermDepositOverDraftEndDate/>
                                <ns55:TermDepositOverDraftLimitEndDate/>
                                <ns55:TermDepositOverDraftLimitStartDate/>
                                <ns55:TermDepositOverDraftTime/>
                                <ns55:TermDepositOverDraftStartDate/>
                                <ns55:LienAccount/>
                                <ns55:ProfitReturnAccount/>
                                <ns55:Nominees>
                                    <ns55:Nominee/>
                                    <ns55:Nominee/>
                                </ns55:Nominees>
                                <ns55:NameInCheques>
                                    <ns55:NameInCheque/>
                                    <ns55:NameInCheque/>
                                </ns55:NameInCheques>
                                <ns55:GenerateStatmentMVs>
                                    <ns55:GenerateStatmentMV/>
                                    <ns55:GenerateStatmentMV/>
                                    <ns55:GenerateStatmentMV/>
                                </ns55:GenerateStatmentMVs>
                            </ns55:AccountDetail>
                            <ns55:AccountDetail>
                                <ns55:BranchIdentifier>005</ns55:BranchIdentifier>
                                <ns55:AccountIdentifier>005580879581901</ns55:AccountIdentifier>
                                <ns55:Currency>AED</ns55:Currency>
                                <ns55:AdressDescription>YCEBTJCBMOZNHDQXZJZTZWDHPBBKJ</ns55:AdressDescription>
                                <ns55:AcountStatement>NORM</ns55:AcountStatement>
                                <ns55:RecordStatement>O</ns55:RecordStatement>
                                <ns55:CustomerIdentifier>8795819</ns55:CustomerIdentifier>
                                <ns55:AccountClass>SA01</ns55:AccountClass>
                                <ns55:AccountOpeningDate>24-MAR-2004</ns55:AccountOpeningDate>
                                <ns62:PostalAddress
                                    xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                    <ns62:AddressLine>
                                        <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                        <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                        <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                        <ns62:AddressLine4>XXXXXXX</ns62:AddressLine4>
                                    </ns62:AddressLine>
                                </ns62:PostalAddress>
                                <ns55:AlternateAccountIdentifier>005580879581901</ns55:AlternateAccountIdentifier>
                                <ns55:AccountType>S</ns55:AccountType>
                                <ns55:ChequeBookFlag>N</ns55:ChequeBookFlag>
                                <ns55:PassbookFlag>N</ns55:PassbookFlag>
                                <ns55:ATMFlag>Y</ns55:ATMFlag>
                                <ns55:AccountFrozenFlag>N</ns55:AccountFrozenFlag>
                                <ns55:AccountStatus>Y</ns55:AccountStatus>
                                <ns55:AccountStateBlacklistedFlag>N</ns55:AccountStateBlacklistedFlag>
                                <ns55:PostalAllowed>Y</ns55:PostalAllowed>
                                <ns55:AccountStatNoCredit>N</ns55:AccountStatNoCredit>
                                <ns55:AccountStatNoDebit>N</ns55:AccountStatNoDebit>
                                <ns55:AccountStatementInformation>
                                    <ns55:AccountStatementPay>N</ns55:AccountStatementPay>
                                    <ns55:AccountStatementCycles>
                                        <ns55:AccountStatementCycle>S</ns55:AccountStatementCycle>
                                        <ns55:AccountStatementCycle>Q</ns55:AccountStatementCycle>
                                        <ns55:AccountStatementCycle/>
                                    </ns55:AccountStatementCycles>
                                    <ns55:AccountStatementDays>
                                        <ns55:AccountStatementDay>6</ns55:AccountStatementDay>
                                        <ns55:AccountStatementDay>6</ns55:AccountStatementDay>
                                        <ns55:AccountStatementDay/>
                                    </ns55:AccountStatementDays>
                                    <ns55:AccountStatementTypes>
                                        <ns55:AccountStatementType>D</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                    </ns55:AccountStatementTypes>
                                    <ns55:PreveousStatementBalances>
                                        <ns55:PreveousStatementBalance>35.24</ns55:PreveousStatementBalance>
                                        <ns55:PreveousStatementBalance>0</ns55:PreveousStatementBalance>
                                        <ns55:PreveousStatementBalance>0</ns55:PreveousStatementBalance>
                                    </ns55:PreveousStatementBalances>
                                    <ns55:PreveousStatementDates>
                                        <ns55:PreveousStatementDate>14-NOV-2017</ns55:PreveousStatementDate>
                                        <ns55:PreveousStatementDate/>
                                        <ns55:PreveousStatementDate/>
                                    </ns55:PreveousStatementDates>
                                    <ns55:PreveousStatementNumbers>
                                        <ns55:PreveousStatementNumber>29</ns55:PreveousStatementNumber>
                                        <ns55:PreveousStatementNumber>0</ns55:PreveousStatementNumber>
                                        <ns55:PreveousStatementNumber>0</ns55:PreveousStatementNumber>
                                    </ns55:PreveousStatementNumbers>
                                </ns55:AccountStatementInformation>
                                <ns55:ACYMTDToverCredit>0</ns55:ACYMTDToverCredit>
                                <ns55:AllowBackPeriodEntry>Y</ns55:AllowBackPeriodEntry>
                                <ns55:DailyATMLimit>0</ns55:DailyATMLimit>
                                <ns55:ATMCountLimit>0</ns55:ATMCountLimit>
                                <ns55:AutoProvRequest>N</ns55:AutoProvRequest>
                                <ns55:AutoReorderCheque/>
                                <ns55:AutoReorderChequeRequest>N</ns55:AutoReorderChequeRequest>
                                <ns55:ClearingAccountNumber>005580879581901</ns55:ClearingAccountNumber>
                                <ns55:ClearingBankCode>024</ns55:ClearingBankCode>
                                <ns55:AutoCreditExchangeRateLimit>0</ns55:AutoCreditExchangeRateLimit>
                                <ns55:CreditGL>212110010</ns55:CreditGL>
                                <ns55:CreditHOLine>HO0000001</ns55:CreditHOLine>
                                <ns55:AccountDormantDate>12-NOV-2018</ns55:AccountDormantDate>
                                <ns55:AccountDormantDay>365</ns55:AccountDormantDay>
                                <ns55:DormacyRemoveFlag>M</ns55:DormacyRemoveFlag>
                                <ns55:CentralBankDebitLine>CB0000001</ns55:CentralBankDebitLine>
                                <ns55:DebitGL>212110010</ns55:DebitGL>
                                <ns55:DebitHOLine>HO0000001</ns55:DebitHOLine>
                                <ns55:SamedayStatementReversalFlag>N</ns55:SamedayStatementReversalFlag>
                                <ns55:ExposureCategory>N</ns55:ExposureCategory>
                                <ns55:IBANAccountNumber>AE260240005580879581901</ns55:IBANAccountNumber>
                                <ns55:InheritReporting>Y</ns55:InheritReporting>
                                <ns55:LastCurrencyConvertionDate>0</ns55:LastCurrencyConvertionDate>
                                <ns55:LatestRunningBalance>N</ns55:LatestRunningBalance>
                                <ns55:MinimumRequiredBalance>0</ns55:MinimumRequiredBalance>
                                <ns55:FundCreditAdvanceNotice>N</ns55:FundCreditAdvanceNotice>
                                <ns55:NettingRequiredFlag>N</ns55:NettingRequiredFlag>
                                <ns55:OfflineLimit/>
                                <ns55:AutoDebitExchangeRateLimit>0</ns55:AutoDebitExchangeRateLimit>
                                <ns55:ProductList>D</ns55:ProductList>
                                <ns55:ProvCurrencyType>A</ns55:ProvCurrencyType>
                                <ns55:ReferralRequiredFlag>Y</ns55:ReferralRequiredFlag>
                                <ns55:RegCCAvailability>N</ns55:RegCCAvailability>
                                <ns55:RegCCAvailableFunds>N</ns55:RegCCAvailableFunds>
                                <ns55:RegApplicable>N</ns55:RegApplicable>
                                <ns55:RegEndDate>N</ns55:RegEndDate>
                                <ns55:AutoStatusChangeFlag>N</ns55:AutoStatusChangeFlag>
                                <ns55:SubLimit>0</ns55:SubLimit>
                                <ns55:SweepType>0</ns55:SweepType>
                                <ns55:OverdraftLimit>0</ns55:OverdraftLimit>
                                <ns55:ReceivableTrackingFlag>Y</ns55:ReceivableTrackingFlag>
                                <ns55:TransactionCodeList>D</ns55:TransactionCodeList>
                                <ns55:TypeOfCheque/>
                                <ns55:UNCOLFundsLimit>0</ns55:UNCOLFundsLimit>
                                <ns55:PositivePayAccount>N</ns55:PositivePayAccount>
                                <ns55:OpeningBalance>0</ns55:OpeningBalance>
                                <ns55:CurrentBalance>0</ns55:CurrentBalance>
                                <ns55:AvailableBalance>0</ns55:AvailableBalance>
                                <ns55:UNCOLBalance>0</ns55:UNCOLBalance>
                                <ns55:DateLastCR>20120726</ns55:DateLastCR>
                                <ns55:DateLastDR>20171111</ns55:DateLastDR>
                                <ns55:JointAccountFlag>S</ns55:JointAccountFlag>
                                <ns55:InternetBankingFlag>N</ns55:InternetBankingFlag>
                                <ns55:SMSBankingFlag>Y</ns55:SMSBankingFlag>
                                <ns55:MobileBankingFlag>N</ns55:MobileBankingFlag>
                                <ns55:IVRFlag>Y</ns55:IVRFlag>
                                <ns55:EmailID/>
                                <ns55:ChequeBookType/>
                                <ns55:CentralBankCreditLine>CB0000001</ns55:CentralBankCreditLine>
                                <ns55:ProfitRate>0</ns55:ProfitRate>
                                <ns55:ESTMTFlag>N</ns55:ESTMTFlag>
                                <ns55:IOPSPayeeAccount>N</ns55:IOPSPayeeAccount>
                                <ns55:MTDTOVDR>0</ns55:MTDTOVDR>
                                <ns55:ACY_BKD_AMT>0</ns55:ACY_BKD_AMT>
                                <ns55:ACCR_DR>0</ns55:ACCR_DR>
                                <ns55:ACCR_CR>0</ns55:ACCR_CR>
                                <ns55:LineIdentifier/>
                                <ns55:AutoReorderChequeLevel/>
                                <ns55:CreditLimitReversalDate/>
                                <ns55:CreditLimitStartDate/>
                                <ns55:CreditTransactionLimit/>
                                <ns55:DisplayIBANInAdvance/>
                                <ns55:ExposeCategory/>
                                <ns55:SubmitLateralRunningBalance/>
                                <ns55:SubmitLateralSerialNumber/>
                                <ns55:OverDraftTime/>
                                <ns55:OverLineOverDraftTime/>
                                <ns55:PrintPreveousSerialNumber/>
                                <ns55:PreveousSerialNumber/>
                                <ns55:PreveousOverDraftDate/>
                                <ns55:PreveousPGNumber/>
                                <ns55:PrintPreveousRunningBalance/>
                                <ns55:PreveousTermDipositOverDraftTime/>
                                <ns55:RegisterCreditCardAvailable/>
                                <ns55:RegisterCreditCardAvailableFunds/>
                                <ns55:RegisterEndDate/>
                                <ns55:RegisterStartDate/>
                                <ns55:TermDepositOverDraftEndDate/>
                                <ns55:TermDepositOverDraftLimitEndDate/>
                                <ns55:TermDepositOverDraftLimitStartDate/>
                                <ns55:TermDepositOverDraftTime/>
                                <ns55:TermDepositOverDraftStartDate/>
                                <ns55:LienAccount/>
                                <ns55:ProfitReturnAccount/>
                                <ns55:Nominees>
                                    <ns55:Nominee/>
                                    <ns55:Nominee/>
                                </ns55:Nominees>
                                <ns55:NameInCheques>
                                    <ns55:NameInCheque/>
                                    <ns55:NameInCheque/>
                                </ns55:NameInCheques>
                                <ns55:GenerateStatmentMVs>
                                    <ns55:GenerateStatmentMV/>
                                    <ns55:GenerateStatmentMV/>
                                    <ns55:GenerateStatmentMV/>
                                </ns55:GenerateStatmentMVs>
                            </ns55:AccountDetail>
                        </ns55:AccountDetails>
                    </ns55:AccountInformation>
                    <ns51:TransactionInformation>
                        <ns51:TransactionReference>DPA1678866614236</ns51:TransactionReference>
                        <ns51:TransactionFlag>S</ns51:TransactionFlag>
                    </ns51:TransactionInformation>
                </ns51:MessageResponseBody>
            </GetAccountDetailsResponse>
        </env:Body>
    </env:Envelope>"""
    
    import json
    import hashlib
    
    response_dict_bal = xml_to_dict(slot_acc_bal_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_row = []
    slot_msg = ""
    
    
    slot_acc_buttons = []
    slot_rand_acc_mapping = {}
    
    
    try:
        if get_value_of(response_dict_bal, "AccountDetails") and get_value_of(
            response_dict_bal, "AccountDetails"
        ).get("AccountDetail"):
            if type(get_value_of(response_dict_bal, "AccountDetail")) != list:
                temp = []
                temp.append(get_value_of(response_dict_bal, "AccountDetail"))
            else:
                temp = get_value_of(response_dict_bal, "AccountDetail")
            for x in temp:
                if (
                    x.get("RecordStatement") == "O"
                    and x.get("Currency") == "AED"
                    and x.get("AccountStatus") == "N"
                    and x.get("JointAccountFlag") == "S"
                ):
                    acc_num = x.get("AccountIdentifier")
                    acc_num = (
                        acc_num[:3]
                        + "-"
                        + acc_num[3:6]
                        + "-"
                        + acc_num[6:8]
                        + "XXXXX-"
                        + acc_num[-2:]
                    )
                    acc_type = ""
                    if x.get("AccountClass").startswith("SA"):
                        acc_type = "Savings"
                        slot_abort = "no"
                    elif x.get("AccountClass").startswith("CA"):
                        acc_type = "Current"
                        slot_abort = "no"
                    else:
                        continue
                    slot_row.append(
                        {
                            "logo": MINIO_URL_INTERNAL + "/files/picsum_assets/accounts.png",
                            "acc_type": acc_type,
                            "acc_no": acc_num,
                            "currency": x.get("Currency"),
                            "balance": f'{float(x.get("AvailableBalance")):,.2f}',
                        }
                    )
                    hash_acc_num = hashlib.sha256(str(acc_num).encode("utf-8")).hexdigest()
                    slot_rand_acc_mapping[hash_acc_num] = x
                    slot_acc_buttons.append(
                        {
                            "title": acc_type,
                            "description": x.get("AccountIdentifier")[:3]
                            + "-"
                            + x.get("AccountIdentifier")[3:6]
                            + "-"
                            + x.get("AccountIdentifier")[6:8]
                            + "X" * 5
                            + "-"
                            + x.get("AccountIdentifier")[-2:],
                            "payload": hash_acc_num,
                            "type": "payload",
                        }
                    )
    
            # print("slot_acc_list ===> ", slot_acc_list)
            if len(slot_rand_acc_mapping) == 0:
                slot_account_selection = {}
                slot_user_selected_acc_num_liab = ""
                slot_acc_num = ""
    
                slot_abort = "no_accounts_found"
                slot_msg = "You don't have any account in DIB to make the payment"
    
            elif len(slot_rand_acc_mapping) == 1:
                # print("user has single account.. setting details...")
                slot_abort = "one_acc"
                slot_account_selection = [i for i in slot_rand_acc_mapping.values()][0]
                # print("user account ===> ", slot_acc_num)
        elif get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode"):
    
            if get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode") == "IF-XML-007":
                slot_abort = "no_accounts_found"
    
            else:
                error_code = get_value_of(response_dict_bal, "FaultDetails").get(
                    "ErrorCode"
                )
                slot_msg = get_value_of(response_dict_bal, "ErrorDescription")
                slot_txn_log_to_producer = log_stage(
                    "Final Response",
                    "System Aborted",
                    f"Get Account List API Invalid Response {error_code}",
                )
            # slot_final_status="System Aborted"
    
    except:
        slot_abort = "yes"
        slot_msg = "You don't have any Account in DIB"
        slot_txn_log_to_producer = log_stage(
            "Final Response",
            "System Aborted",
            f"Get Account List API Invalid Response",
        )
        # slot_txn_log_to_producer = log_stage("Final Response","User Aborted")
        # slot_final_status="User Aborted"
    
    #slot_clr_acc_rows_picsum = slot_row = json.dumps(slot_row)
    # print("slot_row",slot_row)
    
    slot_clr_acc_abort = slot_abort
    
