def run():
    global response_offer_details
    global slot_bypass_1449
    global slot_abort
    global slot_response_1449
    global slot_response_1449
    global slot_ValidateDecision
    global slot_ValidateDecision
    global slot_user_offers_dict
    global slot_total_offers_available
    global slot_total_offers_available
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
                    <Amount>28955</Amount>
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
                <stlIdentifier>TML</stlIdentifier>
            </CCSTL>
        </MessageResponseBody>
        </PFPostTransferResponse>
    """
    
    
    #####################################################
    
    response_offer_details=replace_nulls(xml_to_dict(slot_response_1449))
    slot_abort = "no"
    
    # Response Success
    if get_value_of(response_offer_details,"StatusCode") == "GTWCCNT0000":
        # slot_abort = "no"
        ccstl = get_value_of(response_offer_details,"CCSTL")
        if ccstl:
            slot_ValidateDecision = ccstl.get("ValidateDecision","")
            if slot_ValidateDecision == "APPROVE":
                slot_user_offers_dict[str(len(slot_total_offers_available))] = ccstl
                slot_total_offers_available.append("CCSTL")
    
            else:
                pass
            
            
        else:
            pass
        
    
    
    
    # Non success status code
    # else:
    #     slot_msg = "Oops! cannot fetch details now. Please try after sometime."
        
    #     slot_statuscode = str(get_value_of(response_offer_details,"StatusCode"))
    #     slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Get Offer Details API Invalid Response StatusCode - {slot_statuscode}")
    
    
    
