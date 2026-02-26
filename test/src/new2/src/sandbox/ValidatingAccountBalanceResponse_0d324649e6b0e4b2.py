def run():
    global slot_bypass_account
    global slot_bypass_account
    global slot_abort
    global slot_user_accounts_fstl
    global slot_afes_account_status
    global slot_abort
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_acc_iterator
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_abort
    global channel_id
    global slot_user_accounts_fstl
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_user_accounts_fstl
    global slot_user_accounts_fstl
    global channel_id
    slot_bypass_account = False
    # slot_bypass_account made to False
    
    import json
    
    if slot_bypass_account:
        slot_acc_bal_response = """
        <env:Envelope xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:wsa="http://www.w3.org/2005/08/addressing">
        <env:Header>
            <wsa:Action>http://xmlns.soa.dib.ae/wsdl/AccountService/GetAccountList</wsa:Action>
            <wsa:MessageID>urn:668e2f49-0d00-11ef-83cb-0021f68ea719</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">
                        0065yg80fwhDg^T_I9k3yf001C01000BCI</instra:tracking.ecid>
                    <instra:tracking.FlowEventId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">
                        942453168</instra:tracking.FlowEventId>
                    <instra:tracking.FlowId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">
                        39509301</instra:tracking.FlowId>
                    <instra:tracking.CorrelationFlowId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">
                        0000OxMmg_4Dg^T_I9w0yf1aEA^B000EUa</instra:tracking.CorrelationFlowId>
                    <instra:tracking.quiescing.SCAEntityId
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">10005</instra:tracking.quiescing.SCAEntityId>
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
                    <ns52:RequestID>DPA1715148079201</ns52:RequestID>
                    <ns52:TimeStamp>20220218</ns52:TimeStamp>
                    <ns52:RequestLifeCycleStage>RESP</ns52:RequestLifeCycleStage>
                    <ns52:MessageStatus>Y</ns52:MessageStatus>
                </ns52:MessageHeader>
                <ns51:MessageResponseBody>
                    <ns55:AccountInformation
                        xmlns:ns55="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Account/AccountInformation">
                        <ns55:AccountDetails>
                            <ns55:AccountDetail>
                                <ns55:BranchIdentifier>023</ns55:BranchIdentifier>
                                <ns55:AccountIdentifier>023134264745801</ns55:AccountIdentifier>
                                <ns55:Currency>AED</ns55:Currency>
                                <ns55:AdressDescription>CUKTSRKAZZUQFROKOGWEEW</ns55:AdressDescription>
                                <ns55:AcountStatement>NORM</ns55:AcountStatement>
                                <ns55:RecordStatement>1</ns55:RecordStatement>
                                <ns55:CustomerIdentifier>2647458</ns55:CustomerIdentifier>
                                <ns55:AccountClass>CCAC</ns55:AccountClass>
                                <ns55:AccountOpeningDate>19-MAY-2022</ns55:AccountOpeningDate>
                                <ns62:PostalAddress
                                    xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                    <ns62:AddressLine>
                                        <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                        <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                        <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                        <ns62:AddressLine4>XXXXXXX</ns62:AddressLine4>
                                    </ns62:AddressLine>
                                </ns62:PostalAddress>
                                <ns55:AlternateAccountIdentifier>023134264745801</ns55:AlternateAccountIdentifier>
                                <ns55:AccountType>U</ns55:AccountType>
                                <ns55:ChequeBookFlag>N</ns55:ChequeBookFlag>
                                <ns55:PassbookFlag>N</ns55:PassbookFlag>
                                <ns55:ATMFlag>N</ns55:ATMFlag>
                                <ns55:AccountFrozenFlag>N</ns55:AccountFrozenFlag>
                                <ns55:AccountStatus>N</ns55:AccountStatus>
                                <ns55:AccountStateBlacklistedFlag>N</ns55:AccountStateBlacklistedFlag>
                                <ns55:PostalAllowed>Y</ns55:PostalAllowed>
                                <ns55:AccountStatNoCredit>N</ns55:AccountStatNoCredit>
                                <ns55:AccountStatNoDebit>N</ns55:AccountStatNoDebit>
                                <ns55:AccountStatementInformation>
                                    <ns55:AccountStatementPay>N</ns55:AccountStatementPay>
                                    <ns55:AccountStatementCycles>
                                        <ns55:AccountStatementCycle>A</ns55:AccountStatementCycle>
                                        <ns55:AccountStatementCycle />
                                        <ns55:AccountStatementCycle />
                                    </ns55:AccountStatementCycles>
                                    <ns55:AccountStatementDays>
                                        <ns55:AccountStatementDay>12</ns55:AccountStatementDay>
                                        <ns55:AccountStatementDay />
                                        <ns55:AccountStatementDay />
                                    </ns55:AccountStatementDays>
                                    <ns55:AccountStatementTypes>
                                        <ns55:AccountStatementType>D</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                    </ns55:AccountStatementTypes>
                                    <ns55:PreveousStatementBalances>
                                        <ns55:PreveousStatementBalance />
                                        <ns55:PreveousStatementBalance />
                                        <ns55:PreveousStatementBalance />
                                    </ns55:PreveousStatementBalances>
                                    <ns55:PreveousStatementDates>
                                        <ns55:PreveousStatementDate />
                                        <ns55:PreveousStatementDate />
                                        <ns55:PreveousStatementDate />
                                    </ns55:PreveousStatementDates>
                                    <ns55:PreveousStatementNumbers>
                                        <ns55:PreveousStatementNumber />
                                        <ns55:PreveousStatementNumber />
                                        <ns55:PreveousStatementNumber />
                                    </ns55:PreveousStatementNumbers>
                                </ns55:AccountStatementInformation>
                                <ns55:ACYMTDToverCredit>0</ns55:ACYMTDToverCredit>
                                <ns55:AllowBackPeriodEntry>Y</ns55:AllowBackPeriodEntry>
                                <ns55:DailyATMLimit />
                                <ns55:ATMCountLimit />
                                <ns55:AutoProvRequest>N</ns55:AutoProvRequest>
                                <ns55:AutoReorderCheque />
                                <ns55:AutoReorderChequeRequest>N</ns55:AutoReorderChequeRequest>
                                <ns55:ClearingAccountNumber>4264745801</ns55:ClearingAccountNumber>
                                <ns55:ClearingBankCode>024</ns55:ClearingBankCode>
                                <ns55:AutoCreditExchangeRateLimit />
                                <ns55:CreditGL>211110050</ns55:CreditGL>
                                <ns55:CreditHOLine>HO0000001</ns55:CreditHOLine>
                                <ns55:AccountDormantDate />
                                <ns55:AccountDormantDay />
                                <ns55:DormacyRemoveFlag>M</ns55:DormacyRemoveFlag>
                                <ns55:CentralBankDebitLine>CB0000001</ns55:CentralBankDebitLine>
                                <ns55:DebitGL>211110050</ns55:DebitGL>
                                <ns55:DebitHOLine>HO0000001</ns55:DebitHOLine>
                                <ns55:SamedayStatementReversalFlag>N</ns55:SamedayStatementReversalFlag>
                                <ns55:ExposureCategory>N</ns55:ExposureCategory>
                                <ns55:IBANAccountNumber>AE020240023134264745801</ns55:IBANAccountNumber>
                                <ns55:InheritReporting>Y</ns55:InheritReporting>
                                <ns55:LastCurrencyConvertionDate>0</ns55:LastCurrencyConvertionDate>
                                <ns55:LatestRunningBalance>N</ns55:LatestRunningBalance>
                                <ns55:MinimumRequiredBalance />
                                <ns55:FundCreditAdvanceNotice />
                                <ns55:NettingRequiredFlag>N</ns55:NettingRequiredFlag>
                                <ns55:OfflineLimit />
                                <ns55:AutoDebitExchangeRateLimit />
                                <ns55:ProductList>D</ns55:ProductList>
                                <ns55:ProvCurrencyType>L</ns55:ProvCurrencyType>
                                <ns55:ReferralRequiredFlag>Y</ns55:ReferralRequiredFlag>
                                <ns55:RegCCAvailability>N</ns55:RegCCAvailability>
                                <ns55:RegCCAvailableFunds>N</ns55:RegCCAvailableFunds>
                                <ns55:RegApplicable>N</ns55:RegApplicable>
                                <ns55:RegEndDate>N</ns55:RegEndDate>
                                <ns55:AutoStatusChangeFlag>N</ns55:AutoStatusChangeFlag>
                                <ns55:SubLimit />
                                <ns55:SweepType />
                                <ns55:OverdraftLimit />
                                <ns55:ReceivableTrackingFlag>Y</ns55:ReceivableTrackingFlag>
                                <ns55:TransactionCodeList>D</ns55:TransactionCodeList>
                                <ns55:TypeOfCheque>C</ns55:TypeOfCheque>
                                <ns55:UNCOLFundsLimit />
                                <ns55:PositivePayAccount>N</ns55:PositivePayAccount>
                                <ns55:OpeningBalance>0</ns55:OpeningBalance>
                                <ns55:CurrentBalance>0</ns55:CurrentBalance>
                                <ns55:AvailableBalance>0</ns55:AvailableBalance>
                                <ns55:UNCOLBalance>0</ns55:UNCOLBalance>
                                <ns55:DateLastCR />
                                <ns55:DateLastDR />
                                <ns55:JointAccountFlag>S</ns55:JointAccountFlag>
                                <ns55:InternetBankingFlag>Y</ns55:InternetBankingFlag>
                                <ns55:SMSBankingFlag>N</ns55:SMSBankingFlag>
                                <ns55:MobileBankingFlag>Y</ns55:MobileBankingFlag>
                                <ns55:IVRFlag>Y</ns55:IVRFlag>
                                <ns55:EmailID />
                                <ns55:ChequeBookType />
                                <ns55:CentralBankCreditLine>CB0000001</ns55:CentralBankCreditLine>
                                <ns55:ProfitRate />
                                <ns55:ESTMTFlag>Y</ns55:ESTMTFlag>
                                <ns55:IOPSPayeeAccount>N</ns55:IOPSPayeeAccount>
                                <ns55:MTDTOVDR>0</ns55:MTDTOVDR>
                                <ns55:ACY_BKD_AMT>0</ns55:ACY_BKD_AMT>
                                <ns55:ACCR_DR>0</ns55:ACCR_DR>
                                <ns55:ACCR_CR>0</ns55:ACCR_CR>
                                <ns55:LineIdentifier />
                                <ns55:AutoReorderChequeLevel />
                                <ns55:CreditLimitReversalDate />
                                <ns55:CreditLimitStartDate />
                                <ns55:CreditTransactionLimit />
                                <ns55:DisplayIBANInAdvance />
                                <ns55:ExposeCategory />
                                <ns55:SubmitLateralRunningBalance />
                                <ns55:SubmitLateralSerialNumber />
                                <ns55:OverDraftTime />
                                <ns55:OverLineOverDraftTime />
                                <ns55:PrintPreveousSerialNumber />
                                <ns55:PreveousSerialNumber />
                                <ns55:PreveousOverDraftDate />
                                <ns55:PreveousPGNumber />
                                <ns55:PrintPreveousRunningBalance />
                                <ns55:PreveousTermDipositOverDraftTime />
                                <ns55:RegisterCreditCardAvailable />
                                <ns55:RegisterCreditCardAvailableFunds />
                                <ns55:RegisterEndDate />
                                <ns55:RegisterStartDate />
                                <ns55:TermDepositOverDraftEndDate />
                                <ns55:TermDepositOverDraftLimitEndDate />
                                <ns55:TermDepositOverDraftLimitStartDate>19-MAY-2022</ns55:TermDepositOverDraftLimitStartDate>
                                <ns55:TermDepositOverDraftTime />
                                <ns55:TermDepositOverDraftStartDate>19-MAY-2022</ns55:TermDepositOverDraftStartDate>
                                <ns55:LienAccount />
                                <ns55:ProfitReturnAccount />
                                <ns55:Nominees>
                                    <ns55:Nominee />
                                    <ns55:Nominee />
                                </ns55:Nominees>
                                <ns55:NameInCheques>
                                    <ns55:NameInCheque>CHECKBOOK_NAME_12647458</ns55:NameInCheque>
                                    <ns55:NameInCheque />
                                </ns55:NameInCheques>
                                <ns55:GenerateStatmentMVs>
                                    <ns55:GenerateStatmentMV>N</ns55:GenerateStatmentMV>
                                    <ns55:GenerateStatmentMV />
                                    <ns55:GenerateStatmentMV />
                                </ns55:GenerateStatmentMVs>
                            </ns55:AccountDetail>
                            <ns55:AccountDetail>
                                <ns55:BranchIdentifier>023</ns55:BranchIdentifier>
                                <ns55:AccountIdentifier>023580264745801</ns55:AccountIdentifier>
                                <ns55:Currency>AED</ns55:Currency>
                                <ns55:AdressDescription>HTGWKIVRYKP</ns55:AdressDescription>
                                <ns55:AcountStatement>NORM</ns55:AcountStatement>
                                <ns55:RecordStatement>1</ns55:RecordStatement>
                                <ns55:CustomerIdentifier>2647458</ns55:CustomerIdentifier>
                                <ns55:AccountClass>SA01</ns55:AccountClass>
                                <ns55:AccountOpeningDate>03-MAR-2022</ns55:AccountOpeningDate>
                                <ns62:PostalAddress
                                    xmlns:ns62="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress">
                                    <ns62:AddressLine>
                                        <ns62:AddressLine1>XXXXXXX</ns62:AddressLine1>
                                        <ns62:AddressLine2>XXXXXXX</ns62:AddressLine2>
                                        <ns62:AddressLine3>XXXXXXX</ns62:AddressLine3>
                                        <ns62:AddressLine4>XXXXXXX</ns62:AddressLine4>
                                    </ns62:AddressLine>
                                </ns62:PostalAddress>
                                <ns55:AlternateAccountIdentifier>023580264745801</ns55:AlternateAccountIdentifier>
                                <ns55:AccountType>S</ns55:AccountType>
                                <ns55:ChequeBookFlag>N</ns55:ChequeBookFlag>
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
                                        <ns55:AccountStatementCycle />
                                        <ns55:AccountStatementCycle>Q</ns55:AccountStatementCycle>
                                        <ns55:AccountStatementCycle />
                                    </ns55:AccountStatementCycles>
                                    <ns55:AccountStatementDays>
                                        <ns55:AccountStatementDay />
                                        <ns55:AccountStatementDay>6</ns55:AccountStatementDay>
                                        <ns55:AccountStatementDay />
                                    </ns55:AccountStatementDays>
                                    <ns55:AccountStatementTypes>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>D</ns55:AccountStatementType>
                                        <ns55:AccountStatementType>N</ns55:AccountStatementType>
                                    </ns55:AccountStatementTypes>
                                    <ns55:PreveousStatementBalances>
                                        <ns55:PreveousStatementBalance />
                                        <ns55:PreveousStatementBalance />
                                        <ns55:PreveousStatementBalance />
                                    </ns55:PreveousStatementBalances>
                                    <ns55:PreveousStatementDates>
                                        <ns55:PreveousStatementDate />
                                        <ns55:PreveousStatementDate />
                                        <ns55:PreveousStatementDate />
                                    </ns55:PreveousStatementDates>
                                    <ns55:PreveousStatementNumbers>
                                        <ns55:PreveousStatementNumber />
                                        <ns55:PreveousStatementNumber />
                                        <ns55:PreveousStatementNumber />
                                    </ns55:PreveousStatementNumbers>
                                </ns55:AccountStatementInformation>
                                <ns55:ACYMTDToverCredit>0</ns55:ACYMTDToverCredit>
                                <ns55:AllowBackPeriodEntry>Y</ns55:AllowBackPeriodEntry>
                                <ns55:DailyATMLimit>0</ns55:DailyATMLimit>
                                <ns55:ATMCountLimit>0</ns55:ATMCountLimit>
                                <ns55:AutoProvRequest>N</ns55:AutoProvRequest>
                                <ns55:AutoReorderCheque />
                                <ns55:AutoReorderChequeRequest>N</ns55:AutoReorderChequeRequest>
                                <ns55:ClearingAccountNumber>023580264745801</ns55:ClearingAccountNumber>
                                <ns55:ClearingBankCode>024</ns55:ClearingBankCode>
                                <ns55:AutoCreditExchangeRateLimit />
                                <ns55:CreditGL>212110010</ns55:CreditGL>
                                <ns55:CreditHOLine>HO0000001</ns55:CreditHOLine>
                                <ns55:AccountDormantDate />
                                <ns55:AccountDormantDay />
                                <ns55:DormacyRemoveFlag>M</ns55:DormacyRemoveFlag>
                                <ns55:CentralBankDebitLine>CB0000001</ns55:CentralBankDebitLine>
                                <ns55:DebitGL>212110010</ns55:DebitGL>
                                <ns55:DebitHOLine>HO0000001</ns55:DebitHOLine>
                                <ns55:SamedayStatementReversalFlag>N</ns55:SamedayStatementReversalFlag>
                                <ns55:ExposureCategory>Y</ns55:ExposureCategory>
                                <ns55:IBANAccountNumber>AE110240023580264745801</ns55:IBANAccountNumber>
                                <ns55:InheritReporting>Y</ns55:InheritReporting>
                                <ns55:LastCurrencyConvertionDate>0</ns55:LastCurrencyConvertionDate>
                                <ns55:LatestRunningBalance>N</ns55:LatestRunningBalance>
                                <ns55:MinimumRequiredBalance />
                                <ns55:FundCreditAdvanceNotice />
                                <ns55:NettingRequiredFlag>N</ns55:NettingRequiredFlag>
                                <ns55:OfflineLimit />
                                <ns55:AutoDebitExchangeRateLimit />
                                <ns55:ProductList>D</ns55:ProductList>
                                <ns55:ProvCurrencyType>L</ns55:ProvCurrencyType>
                                <ns55:ReferralRequiredFlag>Y</ns55:ReferralRequiredFlag>
                                <ns55:RegCCAvailability>N</ns55:RegCCAvailability>
                                <ns55:RegCCAvailableFunds>N</ns55:RegCCAvailableFunds>
                                <ns55:RegApplicable>N</ns55:RegApplicable>
                                <ns55:RegEndDate>N</ns55:RegEndDate>
                                <ns55:AutoStatusChangeFlag>N</ns55:AutoStatusChangeFlag>
                                <ns55:SubLimit />
                                <ns55:SweepType />
                                <ns55:OverdraftLimit />
                                <ns55:ReceivableTrackingFlag>Y</ns55:ReceivableTrackingFlag>
                                <ns55:TransactionCodeList>D</ns55:TransactionCodeList>
                                <ns55:TypeOfCheque />
                                <ns55:UNCOLFundsLimit />
                                <ns55:PositivePayAccount>N</ns55:PositivePayAccount>
                                <ns55:OpeningBalance>43000</ns55:OpeningBalance>
                                <ns55:CurrentBalance>44200</ns55:CurrentBalance>
                                <ns55:AvailableBalance>43000</ns55:AvailableBalance>
                                <ns55:UNCOLBalance>1200</ns55:UNCOLBalance>
                                <ns55:DateLastCR>20240129</ns55:DateLastCR>
                                <ns55:DateLastDR>20220517</ns55:DateLastDR>
                                <ns55:JointAccountFlag>S</ns55:JointAccountFlag>
                                <ns55:InternetBankingFlag>Y</ns55:InternetBankingFlag>
                                <ns55:SMSBankingFlag>N</ns55:SMSBankingFlag>
                                <ns55:MobileBankingFlag>Y</ns55:MobileBankingFlag>
                                <ns55:IVRFlag>Y</ns55:IVRFlag>
                                <ns55:EmailID />
                                <ns55:ChequeBookType />
                                <ns55:CentralBankCreditLine>CB0000001</ns55:CentralBankCreditLine>
                                <ns55:ProfitRate>.1</ns55:ProfitRate>
                                <ns55:ESTMTFlag>Y</ns55:ESTMTFlag>
                                <ns55:IOPSPayeeAccount>N</ns55:IOPSPayeeAccount>
                                <ns55:MTDTOVDR>60000</ns55:MTDTOVDR>
                                <ns55:ACY_BKD_AMT>0</ns55:ACY_BKD_AMT>
                                <ns55:ACCR_DR>0</ns55:ACCR_DR>
                                <ns55:ACCR_CR>8.58</ns55:ACCR_CR>
                                <ns55:LineIdentifier />
                                <ns55:AutoReorderChequeLevel />
                                <ns55:CreditLimitReversalDate />
                                <ns55:CreditLimitStartDate />
                                <ns55:CreditTransactionLimit />
                                <ns55:DisplayIBANInAdvance />
                                <ns55:ExposeCategory />
                                <ns55:SubmitLateralRunningBalance />
                                <ns55:SubmitLateralSerialNumber />
                                <ns55:OverDraftTime />
                                <ns55:OverLineOverDraftTime />
                                <ns55:PrintPreveousSerialNumber />
                                <ns55:PreveousSerialNumber />
                                <ns55:PreveousOverDraftDate />
                                <ns55:PreveousPGNumber />
                                <ns55:PrintPreveousRunningBalance />
                                <ns55:PreveousTermDipositOverDraftTime />
                                <ns55:RegisterCreditCardAvailable />
                                <ns55:RegisterCreditCardAvailableFunds />
                                <ns55:RegisterEndDate />
                                <ns55:RegisterStartDate />
                                <ns55:TermDepositOverDraftEndDate />
                                <ns55:TermDepositOverDraftLimitEndDate />
                                <ns55:TermDepositOverDraftLimitStartDate />
                                <ns55:TermDepositOverDraftTime />
                                <ns55:TermDepositOverDraftStartDate />
                                <ns55:LienAccount />
                                <ns55:ProfitReturnAccount />
                                <ns55:Nominees>
                                    <ns55:Nominee />
                                    <ns55:Nominee />
                                </ns55:Nominees>
                                <ns55:NameInCheques>
                                    <ns55:NameInCheque>CHECKBOOK_NAME_12647458</ns55:NameInCheque>
                                    <ns55:NameInCheque />
                                </ns55:NameInCheques>
                                <ns55:GenerateStatmentMVs>
                                    <ns55:GenerateStatmentMV>N</ns55:GenerateStatmentMV>
                                    <ns55:GenerateStatmentMV />
                                    <ns55:GenerateStatmentMV />
                                </ns55:GenerateStatmentMVs>
                            </ns55:AccountDetail>
                        </ns55:AccountDetails>
                    </ns55:AccountInformation>
                    <ns51:TransactionInformation>
                        <ns51:TransactionReference>DPA1715148079201</ns51:TransactionReference>
                        <ns51:TransactionFlag>S</ns51:TransactionFlag>
                    </ns51:TransactionInformation>
                </ns51:MessageResponseBody>
            </GetAccountDetailsResponse>
        </env:Body>
    </env:Envelope>
        
        """
    response_dict_bal = xml_to_dict(slot_acc_bal_response)
    slot_abort = "yes"
    
    slot_user_accounts_fstl = {}
    
    
    try:
        if get_value_of(response_dict_bal, "AccountDetails") and get_value_of(
            response_dict_bal, "AccountDetails"
        ).get("AccountDetail"):
            accounts_from_api = []
            if type(get_value_of(response_dict_bal, "AccountDetail")) != list:
                accounts_from_api.append(get_value_of(response_dict_bal, "AccountDetail"))
            else:
                accounts_from_api = get_value_of(response_dict_bal, "AccountDetail")
    
            for account in accounts_from_api:
                if account.get("RecordStatement") == "O":
                    if account.get("AccountClass").startswith("SA"):
                        acc_type = "Saving"
                    elif account.get("AccountClass").startswith("CA"):
                        acc_type = "Current"
                    else:
                        continue
    
                    account |= {"acc_type": acc_type}
                    slot_user_accounts_fstl[account["AccountIdentifier"]] = account
    
            slot_acc_iterator = list(slot_user_accounts_fstl.keys())
    
            if len(slot_user_accounts_fstl) == 0:
                slot_abort = "no_accounts_found"
    
            else:
                slot_abort = "no"
    
        elif get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode"):
    
            if get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode") == "IF-XML-007":
                slot_abort = "no_accounts_found"
    
            else:
                error_code = get_value_of(response_dict_bal, "FaultDetails").get("ErrorCode")
                slot_msg = get_value_of(response_dict_bal, "ErrorDescription")
                slot_txn_log_to_producer = log_stage(
                    "Final Response",
                    "System Aborted",
                    f"Get Account List API Invalid Response {error_code}",
                )
    except:
        slot_abort = "yes"
        slot_msg = "You don't have any Account in DIB"
        slot_txn_log_to_producer = log_stage(
            "Final Response",
            "System Aborted",
            f"Get Account List API Invalid Response",
        )
    
    slot_afes_account_status = slot_abort
