def run():
    global response_offer_details
    global slot_bypass_1449
    global slot_bypass_0701
    global slot_card_list_response_dict
    global slot_existing_card_families
    global slot_is_employer_name
    global slot_offer_desc
    global slot_abort
    global slot_msg
    global slot_user_cards_productcode
    global slot_card_choice_data
    global slot_picsum_card_1
    global slot_profitrate
    global slot_card_choice
    global slot_1430_Reserved4
    global slot_ValidateDecision
    global slot_logo
    global slot_CCSTL_OFFER_MULTIPLIER
    global slot_response_1449
    global slot_card_list_response
    global slot_0701_ReturnValue
    global slot_CCSTL
    global slot_stlIdentifier
    global slot_additionalRequestField1
    global slot_CCSTL
    global slot_statuscode
    global slot_msg
    global slot_txn_log_to_producer
    global slot_card_list_response
    global slot_response_1449
    global slot_filter_product_type
    global slot_additionalRequestField1
    global slot_ValidateDecision
    global slot_msg
    global slot_txn_log_to_producer
    global slot_statuscode
    global channel_id
    global slot_card_list_response_dict
    global slot_CCSTL
    global slot_CCSTL
    global slot_filter_product_type
    global slot_filter_product_type
    global slot_ValidateDecision
    global slot_MonthlySalary
    global slot_employer_id
    global slot_employer_name
    global slot_employer_name
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_card_list_response_dict
    global slot_card_list_response_dict
    global slot_existing_card_families
    global slot_CCSTL
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_statuscode
    global slot_existing_card_families
    global slot_CCSTL
    global slot_CCSTL
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_max_eligible_amount_picsum
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_existing_card_families
    global slot_CCSTL_OFFER_MULTIPLIER
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_ValidateDecision
    global slot_existing_card_families
    global slot_max_eligible_amount
    global slot_existing_card_families
    global slot_card_offer_data
    global slot_abort
    global slot_cards_logo
    global slot_card_choice
    global slot_card_offer_data
    global slot_Salary_Amount
    global slot_additionalRequestField2
    global slot_acc_num
    global slot_AccountNo
    global slot_EmployerCode
    global slot_employer_id
    global slot_EmployerName
    global slot_employer_name
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_max_eligible_amount
    global slot_card_offer_length
    global slot_card_offer_image
    global slot_card_offer_data
    global slot_card_offer_data
    global slot_card_offer_image
    global slot_1430_Reserved4
    global channel_id
    global slot_max_eligible_amount
    global slot_filter_product_type
    global slot_card_choice_data
    global slot_card_choice_data
    global slot_MonthlySalary
    global slot_card_choice
    global slot_country
    global slot_AccountNo
    global slot_MonthlySalary
    global slot_MonthlySalary
    if slot_bypass_1449:
        slot_response_1449 = """<PFPostTransferResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:wsa="http://www.w3.org/2005/08/addressing"
        xmlns:ns24="http://xmlns.oracle.com/pcbpel/adapter/db/CompositeServiceApplication2/PFPostTransferReviewServiceComposite/getAccountNo"
        xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
        xmlns:ns33="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/EmployerDetails"
        xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:ns34="http://xmlns.oracle.com/BusinessTransactionApplication/GetLOSEmployerDetailsServiceComposite/GetLOSEmployerDetailsServiceBpel">
        <MessageResponseHeader>
            <ns1:ServiceId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1449</ns1:ServiceId>
            <ns1:ServiceRequestorId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns1:ServiceRequestorId>
            <ns1:ServiceProviderId xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns1:ServiceProviderId>
            <ns1:RequestID xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000000602058</ns1:RequestID>
            <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
            <ns1:TimeStamp xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230525</ns1:TimeStamp>
            <ns1:RequestLifeCycleStage xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns1:RequestLifeCycleStage>
            <ns1:MessageStatus xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns1:MessageStatus>
        </MessageResponseHeader>
        <MessageResponseBody>
            <StatusCode>GTWCCNT0000</StatusCode>
            <StatusDescription>Success</StatusDescription>
            <IsCustomerConsent/>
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
                    <productcode>DEP</productcode>
                    <productdesc>PLATINUM - PREAPPROVED ASSET - CONSUMER CARD</productdesc>
                    <segment_type>532</segment_type>
                    <scheme_type>2119</scheme_type>
                    <lowerlimit>10000</lowerlimit>
                    <upperlimit>150000</upperlimit>
                    <rfield1>DED</rfield1>
                    <rfield2>CE</rfield2>
                    <rfield3>15000</rfield3>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <rfield4>DEFAULT</rfield4>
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
                    <upperlimit>300000</upperlimit>
                    <rfield1>SC</rfield1>
                    <rfield2>LP</rfield2>
                    <rfield3>20000</rfield3>
                    <rfield4>DEFAULT</rfield4>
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
                    <upperlimit>300000</upperlimit>
                    <rfield1>EK</rfield1>
                    <rfield2>TB</rfield2>
                    <rfield3>20000</rfield3>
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
                    <lowerlimit>10000</lowerlimit>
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
            <CCSTL>
                <Salary>
                    <Amount>6000</Amount>
                    <SalaryDate>20230327</SalaryDate>
                    <AccountNo>009520000225501</AccountNo>
                    <EmployerCode>1357</EmployerCode>
                    <EmployerName>MOD</EmployerName>
                    <EmployerCategory>A</EmployerCategory>
                    <JointAccountHolder>S</JointAccountHolder>
                </Salary>
                <additionalRequestField1>1357</additionalRequestField1>
                <additionalRequestField2>MOD</additionalRequestField2>
                <additionalRequestField3>N</additionalRequestField3>
                <additionalRequestField4/>
                <additionalRequestField5/>
                <additionalRequestField6>GHQ ARMED FORCES TSA</additionalRequestField6>
                <ValidateDecision>APPROVE</ValidateDecision>
                <isVariance>N</isVariance>
                <lastCreditSalary>28955</lastCreditSalary>
                <incomeDocument>N</incomeDocument>
                <bankStatement>N</bankStatement>
                <stlIdentifier>DR</stlIdentifier>
            </CCSTL>
        </MessageResponseBody>
        </PFPostTransferResponse>
    """
    
    
    import json
    import base64
    from datetime import datetime
    
    
    
    #####################################################
    import re
    import base64
    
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
    								<ns3:ProductType>EMIRATES</ns3:ProductType>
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
    								<ns3:ProductType>PRIME</ns3:ProductType>
    								<ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
    								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    								<ns3:StatusReason>NM</ns3:StatusReason>
    								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    								<ns3:Reserved1>Y</ns3:Reserved1>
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
    								<ns3:ProductType>EMIRATES</ns3:ProductType>
    								<ns3:TotalPendingTransactionAmount>0</ns3:TotalPendingTransactionAmount>
    								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    								<ns3:StatusReason>NM</ns3:StatusReason>
    								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    								<ns3:Reserved1>Y</ns3:Reserved1>
    								<ns3:TokenStatus/>
    							</ns3:DebitCreditDetails>
    						</ns3:CardData>
    					</ns5:ResponseDetails>
    				</ns5:MessageResponseBody>
    			</RetrieveResponse>
    		</env:Body>
    	</soapenv:Envelope>
        """
    
    slot_card_list_response_dict = replace_nulls(xml_to_dict(slot_card_list_response))
    
    from_0701 = []
    temp=[]
    
    if slot_0701_ReturnValue == "-1":
        pass
    else:
        if type(get_value_of(slot_card_list_response_dict,"DebitCreditDetails"))!= list:
            temp=[]
            temp.append(get_value_of(slot_card_list_response_dict,"DebitCreditDetails"))
        else:
            temp=get_value_of(slot_card_list_response_dict,"DebitCreditDetails")
            
        for x in temp:
            #if x.get("CardInformation").get("CardStatus") != "BLOCKED CARD" and x.get("CardInformation").get("CardCategory") == "Credit Card" and x.get("CardInformation").get("ActivationStatus") == "Active":
            if x.get("CardInformation").get("CardStatus") == "NORMAL CARD":
                if x.get("CardInformation").get("CardType") == "C" :   
                    from_0701.append(str(x.get("ProductType")))
                
                
    slot_existing_card_families = []
    
    card_desc_and_codes_mappings = {
        "SHAMS PLATINUM CREDIT CARD": "SH",
        "SHAMS SIGNATURE CREDIT CARD": "SH",
        "SHAMS INFINITE CREDIT CARD": "SH",
        "EMIRATES SKYWARD-INFINITE": "EK",
        "EMIRATES SKYWARD-PLATINUM": "EK",
        "EMIRATES SKYWARD-SIGNATURE": "EK",
        "DED-COBRAND VISA REWARDS": "DE",
        "DED-COBRAND VISA PLATINUM": "DE",
        "SHAMS": "SH",
        "EMIRATES": "EK",
        "CONSUMER": "DE"
    }
    for card in from_0701:
        if card in card_desc_and_codes_mappings:
            slot_existing_card_families.append(card_desc_and_codes_mappings[card])
        else:
            if "SHAMS" in card:
                slot_existing_card_families.append(card_desc_and_codes_mappings["SHAMS"])
            elif "EMIRATES" in card:
                slot_existing_card_families.append(card_desc_and_codes_mappings["EMIRATES"])
            elif "DED" in card or "CONSUMER" in card:
                slot_existing_card_families.append(card_desc_and_codes_mappings["CONSUMER"])
                
    
        
    def get_user_cards(salary,list_of_cards_1419,list_of_cardfamily_present_already):
        
        def get_2_card_image(cards):
            
            return f"CC_PREAPPROVED_{'_'.join(sorted(cards))}.png"
            
        
        def intersection(list1,list2):
            d = {}
            for i in list2:
                d[i] = 1
            tmp = []
            for j in list1:
                if d.get(j):
                    tmp.append(j)
            
            return tmp
            
        
        def get_cards_based_on_salary(salary):
            salary = float(salary)
            if 5000 <= salary <= 14999:
                return ["DER", "EKP","SHP"]
            elif 15000 <= salary <= 19999:
                return ["DEP", "EKS","SHS"]
            else:
                return ["DEP", "EKI", "SHI"]   
        
        CARD_DATA_MAPPING = {
            "EKP":{
                "product_code":"EKP",
                "family":"EK",
                "single_card_image":"CC_PA_AMOUNT_EKP.png",
                "final_image":"CC_PA_CONGRATS_EKP.png",
                "display_name": "Emirates Platinum"
            },
            "EKS":{
                "product_code":"EKS",
                "family":"EK",
                "single_card_image":"CC_PA_AMOUNT_EKS.png",
                "final_image":"CC_PA_CONGRATS_EKS.png",
                "display_name": "Emirates Signature"
            },
            "EKI":{
                "product_code":"EKI",
                "family":"EK",
                "single_card_image":"CC_PA_AMOUNT_EKI.png",
                "final_image":"CC_PA_CONGRATS_EKI.png",
                "display_name": "Emirates Infinite"
            },
            "DEP":{
                "product_code":"DEP",
                "family":"DE",
                "single_card_image":"CC_PA_AMOUNT_DEP.png",
                "final_image":"CC_PA_CONGRATS_DEP.png",
                "display_name": "Consumer Platinum",
            },
            "DER":{
                "product_code":"DER",
                "family":"DE",
                "single_card_image":"CC_PA_AMOUNT_DER.png",
                "final_image":"CC_PA_CONGRATS_DER.png",
                "display_name": "Consumer Reward",
            },        
            "SHI":{
                "product_code":"SHI",
                "family":"SH",
                "single_card_image":"CC_PA_AMOUNT_SHI.png",
                "final_image":"CC_PA_CONGRATS_SHI.png" ,
                "display_name": "Shams Infinite"
                
            },
            "SHP":{
                "product_code":"SHP",
                "family":"SH",
                "single_card_image":"CC_PA_AMOUNT_SHP.png",
                "final_image":"CC_PA_CONGRATS_SHP.png" ,
                "display_name": "Shams Platinum"
            },
            "SHS":{
                "product_code":"SHS",
                "family":"SH",
                "single_card_image":"CC_PA_AMOUNT_SHS.png",
                "final_image":"CC_PA_CONGRATS_SHS.png" ,
                "display_name": "Shams Signature"
            }
        }
        
        
        salary = float(salary)
        list_of_cards_from_salary = get_cards_based_on_salary(salary)
         
        list_of_cards_offer = intersection(list_of_cards_from_salary,list_of_cards_1419)
        
        if len(list_of_cards_offer) == 0:
            return None
        
        tmp = []    
        for card in list_of_cards_offer:
            if not CARD_DATA_MAPPING.get(card).get("family") in list_of_cardfamily_present_already:
                tmp.append(card)
        list_of_cards_offer = tmp
        
        print(list_of_cards_offer)
        
        if len(list_of_cards_offer)>=3:
            return 2,get_2_card_image(tmp2:=get_cards_based_on_salary(salary)[:2]),[CARD_DATA_MAPPING[card] for card in tmp2]
        
        elif len(list_of_cards_offer)==2:
            return len(list_of_cards_offer), get_2_card_image(list_of_cards_offer),[CARD_DATA_MAPPING[card] for card in list_of_cards_offer]
        
        elif len(list_of_cards_offer) == 1:
            return len(list_of_cards_offer), get_2_card_image(list_of_cards_offer),[CARD_DATA_MAPPING[card] for card in list_of_cards_offer]
        
        else:
            return 0,"",[]
        
        
    
    #####################################################
    
    
    import json
    import base64
    from datetime import datetime
    import math
    
    response_offer_details=replace_nulls(xml_to_dict(slot_response_1449))
    
    slot_is_employer_name = "true"
    slot_offer_desc = ""
    slot_abort = "yes"
    slot_msg = ""
    slot_user_cards_productcode = []
    slot_card_choice_data = {}
    slot_picsum_card_1 = ""
    slot_profitrate = ""
    slot_card_choice = []
    slot_1430_Reserved4 = "N"
    slot_ValidateDecision = ""
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/CC_STL_WELCOME.png"
    slot_CCSTL_OFFER_MULTIPLIER = get_env_or_default("CCSTL_OFFER_MULTIPLIER",1)
    
    STATUS_CODE_MSG_MAPPING = {
        "LOSPS01":"Oops! cannot fetch details now. Please try after sometime.",
        "LOSPS02":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS03":"Oops! cannot fetch details now. Please try after sometime.",
        "LOSPS04":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS05":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS06":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS07":"Oops! cannot fetch details now. Please try after sometime.",
        "LOSPS08":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS09":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS10":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS22":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS20":"Unfortunately there are no offers available to you. Please try again later.",
        "LOSPS13":"Oops! cannot fetch details now. Please try after sometime.",
        "LOSPS14":"Oops! cannot fetch details now. Please try after sometime.",
    }
    
    
    # Response Success
    if get_value_of(response_offer_details,"StatusCode") in ["GTWCCNT0000","LOSPS20"]:
        slot_CCSTL = get_value_of(response_offer_details,"CCSTL")
        slot_stlIdentifier = slot_CCSTL.get("stlIdentifier","")
        slot_additionalRequestField1 = slot_CCSTL.get("additionalRequestField1","")
        
        
        
    
        
        # CCSTL Block is present
        if slot_CCSTL:
            # init to empty
            slot_filter_product_type = ""
            
            if slot_additionalRequestField1:
                slot_filter_product_type = "CARDSTL"
            else:
                slot_filter_product_type = "CARDSTLNTML"
            
            slot_ValidateDecision = slot_CCSTL.get("ValidateDecision","")
            
            if slot_ValidateDecision == "APPROVE":
                cardstl = slot_CCSTL.get("Salary")
                slot_MonthlySalary = cardstl.get("Amount","0")
                slot_employer_id = cardstl.get("EmployerCode","")
                slot_employer_name = slot_CCSTL.get("additionalRequestField6","")
                # if slot_employer_name:
                #     pass 
                # else:
                #     slot_is_employer_name = "false"
                
                if slot_employer_name:
                    # Salary more than 5k
                    if float(slot_MonthlySalary.replace(',',"").replace(' ',''))>=5000:
                        slot_max_eligible_amount = int(str(slot_MonthlySalary).replace(",","").replace(" ",""))* slot_CCSTL_OFFER_MULTIPLIER
                        slot_max_eligible_amount = str(int(slot_max_eligible_amount - slot_max_eligible_amount%500))   
                        slot_max_eligible_amount_picsum = customize_amount(slot_max_eligible_amount)[:-3]
                    
                        if get_value_of(response_offer_details,"MessageResponseBody").get("ProductConfigs") and get_value_of(response_offer_details, "ConfigDetail"):
                            temp = get_value_of(response_offer_details, "ConfigDetail") if type(get_value_of(response_offer_details, "ConfigDetail")) == list else [get_value_of(response_offer_details, "ConfigDetail")]
                
                            cards_from_api = []
                            cards_data = {}
                            
                            for x in temp:
                                if x.get("producttype") == slot_filter_product_type and x.get("productcategory") == "CREDIT" and (x.get("segment_type") == "527" or x.get("segment_type") == "534"):
                                    if ( x.get("rfield2") == "CE" and x.get("rfield1") == "DED") or \
                                        ( x.get("rfield2") == "TB" and x.get("rfield1") == "EK" )or \
                                            ( x.get("rfield2") == "LP" and x.get("rfield1") =="SC" and x.get("productcode") in ["SHI","SHP","SHS"]):
                                        cards_from_api.append(x.get("productcode"))
                                        cards_data[x.get("productcode")] = x
                            get_user_cards_result = get_user_cards(str(slot_MonthlySalary).strip().replace(" ", "").replace(",", ""),cards_from_api,slot_existing_card_families)
                            if get_user_cards_result:
                                slot_card_offer_length,slot_card_offer_image,slot_card_offer_data = get_user_cards_result
                            
                                # Collecting details of each card like lowerlimit....
                                print("slot_user_cards_productcode--->",slot_card_offer_data)
                                for i in slot_card_offer_data:
                                    slot_card_choice_data[i["product_code"]] = cards_data[i["product_code"]]
                                    print("Card Details ", slot_card_choice_data)
            
                                slot_abort = "no"
                        
                                slot_cards_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/" + slot_card_offer_image
                                
                                slot_card_choice = []
                                for card in slot_card_offer_data:
                                    slot_card_choice.append({
                                    "payload": card["display_name"].lower(),
                                    "type":"payload",
                                    "title":  card["display_name"]
                                    })
                                
                                slot_Salary_Amount = cardstl.get("Amount","0")
                                slot_additionalRequestField2 = cardstl.get("additionalRequestField2","")
                                slot_acc_num = slot_AccountNo = cardstl.get("AccountNo","")
                                slot_EmployerCode = slot_employer_id
                                slot_EmployerName = slot_employer_name
                                
                                if str(slot_AccountNo)[3:6] == "580" and not(slot_country == "AE"):
                                    slot_1430_Reserved4 = "Y"
                            
                            else:
                                slot_msg = "Unable to process your request. Please try after some time."
                                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Card Grid Mismatch with Offer Service")
                        else:
                            slot_msg = "Unable to process your request. Please try after some time."
                            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Offer Details API Invalid Response - ProductConfig Missing")
            
                    # Salary more than 5k - Fail
                    else:
                        slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                        slot_txn_log_to_producer = log_stage("Final Response","Unsuccessful Transaction","Validation Failure: Salary Less Than 5000")
            
                else:
                    slot_msg = "Unable to process your request. Please try after some time."
                    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Employer Name Is Empty")
                    
            else:
                slot_msg = "Unfortunately there are no offers available to you. Please try again later."
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"No CCSTL Offer ValidateDecision - {slot_ValidateDecision}")
        
        #CCSTL Block is not present
        else:
            slot_msg = "Unfortunately there are no offers available to you. Please try again later."
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Offer Details API Invalid Response - CCSTL Tag Missing")
    
            
    
    # Non success status code
    else:
        slot_statuscode = str(get_value_of(response_offer_details,"StatusCode"))
        
        slot_msg = STATUS_CODE_MSG_MAPPING.get(slot_statuscode,"Oops! cannot fetch details now. Please try after sometime.")
        
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Get Offer Details API Invalid Response StatusCode - {slot_statuscode}")
    
    
    
