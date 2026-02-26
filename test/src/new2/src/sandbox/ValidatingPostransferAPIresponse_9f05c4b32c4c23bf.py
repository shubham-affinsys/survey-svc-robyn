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
    global slot_ContractNo_List
    global slot_Product_List
    global slot_tenor_liability_List
    global slot_NoOfEmiDue_List
    global slot_EmiAmount_List
    global slot_PrincipalOutStanding_List
    global slot_FutureProfit_List
    global slot_OutstandingBalanceAmount_List
    global slot_LiabilityConsolidation_dict
    global slot_abort
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_FirstInstallmentStartDate
    global slot_FirstInstallmentStartDate_temp
    global slot_LiabilityConsolidation_dict
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_ContractNo_List
    global slot_Product_List
    global slot_LiabilityConsolidation_dict
    global slot_my_offer_res
    global slot_user_tenor_list
    global slot_employer_mod
    global slot_user_tenor_list
    global channel_id
    global slot_offer_active
    global slot_producttype
    global slot_productcategory
    global slot_offer_desc
    global slot_LOSProductID
    global slot_min_amount_limit
    global slot_segment_type
    global slot_scheme_type
    global slot_msg
    global slot_tenor_dict
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_ContractNo_List
    global slot_Product_List
    global slot_tenor_liability_List
    global slot_NoOfEmiDue_List
    global slot_EmiAmount_List
    global slot_PrincipalOutStanding_List
    global slot_FutureProfit_List
    global slot_OutstandingBalanceAmount_List
    global slot_user_tenor_list
    """slot_my_offer_res=<PFPostTransferResponse
        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:wsa="http://www.w3.org/2005/08/addressing"
        xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:xsd="http://www.w3.org/2001/XMLSchema"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
        <MessageResponseHeader>
            <ns1:ServiceId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1419
            </ns1:ServiceId>
            <ns1:ServiceRequestorId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW
            </ns1:ServiceRequestorId>
            <ns1:ServiceProviderId
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM
            </ns1:ServiceProviderId>
            <ns1:RequestID
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1FE36FB09AA94A05
            </ns1:RequestID>
            <Language
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
            </Language>
            <ns1:TimeStamp
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220719
            </ns1:TimeStamp>
            <ns1:RequestLifeCycleStage
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
            </ns1:RequestLifeCycleStage>
            <ns1:MessageStatus
                xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
            </ns1:MessageStatus>
        </MessageResponseHeader>
        <MessageResponseBody>
            <CRATRating/>
            <CRMCaseCreated/>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <lowerlimit>5000</lowerlimit>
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
                    <lowerlimit>10000</lowerlimit>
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
                    <lowerlimit>20000</lowerlimit>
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
                    <lowerlimit>50000</lowerlimit>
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
                    <lowerlimit>10000</lowerlimit>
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
                    <lowerlimit>5000</lowerlimit>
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
                    <lowerlimit>20000</lowerlimit>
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
                    <lowerlimit>20000</lowerlimit>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
                    <rfield5>7.5</rfield5>
                </ConfigDetail>
            </ProductConfigs>
            <OfferDetails>
                <Auto
                    xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension">
                    <Preapproved>
                        <Tenor>12</Tenor>
                        <Limit>96800</Limit>
                        <OutstandingLimit>96800.0</OutstandingLimit>
                        <AccountNo/>
                        <ProfitRate>2.1</ProfitRate>
                    </Preapproved>
                    <Preapproved>
                        <Tenor>24</Tenor>
                        <Limit>189800</Limit>
                        <OutstandingLimit>189800.0</OutstandingLimit>
                        <AccountNo/>
                        <ProfitRate>2.1</ProfitRate>
                    </Preapproved>
                    <Preapproved>
                        <Tenor>36</Tenor>
                        <Limit>279000</Limit>
                        <OutstandingLimit>279000.0</OutstandingLimit>
                        <AccountNo/>
                        <ProfitRate>2.1</ProfitRate>
                    </Preapproved>
                    <Preapproved>
                        <Tenor>48</Tenor>
                        <Limit>364800</Limit>
                        <OutstandingLimit>364800.0</OutstandingLimit>
                        <AccountNo/>
                        <ProfitRate>2.1</ProfitRate>
                    </Preapproved>
                    <Preapproved>
                        <Tenor>60</Tenor>
                        <Limit>447200</Limit>
                        <OutstandingLimit>447200.0</OutstandingLimit>
                        <AccountNo/>
                        <ProfitRate>2.1</ProfitRate>
                    </Preapproved>
                </Auto>
                <Personal>
                    <PreApproved>
                        <Tenor>12</Tenor>
                        <Limit>95438</Limit>
                        <OutstandingLimit>95438.0</OutstandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <ProfitRate>6.5</ProfitRate>
                    </PreApproved>
                    <PreApproved>
                        <Tenor>24</Tenor>
                        <Limit>184886</Limit>
                        <OutstandingLimit>184886.0</OutstandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <ProfitRate>6.5</ProfitRate>
                    </PreApproved>
                    <PreApproved>
                        <Tenor>36</Tenor>
                        <Limit>268719</Limit>
                        <OutstandingLimit>268719.0</OutstandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <ProfitRate>6.5</ProfitRate>
                    </PreApproved>
                    <PreApproved>
                        <Tenor>48</Tenor>
                        <Limit>347291</Limit>
                        <OutstandingLimit>347291.0</OutstandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <ProfitRate>6.5</ProfitRate>
                    </PreApproved>
                    <Channel>Y</Channel>
                    <SalaryDate>20210627</SalaryDate>
                    <availed>N</availed>
                </Personal>
                <Card>
                    <PreApproved>
                        <ProductCode/>
                        <ProductTitle/>
                        <ProductDescription/>
                        <CreditLimit>126400</CreditLimit>
                        <CashLimit/>
                        <OutStandingLimit>126400.0</OutStandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <EmployerCode/>
                        <EmployerName/>
                    </PreApproved>
                </Card>
                <PersonalLC>
                    <LiabConsolidation>
                        <Tenor>12</Tenor>
                        <Limit>128023</Limit>
                        <OutstandingLimit>128023</OutstandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <ProfitRate>6.50</ProfitRate>
                    </LiabConsolidation>
                    <LiabConsolidation>
                        <Tenor>24</Tenor>
                        <Limit>248011</Limit>
                        <OutstandingLimit>248011</OutstandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <ProfitRate>6.50</ProfitRate>
                    </LiabConsolidation>
                    <LiabConsolidation>
                        <Tenor>36</Tenor>
                        <Limit>360468</Limit>
                        <OutstandingLimit>360468</OutstandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <ProfitRate>6.50</ProfitRate>
                    </LiabConsolidation>
                    <LiabConsolidation>
                        <Tenor>48</Tenor>
                        <Limit>465866</Limit>
                        <OutstandingLimit>465866</OutstandingLimit>
                        <AccountNo>020520949816801</AccountNo>
                        <ProfitRate>6.50</ProfitRate>
                    </LiabConsolidation>
                    <LiabilityConsolidation>
                        <ContractNo>010MO66172030001</ContractNo>
                        <Product/>
                        <Tenor>48</Tenor>
                        <NoOfEmiDue>0</NoOfEmiDue>
                        <EmiAmount>1835</EmiAmount>
                        <PrincipalOutStanding>0</PrincipalOutStanding>
                        <FutureProfit>0</FutureProfit>
                        <OutstandingBalanceAmount>0</OutstandingBalanceAmount>
                    </LiabilityConsolidation>
                    <LiabilityConsolidation>
                        <ContractNo>003MO66210970001</ContractNo>
                        <Product/>
                        <Tenor>48</Tenor>
                        <NoOfEmiDue>35196</NoOfEmiDue>
                        <EmiAmount>1835</EmiAmount>
                        <PrincipalOutStanding>31204</PrincipalOutStanding>
                        <FutureProfit>3439</FutureProfit>
                        <OutstandingBalanceAmount>31757</OutstandingBalanceAmount>
                    </LiabilityConsolidation>
                    <Channel>Y</Channel>
                    <SalaryDate>20210627</SalaryDate>
                    <availed>N</availed>
                </PersonalLC>
                <UtilizedAmount>0.0</UtilizedAmount>
                <AmountInPipeline>0.0</AmountInPipeline>
                <SupplierGracePeriod>14</SupplierGracePeriod>
                <CustomerGracePeriod>25</CustomerGracePeriod>
                <FirstInstallmentStartDate>20220927</FirstInstallmentStartDate>
            </OfferDetails>
        </MessageResponseBody>
    </PFPostTransferResponse>"""
    
    
    
    import json
    import base64
    from datetime import datetime
    response_offer_details=replace_nulls(xml_to_dict(slot_my_offer_res))
    #print(json.dumps(response_card_stmt_epp, indent=4))
    # import math
    
    # def calculate_emi(rounded_outstanding_amt,profit_rate,tenor):
    #     profit_rate = profit_rate/12/100
    #     emi = pow((1+profit_rate),tenor)
    #     emi = rounded_outstanding_amt*emi
    #     divemi = pow((1+profit_rate),tenor) -1
    #     divemi = divemi/profit_rate
    #     emi = emi/divemi
    #     return emi
    
    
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
    
    
    slot_ContractNo_List = []
    slot_Product_List = []
    slot_tenor_liability_List = []
    slot_NoOfEmiDue_List = []
    slot_EmiAmount_List = []
    slot_PrincipalOutStanding_List = []
    slot_FutureProfit_List = []
    slot_OutstandingBalanceAmount_List = []
    
    slot_LiabilityConsolidation_dict = {}
    
    
        #if get_value_of(response_card_stmt_epp,"CardData").get("DebitCreditDetails"):
    if get_value_of(response_offer_details,"MessageResponseBody").get("ProductConfigs"):
        slot_abort = "no"
        temp = get_value_of(response_offer_details, "ConfigDetail") if type(get_value_of(response_offer_details, "ConfigDetail")) == list else [get_value_of(response_offer_details, "ConfigDetail")]
        #print("temp ===>",temp)
        for x in temp:
            if x.get("producttype") == "PF-TOPUP":
                slot_offer_active = True
                slot_producttype = x.get("producttype")
                slot_productcategory = x.get("productcategory")
                slot_offer_desc = x.get("productdesc")
                slot_LOSProductID = x.get("code")
                slot_min_amount_limit = x.get("lowerlimit")
                slot_segment_type = x.get("segment_type")
                slot_scheme_type = x.get("scheme_type")
    
            else:
                slot_msg = "You don't have a PF Preapproved offer"    
    
        #temp2 = get_value_of(response_offer_details, "PreApproved") if type(get_value_of(response_offer_details, "PreApproved")) == list else [get_value_of(response_offer_details, "PreApproved")]
        temp2 = get_value_of(response_offer_details, "PersonalLC").get("LiabConsolidation") if type(get_value_of(response_offer_details, "PersonalLC").get("LiabConsolidation")) == list else [get_value_of(response_offer_details, "PersonalLC").get("LiabConsolidation")]
        for x in temp2:
            slot_tenor_dict[x["Tenor"]] = {
                        "tenor_code": x.get("Tenor"),
                        "profit_rate": x.get("ProfitRate"),
                        "max_amt": x.get("OutstandingLimit"),
                        "acc_num": x.get("AccountNo")
                    }
            # slot_user_tenor_list.append(x.get("Tenor"))
            slot_user_tenor_list.append(int(x.get("Tenor")))
        # slot_user_tenor_list = slot_user_tenor_list[::-1]
        slot_user_tenor_list = sorted(slot_user_tenor_list, reverse=True)
        
        if slot_employer_mod == "no":
            if 60 in slot_user_tenor_list:
                slot_user_tenor_list.pop(0)
        
        slot_user_tenor_list = slot_user_tenor_list[:3] if len(slot_user_tenor_list)>3 else slot_user_tenor_list
        # slot_user_tenor_list = slot_user_tenor_list[::-1]
        slot_user_tenor_list = [str(x) for x in slot_user_tenor_list[::-1]]
        # for i in slot_user_tenor_list:
        #     slot_tenor_list.append({
        #             "title": i +" " +"Months",
        #             "payload": i,
        #             "type": "payload"
        #         })
        #     tenor = slot_tenor_dict[i]["tenor_code"]
        #     profit_rate = slot_tenor_dict[i]["profit_rate"]
        #     slot_profit_rate_picsum = profit_rate + "% pa"
        #     outstanding_amt = slot_tenor_dict[i]["max_amt"]
        #     rounded_outstanding_amt = round(float(slot_tenor_dict[i]["max_amt"]),-3)
        #     instalment_amt = calculate_emi(rounded_outstanding_amt,float(profit_rate),float(tenor))    
        #     slot_row_tenor.append(
        #         {
    
        #                 "months":tenor,
        #                 "currency":"AED",
        #                 "installment_amount": customize_amount(f'{float(instalment_amt):.2f}' ),
        #                 "finance_amount": customize_amount(outstanding_amt)
        #         }
        #         )
        
    
        slot_SupplierGracePeriod = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("SupplierGracePeriod")
        slot_CustomerGracePeriod = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("CustomerGracePeriod")
        slot_FirstInstallmentStartDate = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("FirstInstallmentStartDate")
        slot_FirstInstallmentStartDate_temp = datetime.strptime(get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("FirstInstallmentStartDate"), '%Y%m%d').strftime('%d/%m/%Y')
    
        temp3 = get_value_of(response_offer_details, "PersonalLC").get("LiabilityConsolidation") if type(get_value_of(response_offer_details, "PersonalLC").get("LiabilityConsolidation")) == list else [get_value_of(response_offer_details, "PersonalLC").get("LiabilityConsolidation")]
        slot_LiabilityConsolidation_dict = get_value_of(response_offer_details, "PersonalLC").get("LiabilityConsolidation")
        for x in temp3:
            slot_ContractNo_List.append(x.get("ContractNo"))
            slot_Product_List.append(x.get("Product"," "))
            slot_tenor_liability_List.append(x.get("Tenor",""))
            slot_NoOfEmiDue_List.append(x.get("NoOfEmiDue",""))
            slot_EmiAmount_List.append(x.get("EmiAmount",""))
            slot_PrincipalOutStanding_List.append(x.get("PrincipalOutStanding",""))
            slot_FutureProfit_List.append(x.get("FutureProfit",""))
            slot_OutstandingBalanceAmount_List.append(x.get("OutstandingBalanceAmount",""))
    
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Offer Details API Invalid Response")
    
        
    
    print("slot_ContractNo_List",slot_ContractNo_List)
    print("slot_Product_List",slot_Product_List)
    #print("slot_row_tenor",slot_row_tenor)
    
    print("slot_LiabilityConsolidation_dict ===>",slot_LiabilityConsolidation_dict)
