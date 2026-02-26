def run():
    global slot_offer_desc
    global slot_min_amount_limit
    global slot_max_amt
    global slot_tenor_list
    global slot_tenor_dict
    global slot_user_tenor_list
    global slot_row_offer
    global slot_row_tenor
    global slot_abort
    global slot_msg
    global slot_producttype
    global slot_productcategory
    global slot_tenor_code
    global slot_profitrate
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_segment_type
    global slot_scheme_type
    global slot_LOSProductID
    global slot_offer_active
    global slot_acc_num
    global slot_iban_num
    global slot_FirstInstallmentStartDate
    global slot_FirstInstallmentStartDate_temp
    global slot_msg
    global slot_profit_rate_picsum
    global slot_productcode
    global slot_ContractNo_List
    global slot_Product_List
    global slot_tenor_liability_List
    global slot_NoOfEmiDue_List
    global slot_EmiAmount_List
    global slot_PrincipalOutStanding_List
    global slot_FutureProfit_List
    global slot_OutstandingBalanceAmount_List
    global slot_loans_to_be_closed
    global slot_profit_rate
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_loans_to_be_closed
    global slot_response_1433
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_abort
    global slot_offer_active
    global slot_producttype
    global slot_productcategory
    global slot_productcode
    global slot_offer_desc
    global slot_LOSProductID
    global slot_min_amount_limit
    global slot_segment_type
    global slot_scheme_type
    global channel_id
    global slot_total_outstanding_amt
    global slot_loans_to_be_closed
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_logo
    global slot_acc_num_t
    global slot_user_tenor_list
    global slot_tenor_list
    global slot_tenor_dict
    global slot_row_tenor
    global slot_user_tenor_list
    global slot_profit_rate_picsum_temp
    global slot_user_tenor_list
    global slot_min_amount_limit
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_FirstInstallmentStartDate
    global slot_FirstInstallmentStartDate_temp
    global slot_SalaryAmount
    global slot_SalaryDate
    global channel_id
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_msg
    global slot_txn_log_to_producer
    global slot_acc_num_t
    global slot_employer_mod
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_net_amt_per_tenor
    global slot_user_tenor_list
    global slot_profit_rate_picsum
    global slot_profit_rate_picsum_temp
    global slot_row_tenor
    global channel_id
    global channel_id
    global slot_total_outstanding_amt
    global slot_total_outstanding_amt
    global slot_net_amt_per_tenor
    global slot_net_amt_per_tenor
    global slot_profit_rate_picsum
    global slot_total_outstanding_amt
    global slot_total_outstanding_amt
    global slot_total_outstanding_amt
    global slot_tenor_dict
    global slot_profit_rate
    global slot_acc_num_t
    global slot_tenor_dict
    global slot_profit_rate
    global slot_acc_num_t
    global slot_tenor_dict
    global slot_total_outstanding_amt
    global slot_tenor_list
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_row_tenor
    global slot_abort
    global slot_total_outstanding_amt
    global slot_msg
    global slot_txn_log_to_producer
    global slot_total_outstanding_amt
    global slot_user_tenor_list
    global channel_id
    global slot_MonthlySalary
    global slot_MonthlySalary
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_user_tenor_list
    global slot_user_tenor_list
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
    
    
    
    """slot_response_1433 =<PFPostTransferResponse
        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:wsa="http://www.w3.org/2005/08/addressing"
        xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension"
        xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
        <MessageResponseHeader>
            <ns1:ServiceId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1433
            </ns1:ServiceId>
            <ns1:ServiceRequestorId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA
            </ns1:ServiceRequestorId>
            <ns1:ServiceProviderId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
            </ns1:ServiceProviderId>
            <ns1:RequestID
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000100055921
            </ns1:RequestID>
            <Language
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
                <ns1:TimeStamp
                    xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230605
                </ns1:TimeStamp>
                <ns1:RequestLifeCycleStage
                    xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
                </ns1:RequestLifeCycleStage>
                <ns1:MessageStatus
                    xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
                </ns1:MessageStatus>
            </MessageResponseHeader>
            <MessageResponseBody>
                <StatusCode>GTWCCNT0000</StatusCode>
                <StatusDescription>Success</StatusDescription>
                <IsCustomerConsent>Y</IsCustomerConsent>
                <OTPRequired/>
                <SecurityQuestionRequired/>
                <ProductConfigs>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>DER</productcode>
                        <productdesc>REWARDS - PREAPPROVED ASSET - CONSUMER CARD</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>2103</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>100000</upperlimit>
                        <rfield1>DED</rfield1>
                        <rfield2>CE</rfield2>
                        <rfield3>5000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCC</productcode>
                        <productdesc>CLASSIC - PREAPPROVED ASSET - PRIME CARD</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>1086</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>100000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>5000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCG</productcode>
                        <productdesc>GOLD - PREAPPROVED ASSET - PRIME CARD</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>1087</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>125000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>5000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>DEP</productcode>
                        <productdesc>PLATINUM - PREAPPROVED ASSET - CONSUMER CARD</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>2119</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>DED</rfield1>
                        <rfield2>CE</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCP</productcode>
                        <productdesc>PLATINUM - PREAPPROVED ASSET - PRIME CARD</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>1088</scheme_type>
                        <lowerlimit>5000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>5000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKP</productcode>
                        <productdesc>PLATINUM - PREAPPROVED ASSET - EK</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>2223</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>5000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKS</productcode>
                        <productdesc>SIGNATURE - PREAPPROVED ASSET - EK</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>2193</scheme_type>
                        <lowerlimit>20000</lowerlimit>
                        <upperlimit>250000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCS</productcode>
                        <productdesc>SIGNATURE - PREAPPROVED ASSET - PRIME CARD</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>1089</scheme_type>
                        <lowerlimit>20000</lowerlimit>
                        <upperlimit>250000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCI</productcode>
                        <productdesc>INFINITE - PREAPPROVED ASSET - PRIME CARD</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>1090</scheme_type>
                        <lowerlimit>50000</lowerlimit>
                        <upperlimit>1000000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>20000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARD</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKI</productcode>
                        <productdesc>INFINITE - PREAPPROVED ASSET - EK</productdesc>
                        <segment_type>532</segment_type>
                        <scheme_type>2208</scheme_type>
                        <lowerlimit>30000</lowerlimit>
                        <upperlimit>1000000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>20000</rfield3>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCC</productcode>
                        <productdesc>CLASSIC - STL</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>1031</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>100000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>DER</productcode>
                        <productdesc>REWARDS - STL - CONSUMER CARD</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>2092</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>100000</upperlimit>
                        <rfield1>DED</rfield1>
                        <rfield2>CE</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCG</productcode>
                        <productdesc>GOLD - STL</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>1032</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>125000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCP</productcode>
                        <productdesc>PLATINUM - STL</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>1033</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKP</productcode>
                        <productdesc>PLATINUM - STL - EK</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>2213</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>DEP</productcode>
                        <productdesc>PLATINUM - STL - CONSUMER CARD</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>2108</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>DED</rfield1>
                        <rfield2>CE</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCS</productcode>
                        <productdesc>SIGNATURE - STL</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>1034</scheme_type>
                        <lowerlimit>20000</lowerlimit>
                        <upperlimit>250000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKS</productcode>
                        <productdesc>SIGNATURE - STL - EK</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>2183</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit>250000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCI</productcode>
                        <productdesc>INFINITE - STL</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>1035</scheme_type>
                        <lowerlimit>20000</lowerlimit>
                        <upperlimit>300000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>20000</rfield3>
                        <rfield4>N</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTL</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKI</productcode>
                        <productdesc>INFINITE - STL - EK</productdesc>
                        <segment_type>527</segment_type>
                        <scheme_type>2198</scheme_type>
                        <lowerlimit>30000</lowerlimit>
                        <upperlimit>1000000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>20000</rfield3>
                        <rfield4>W</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>DER</productcode>
                        <productdesc>REWARDS - STL NON-TML - CONSUMER CARD</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>2105</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>100000</upperlimit>
                        <rfield1>DED</rfield1>
                        <rfield2>CE</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCC</productcode>
                        <productdesc>CLASSIC - STL NON-TML</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>1096</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>100000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCG</productcode>
                        <productdesc>GOLD - STL NON-TML</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>1097</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>125000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKP</productcode>
                        <productdesc>PLATINUM - STL NON-TML - EK</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>2225</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>DEP</productcode>
                        <productdesc>PLATINUM - STL NON-TML - CONSUMER CARD</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>2121</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>DED</rfield1>
                        <rfield2>CE</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCP</productcode>
                        <productdesc>PLATINUM - STL NON-TML</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>1099</scheme_type>
                        <lowerlimit>3000</lowerlimit>
                        <upperlimit>150000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>4000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCS</productcode>
                        <productdesc>SIGNATURE - STL NON-TML</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>1100</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit>250000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKS</productcode>
                        <productdesc>SIGNATURE - STL NON-TML - EK</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>1096</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit>250000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>15000</rfield3>
                        <rfield4>B</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>SCI</productcode>
                        <productdesc>INFINITE - STL NON-TML</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>1098</scheme_type>
                        <lowerlimit>50000</lowerlimit>
                        <upperlimit>300000</upperlimit>
                        <rfield1>SC</rfield1>
                        <rfield2>LP</rfield2>
                        <rfield3>20000</rfield3>
                        <rfield4>N</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>CARDSTLNTML</producttype>
                        <productcategory>CREDIT</productcategory>
                        <code>COVR_CRD</code>
                        <description>PRIME CARD</description>
                        <productcode>EKI</productcode>
                        <productdesc>INFINITE - STL NON-TML - EK</productdesc>
                        <segment_type>534</segment_type>
                        <scheme_type>2210</scheme_type>
                        <lowerlimit>30000</lowerlimit>
                        <upperlimit>1000000</upperlimit>
                        <rfield1>EK</rfield1>
                        <rfield2>TB</rfield2>
                        <rfield3>20000</rfield3>
                        <rfield4>W</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>PF</producttype>
                        <productcategory>PERSONAL</productcategory>
                        <code>SUKMUR</code>
                        <description>PREAPPROVED</description>
                        <productcode>PREAPPROVED</productcode>
                        <productdesc>SUKUK MURABAHA - PREAPPROVED</productdesc>
                        <segment_type>561</segment_type>
                        <scheme_type>1167</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit/>
                        <rfield1>PF</rfield1>
                        <rfield2/>
                        <rfield3/>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>PF-STAFF</producttype>
                        <productcategory>PERSONAL</productcategory>
                        <code>SUKMUR</code>
                        <description>PREAPPROVED</description>
                        <productcode>PREAPPROVED</productcode>
                        <productdesc>SUKUK MURABAHA - PREAPPROVED</productdesc>
                        <segment_type>555</segment_type>
                        <scheme_type>1161</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit/>
                        <rfield1>PF</rfield1>
                        <rfield2/>
                        <rfield3/>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>PF-STL</producttype>
                        <productcategory>PERSONAL</productcategory>
                        <code>SUKMUR</code>
                        <description>PREAPPROVED</description>
                        <productcode>PREAPPROVED</productcode>
                        <productdesc>SUKUK MURABAHA - PREAPPROVED</productdesc>
                        <segment_type>555</segment_type>
                        <scheme_type>1161</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit/>
                        <rfield1>PF</rfield1>
                        <rfield2/>
                        <rfield3/>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>PF-TOPUP</producttype>
                        <productcategory>PERSONAL</productcategory>
                        <code>SUKMURLC</code>
                        <description>PREAPPROVED</description>
                        <productcode>PREAPPROVED</productcode>
                        <productdesc>SUKUK MURABAHA LC - PREAPPROVED</productdesc>
                        <segment_type>568</segment_type>
                        <scheme_type>1174</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit/>
                        <rfield1>PF</rfield1>
                        <rfield2/>
                        <rfield3/>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5/>
                    </ConfigDetail>
                    <ConfigDetail>
                        <producttype>PF-TOPUPSTL</producttype>
                        <productcategory>PERSONAL</productcategory>
                        <code>SUKMURLC</code>
                        <description>SUKUK MURABAHA-LIABILITY CONSOL</description>
                        <productcode>TOPUPSTL</productcode>
                        <productdesc>SUKUK MURABAHA LC - STL</productdesc>
                        <segment_type>562</segment_type>
                        <scheme_type>1168</scheme_type>
                        <lowerlimit>10000</lowerlimit>
                        <upperlimit/>
                        <rfield1>PF</rfield1>
                        <rfield2/>
                        <rfield3/>
                        <rfield4>WAJAHA</rfield4>
                        <rfield5>7.5</rfield5>
                    </ConfigDetail>
                </ProductConfigs>
                <PostTransferResDetails>
                    <EmployerCode>1357</EmployerCode>
                    <EmployerName>UAE Armed Forces. General Head Quarters</EmployerName>
                    <SalaryAmount>90000.00</SalaryAmount>
                    <DateOfJoining>20080723</DateOfJoining>
                </PostTransferResDetails>
                <OfferDetails>
                    <PersonalLCSTL>
                        <LiabilitySTLConsolidation>
                            <MonthsCompleted>19</MonthsCompleted>
                            <ContractNo>027MO59143190003</ContractNo>
                            <Product>MO73</Product>
                            <Tenor>60</Tenor>
                            <NoOfEmiDue>0</NoOfEmiDue>
                            <EmiAmount>3376</EmiAmount>
                            <PrincipalOutStanding>0</PrincipalOutStanding>
                            <FutureProfit>0</FutureProfit>
                            <OutstandingBalanceAmount>45700</OutstandingBalanceAmount>
                            <AccountNo>027520000540201</AccountNo>
                            <ProfitRate>16</ProfitRate>
                            <StartDate>20141115</StartDate>
                        </LiabilitySTLConsolidation>
                        <LiabilitySTLConsolidation>
                            <MonthsCompleted>9</MonthsCompleted>
                            <ContractNo>027MO59143190003</ContractNo>
                            <Product>MO42</Product>
                            <Tenor>60</Tenor>
                            <NoOfEmiDue>0</NoOfEmiDue>
                            <EmiAmount>3376</EmiAmount>
                            <PrincipalOutStanding>0</PrincipalOutStanding>
                            <FutureProfit>0</FutureProfit>
                            <OutstandingBalanceAmount>45700</OutstandingBalanceAmount>
                            <AccountNo>027520000540201</AccountNo>
                            <ProfitRate>16</ProfitRate>
                            <StartDate>20141115</StartDate>
                        </LiabilitySTLConsolidation>
                        <LiabilitySTLConsolidation>
                            <MonthsCompleted>1</MonthsCompleted>
                            <ContractNo>027MO59143190003</ContractNo>
                            <Product>MO42</Product>
                            <Tenor>60</Tenor>
                            <NoOfEmiDue>0</NoOfEmiDue>
                            <EmiAmount>3376</EmiAmount>
                            <PrincipalOutStanding>0</PrincipalOutStanding>
                            <FutureProfit>0</FutureProfit>
                            <OutstandingBalanceAmount>45700</OutstandingBalanceAmount>
                            <AccountNo>027520000540201</AccountNo>
                            <ProfitRate>16</ProfitRate>
                            <StartDate>20141115</StartDate>
                        </LiabilitySTLConsolidation>
                        <LiabilitySTLConsolidation>
                            <MonthsCompleted>13</MonthsCompleted>
                            <ContractNo>027MO59143190003</ContractNo>
                            <Product>MO42</Product>
                            <Tenor>60</Tenor>
                            <NoOfEmiDue>0</NoOfEmiDue>
                            <EmiAmount>3376</EmiAmount>
                            <PrincipalOutStanding>0</PrincipalOutStanding>
                            <FutureProfit>0</FutureProfit>
                            <OutstandingBalanceAmount>45700</OutstandingBalanceAmount>
                            <AccountNo>027520000540201</AccountNo>
                            <ProfitRate>16</ProfitRate>
                            <StartDate>20141115</StartDate>
                        </LiabilitySTLConsolidation>
                        <ProfitRate>16</ProfitRate>
                        <Channel>Y</Channel>
                        <SalaryDate>20230327</SalaryDate>
                        <availed>N</availed>
                        <InstallmentDueDays>90</InstallmentDueDays>
                    </PersonalLCSTL>
                    <UtilizedAmount/>
                    <AmountInPipeline/>
                    <SupplierGracePeriod>15</SupplierGracePeriod>
                    <CustomerGracePeriod>37</CustomerGracePeriod>
                    <FirstInstallmentStartDate>20230827</FirstInstallmentStartDate>
                </OfferDetails>
                <LOSEmployerDetailsInfo/>
                <SalaryDetails>
                    <Salary>
                        <SalaryAmount>90000.00</SalaryAmount>
                        <SalaryDate>20230327</SalaryDate>
                        <AccountNo>027520000540201</AccountNo>
                        <EmployerCode>1357</EmployerCode>
                        <EmployerName>UAE Armed Forces. General Head Quarters</EmployerName>
                        <SourceEmployerCode/>
                        <SourceEmployerName/>
                        <Nationality>AE</Nationality>
                        <EmployerCategory/>
                    </Salary>
                </SalaryDetails>
            </MessageResponseBody>
        </PFPostTransferResponse>"""
    
    
    """slot_profitrate_response = <?xml version="1.0" encoding="UTF-8"?>
    <soapenv:Envelope
        xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
        <env:Header
            xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <wsa:MessageID>urn:D606D1D0967311EDBF7F7F038331113C</wsa:MessageID>
            <wsa:ReplyTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">5v7000BK200000000
                    </instra:tracking.ecid>
                    <instra:tracking.compositeInstanceCreatedTime
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2023-01-17T18:32:56.999+04:00
                    </instra:tracking.compositeInstanceCreatedTime>
                </wsa:ReferenceParameters>
            </wsa:ReplyTo>
            <wsa:FaultTo>
                <wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
                <wsa:ReferenceParameters>
                    <instra:tracking.ecid
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">5v7000BK200000000
                    </instra:tracking.ecid>
                    <instra:tracking.compositeInstanceCreatedTime
                        xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">2023-01-17T18:32:56.999+04:00
                    </instra:tracking.compositeInstanceCreatedTime>
                </wsa:ReferenceParameters>
            </wsa:FaultTo>
        </env:Header>
        <env:Body
            xmlns:wsa="http://www.w3.org/2005/08/addressing"
            xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
            <PFPostTransferResponse
                xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension"
                xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer">
                <inp1:MessageResponseHeader>
                    <ns1:ServiceId
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1436
                    </ns1:ServiceId>
                    <ns1:ServiceRequestorId
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA
                    </ns1:ServiceRequestorId>
                    <ns1:ServiceProviderId
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
                    </ns1:ServiceProviderId>
                    <ns1:RequestID
                        xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000000572769
                    </ns1:RequestID>
                    <Language
                        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
                        <ns1:TimeStamp
                            xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230117
                        </ns1:TimeStamp>
                        <ns1:RequestLifeCycleStage
                            xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
                        </ns1:RequestLifeCycleStage>
                        <ns1:MessageStatus
                            xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
                        </ns1:MessageStatus>
                    </inp1:MessageResponseHeader>
                    <inp1:MessageResponseBody>
                        <inp1:StatusCode>GTWCCNT0000</inp1:StatusCode>
                        <inp1:StatusDescription>Success</inp1:StatusDescription>
                        <inp1:IsCustomerConsent>Y</inp1:IsCustomerConsent>
                        <inp1:OTPRequired/>
                        <inp1:SecurityQuestionRequired/>
                        <inp1:PostTransferResDetails>
                            <inp1:EmployerCode>26641</inp1:EmployerCode>
                            <inp1:EmployerName>AL SHAYA TRADING CO LLC</inp1:EmployerName>
                            <inp1:SalaryAmount>10000.00</inp1:SalaryAmount>
                            <inp1:DateOfJoining/>
                        </inp1:PostTransferResDetails>
                        <inp1:OfferDetails>
                            <inp1:PersonalLCSTL>
                                <inp1:LiabilitySTLConsolidation>
                                    <inp1:MonthsCompleted>51</inp1:MonthsCompleted>
                                    <inp1:ContractNo>079MO68182700101</inp1:ContractNo>
                                    <inp1:Product>MO68</inp1:Product>
                                    <inp1:Tenor>48</inp1:Tenor>
                                    <inp1:NoOfEmiDue>38580.95</inp1:NoOfEmiDue>
                                    <inp1:EmiAmount>2095</inp1:EmiAmount>
                                    <inp1:PrincipalOutStanding>37276</inp1:PrincipalOutStanding>
                                    <inp1:FutureProfit>381</inp1:FutureProfit>
                                    <inp1:OutstandingBalanceAmount>38199.95</inp1:OutstandingBalanceAmount>
                                    <inp1:AccountNo>079523141168101</inp1:AccountNo>
                                    <inp1:ProfitRate>15.25</inp1:ProfitRate>
                                    <inp1:StartDate>20180926</inp1:StartDate>
                                </inp1:LiabilitySTLConsolidation>
                                <inp1:ProfitRate>15.25</inp1:ProfitRate>
                                <inp1:Channel>Y</inp1:Channel>
                                <inp1:SalaryDate>20221225</inp1:SalaryDate>
                                <inp1:availed>N</inp1:availed>
                                <inp1:InstallmentDueDays>60</inp1:InstallmentDueDays>
                            </inp1:PersonalLCSTL>
                            <inp1:UtilizedAmount/>
                            <inp1:AmountInPipeline/>
                            <inp1:SupplierGracePeriod>8</inp1:SupplierGracePeriod>
                            <inp1:CustomerGracePeriod>0</inp1:CustomerGracePeriod>
                            <inp1:FirstInstallmentStartDate>20230225</inp1:FirstInstallmentStartDate>
                        </inp1:OfferDetails>
                        <inp1:SalaryDetails>
                            <inp1:Salary>
                                <inp1:SalaryAmount>10000.00</inp1:SalaryAmount>
                                <inp1:SalaryDate>20221225</inp1:SalaryDate>
                                <inp1:AccountNo>079523141168101</inp1:AccountNo>
                                <inp1:EmployerCode>26641</inp1:EmployerCode>
                                <inp1:EmployerName>AL SHAYA TRADING CO LLC</inp1:EmployerName>
                                <inp1:SourceEmployerCode/>
                                <inp1:SourceEmployerName/>
                                <inp1:Nationality>IN</inp1:Nationality>
                                <inp1:EmployerCategory/>
                            </inp1:Salary>
                        </inp1:SalaryDetails>
                    </inp1:MessageResponseBody>
                </PFPostTransferResponse>
            </env:Body>
        </soapenv:Envelope>"""
    
    # response_profitrate_details = replace_nulls(xml_to_dict(slot_1436_response))
    
    
    
    import json
    import base64
    from datetime import datetime
    response_offer_details=replace_nulls(xml_to_dict(slot_response_1433))
    #print(json.dumps(response_card_stmt_epp, indent=4))
    
    slot_offer_desc = ""
    slot_min_amount_limit = ""
    slot_max_amt = ""
    slot_tenor_list = []
    slot_tenor_dict = {}
    slot_user_tenor_list = []
    slot_row_offer =[]
    slot_row_tenor = []
    slot_abort = "yes"
    slot_msg = ""
    slot_producttype = ""
    slot_productcategory = ""
    slot_tenor_code = ""
    slot_profitrate = ""
    slot_SupplierGracePeriod = ""
    slot_CustomerGracePeriod = ""
    slot_segment_type = ""
    slot_scheme_type = ""
    slot_LOSProductID = ""
    slot_offer_active = False
    slot_acc_num = ""
    slot_iban_num = ""
    slot_FirstInstallmentStartDate = ""
    slot_FirstInstallmentStartDate_temp = ""
    slot_msg = ""
    slot_profit_rate_picsum = ""
    slot_productcode=""
    
    
    slot_ContractNo_List = []
    slot_Product_List = []
    slot_tenor_liability_List = []
    slot_NoOfEmiDue_List = []
    slot_EmiAmount_List = []
    slot_PrincipalOutStanding_List = []
    slot_FutureProfit_List = []
    slot_OutstandingBalanceAmount_List = []
    slot_loans_to_be_closed=[]
    
    print("slot_profit_rate ====== ", slot_profit_rate)
    
        #if get_value_of(response_card_stmt_epp,"CardData").get("DebitCreditDetails"):
    if get_value_of(response_offer_details,"MessageResponseBody").get("ProductConfigs"):
        temp = get_value_of(response_offer_details, "ConfigDetail") if type(get_value_of(response_offer_details, "ConfigDetail")) == list else [get_value_of(response_offer_details, "ConfigDetail")]
        for x in temp:
            if x.get("producttype") == "PF-TOPUPSTL":
                slot_abort = "no"
                slot_offer_active = True
                slot_producttype = x.get("producttype")
                slot_productcategory = x.get("productcategory")
                slot_productcode=x.get("productcode")
                slot_offer_desc = x.get("productdesc")
                slot_LOSProductID = x.get("code")
                slot_min_amount_limit = x.get("lowerlimit")
                slot_segment_type = x.get("segment_type")
                slot_scheme_type = x.get("scheme_type")
    
        if slot_abort == "yes":
            slot_msg = "Unfortunately there are no offers available to you. Please try again later."
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","1433 PF-TOPUPSTL Block Missing In API Response")
    
        else:
            temp3 = get_value_of(response_offer_details, "PersonalLCSTL").get("LiabilitySTLConsolidation") if type(get_value_of(response_offer_details, "PersonalLCSTL").get("LiabilitySTLConsolidation")) == list else [get_value_of(response_offer_details, "PersonalLCSTL").get("LiabilitySTLConsolidation")]
            user_pf_loans = []
            user_af_loans = []
    
            ttemp3 = []
            for item in temp3:
                temp_dict = {}
                for k,v in item.items():
                    if k in ["MonthsCompleted", "Tenor"]:
                        if v is None or v == "":
                            v = 0
                        temp_dict[k] = int(v)
                    else:
                        temp_dict[k] = v
                if temp_dict["Product"] in LOAN_TYPES and ( temp_dict["MonthsCompleted"] < temp_dict["Tenor"] ):
                    ttemp3.append(temp_dict)
                else:
                    print("months completed is greater than the tenor.. ignoring the finance..")
                    pass
    
            ttemp3.sort(key=lambda x: x["MonthsCompleted"], reverse=True)
            print("T Temp3 ==>", ttemp3)
            if ttemp3:
                num_loans_to_be_closed = 1 if len(ttemp3) <= 3 else 2
                slot_total_outstanding_amt = 0
                loans_to_be_closed = []
                print(f"num_loans_to_be_closed is {num_loans_to_be_closed}")
                if num_loans_to_be_closed == 1:
                    for loan in ttemp3:
                        if "Personal Finance" == LOAN_TYPES[loan["Product"]]:
                            print("personal finance.... ", loan["Tenor"])
                            if loan["MonthsCompleted"] >= 12:
                                loan.update({"loan_type": "Personal Finance", "loan_code": "PF"})
                                loans_to_be_closed.append(loan)
                                slot_total_outstanding_amt = float(loan["OutstandingBalanceAmount"])
                                break
                    if loans_to_be_closed:
                        slot_abort = "no"
                    else:
                        slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF With More Than 12 EMIs Completed Not Found")
                else:
                    temp_pf_loans = []
                    temp_af_loans = []
    
                    for loan in ttemp3:
                        if "Personal Finance" == LOAN_TYPES[loan["Product"]]:
                            loan.update({"loan_type": "Personal Finance", "loan_code": "PF"})
                            temp_pf_loans.append(loan)
                        elif "Auto Finance" == LOAN_TYPES[loan["Product"]]:
                            loan.update({"loan_type": "Auto Finance", "loan_code": "AF"})
                            temp_af_loans.append(loan)
                    print("temp_pf_loans --> ", temp_pf_loans)
                    print("temp_af_loans --> ", temp_af_loans)
                    if len(temp_pf_loans) == 0 or ( len(temp_pf_loans) == 1 and temp_pf_loans[0]["MonthsCompleted"] < 12 ):
                        slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF With More Than 12 EMIs Completed Not Found")
    
                    elif len(temp_pf_loans) == 1:
                        print("only one pf loan found..")
                        loans_to_be_closed.append(temp_pf_loans[0])
                        slot_total_outstanding_amt = float(temp_pf_loans[0]["OutstandingBalanceAmount"])
                        loans_to_be_closed.append(temp_af_loans[0])
                        slot_total_outstanding_amt += float(temp_af_loans[0]["OutstandingBalanceAmount"])
    
                    elif len(temp_pf_loans) > 1:
                        valid_pf_found = False
                        i = 0
                        for loan in temp_pf_loans:
                            i += 1
                            if loan["MonthsCompleted"] >= 12:
                                valid_pf_found = True
                                loans_to_be_closed.append(loan)
                                break
    
                        if valid_pf_found:
                            slot_abort = "no"
                            del temp_pf_loans[i-1]
                            loans_to_be_closed.append(temp_pf_loans[0])
                            slot_total_outstanding_amt = sum([float(x["OutstandingBalanceAmount"]) for x in loans_to_be_closed])
                        else:
                            slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","PF With More Than 12 EMIs Completed Not Found")
                slot_loans_to_be_closed=loans_to_be_closed
                print(f"slot_total_outstanding_amt == {str(int(slot_total_outstanding_amt))}")
                print("Closing Loans --> ", loans_to_be_closed)
    
                if slot_abort == "no":
                    print("creating tenors... ")
                    import math
                    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/personal finance.png"
    
                    def calculate_emi(rounded_outstanding_amt,profit_rate,tenor):
                        profit_rate = profit_rate/12/100
                        emi = pow((1+profit_rate),tenor)
                        emi = rounded_outstanding_amt*emi
                        divemi = pow((1+profit_rate),tenor) -1
                        divemi = divemi/profit_rate
                        emi = emi/divemi
                        return emi
    
                    # slot_profit_rate = get_value_of(response_profitrate_details,"OfferDetails").get("PersonalLCSTL").get("ProfitRate")
                    slot_acc_num_t = get_value_of(response_offer_details,"MessageResponseBody").get("SalaryDetails").get("Salary").get("AccountNo")
    
                    slot_user_tenor_list =[]
                    slot_tenor_list=[]
                    slot_tenor_dict={}
                    slot_row_tenor=[]
                    factors=[10,15,20]
    
                    print("slot_acc_num_t tenor sel==>",slot_acc_num_t)
                    if slot_employer_mod == "yes":
                        slot_user_tenor_list = ["36","48","60"]
                        for x in slot_user_tenor_list:
                            tenor=x
                            slot_tenor_dict[tenor] = {
                                        "tenor_code": x,
                                        "profit_rate": slot_profit_rate,
                                        "max_amt": float(slot_MonthlySalary)*factors[slot_user_tenor_list.index(x)],
                                        "acc_num": slot_acc_num_t
                            }
                    else:
                        slot_user_tenor_list=["24","36","48"]
                        for x in slot_user_tenor_list:
                            tenor=x
                            slot_tenor_dict[tenor] = {
                                        "tenor_code": x,
                                        "profit_rate": slot_profit_rate,
                                        "max_amt": float(slot_MonthlySalary)*factors[slot_user_tenor_list.index(x)],
                                        "acc_num": slot_acc_num_t
                            }
    
                    print(f"slot_tenor_dict ==> {slot_tenor_dict}")
                    # slot_tenor_dict = {k:v for k,v in slot_tenor_dict.items() if v["max_amt"] - slot_total_outstanding_amt > 5000}
                    # print(f"slot_tenor_dict ==> {slot_tenor_dict}")
    
    
                    for i in slot_user_tenor_list:
                        slot_net_amt_per_tenor = float(slot_tenor_dict[i]["max_amt"]) - float(slot_total_outstanding_amt)
                        print("slot_net_amt_per_tenor",slot_net_amt_per_tenor)
                        if slot_net_amt_per_tenor < 5000.0:
                            slot_user_tenor_list.pop(0)
                        else:
                            pass
    
                    print("slot_user_tenor_list ==>",slot_user_tenor_list)
                    slot_profit_rate_picsum_temp = ""
                    for i in slot_user_tenor_list:
                            slot_tenor_list.append({
                                    "title": i +" " +"Months",
                                    "payload": i,
                                    "type": "payload"
                                })
                            tenor = slot_tenor_dict[i]["tenor_code"]
                            profit_rate = slot_tenor_dict[i]["profit_rate"]
                            slot_profit_rate_picsum = profit_rate + "% pa"
                            slot_profit_rate_picsum_temp="Profit rate :"+slot_profit_rate_picsum
                            outstanding_amt = slot_tenor_dict[i]["max_amt"]
                            rounded_outstanding_amt = round(float(slot_tenor_dict[i]["max_amt"]),-3)
                            instalment_amt = calculate_emi(rounded_outstanding_amt,float(profit_rate),float(tenor))
                            net_amount = float(slot_tenor_dict[i]["max_amt"]) - slot_total_outstanding_amt
                            slot_row_tenor.append(
                                {
                                        # "logo": slot_logo,
                                        # "logo_title": tenor + " Months",
                                        # "logo_subtitle1":"Installment Amount",
                                        # "logo_subtitle2": customize_amount(f'{float(instalment_amt):.2f}' ),
                                        # "finance_amount": customize_amount(outstanding_amt),
                                        # "currency":"AED",
                                        # "net_amount": customize_amount(net_amount)
                                        "months":tenor,
                                        "logo_title":"Installment Amound. (AED)",
                                        "logo_subtitle":customize_amount(f'{float(instalment_amt):.2f}' ),
                                        "finance_amount":customize_amount(outstanding_amt),
                                        "currency":"AED",
                                        "net_amount":customize_amount(net_amount)
                                        
                                }
                                )
                    slot_min_amount_limit = float(slot_total_outstanding_amt) + 5000.0
                    print("slot_row_tenor ===> ", slot_row_tenor)
                    slot_SupplierGracePeriod = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("SupplierGracePeriod")
                    slot_CustomerGracePeriod = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("CustomerGracePeriod")
                    slot_FirstInstallmentStartDate = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("FirstInstallmentStartDate")
                    slot_FirstInstallmentStartDate_temp = datetime.strptime(get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("FirstInstallmentStartDate"), '%Y%m%d').strftime('%d/%m/%Y')
                    slot_SalaryAmount=get_value_of(response_offer_details,"MessageResponseBody").get("SalaryDetails").get("Salary").get("SalaryAmount")
                    slot_SalaryDate=get_value_of(response_offer_details,"MessageResponseBody").get("SalaryDetails").get("Salary").get("SalaryDate")
                    # filtered_tenor_dict = {}
                    # for k,v in slot_tenor_dict.items():
                    #     if v["max_amt"] - float(slot_total_outstanding_amt) > 5000:
                    #         filtered_tenor_dict[k] = v
                            
                    # print("slot_tenor_dict ==>",slot_tenor_dict)
                    # for i in slot_user_tenor_list:
                    #     slot_tenor_list.append({
                    #         "title": i +" " +"Months",
                    #         "payload": i,
                    #         "type": "payload"
                    #     })
    
                    #     tenor = slot_tenor_dict[i]["tenor_code"]
                    #     profit_rate = slot_tenor_dict[i]["profit_rate"]
                    #     slot_profit_rate_picsum = profit_rate + "% pa"
                    #     outstanding_amt = slot_tenor_dict[i]["max_amt"]
                    #     rounded_outstanding_amt = round(float(slot_tenor_dict[i]["max_amt"]),-3)
                    #     instalment_amt = calculate_emi(rounded_outstanding_amt,float(profit_rate),float(tenor))
                    #     slot_row_tenor.append(
                    #             {
    
                    #                     "months":tenor,
                    #                     "currency":"AED",
                    #                     "installment_amount": customize_amount(f'{float(instalment_amt):.2f}' ),
                    #                     "finance_amount": customize_amount(outstanding_amt)
                    #             }
                    #             )
    
                    # print("slot_tenor_list ==>",slot_tenor_list)
                    # print("slot_row_tenor ==>",slot_row_tenor)
            else:
                slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                slot_abort = "yes"
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","No Valid Loans Found")
    
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Offer Details API Invalid Response")
    
        
    
    print("slot_loans_to_be_closed",slot_loans_to_be_closed)
    
