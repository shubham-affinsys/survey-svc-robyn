def run():
    global slot_bypass_1442
    global slot_abort
    global slot_DateOfJoining
    global slot_InstallmentDueDays
    global slot_1442_response
    global slot_InstallmentDueDays
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_1442_response
    global slot_abort
    global slot_DateOfJoining
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_statuscode
    if slot_bypass_1442:
        slot_1442_response = """
        <PFPostTransferResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
       <MessageResponseHeader>
          <ns7:ServiceId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1442</ns7:ServiceId>
          <ns7:ServiceRequestorId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns7:ServiceRequestorId>
          <ns7:ServiceProviderId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns7:ServiceProviderId>
          <ns7:RequestID xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000100056555</ns7:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
          <ns7:TimeStamp xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230606</ns7:TimeStamp>
          <ns7:RequestLifeCycleStage xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns7:RequestLifeCycleStage>
          <ns7:MessageStatus xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns7:MessageStatus>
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
          <PostTransferResDetails>
             <DateOfJoining>20070822</DateOfJoining>
          </PostTransferResDetails>
          <OfferDetails>
             <Personal>
                <PreApproved>
                   <OutstandingLimit>12000</OutstandingLimit>
                   <AccountNo>XXXXXXXXXXXXXXX</AccountNo>
                   <ProfitRate/>
                </PreApproved>
                <Channel/>
                <SalaryDate>20230527</SalaryDate>
                <availed>N</availed>
                <EmployerCode>33358</EmployerCode>
                <EmployerName>GRAND MILLS PJSC</EmployerName>
                <LastSalEmployerName>1/GRAND MILLS COMPANY P J S C</LastSalEmployerName>
                <InstallmentDueDays>60</InstallmentDueDays>
             </Personal>
             <SupplierGracePeriod>15</SupplierGracePeriod>
             <CustomerGracePeriod>6</CustomerGracePeriod>
             <FirstInstallmentStartDate>20230727</FirstInstallmentStartDate>
          </OfferDetails>
          <SalaryDetails>
             <Salary>
                <SalaryAmount>12000</SalaryAmount>
                <SalaryDate>20230527</SalaryDate>
                <AccountNo>XXXXXXXXXXXXXXX</AccountNo>
                <EmployerCode>33358</EmployerCode>
                <EmployerName>GRAND MILLS PJSC</EmployerName>
                <SourceEmployerCode/>
                <SourceEmployerName>1/GRAND MILLS COMPANY P J S C</SourceEmployerName>
                <Nationality>IN</Nationality>
                <EmployerCategory>D</EmployerCategory>
             </Salary>
             <Salary>
                <SalaryAmount>12000</SalaryAmount>
                <SalaryDate>20230430</SalaryDate>
                <AccountNo>XXXXXXXXXXXXXXX</AccountNo>
                <EmployerCode>33358</EmployerCode>
                <EmployerName>GRAND MILLS PJSC</EmployerName>
                <SourceEmployerCode/>
                <SourceEmployerName>1/GRAND MILLS COMPANY P J S C</SourceEmployerName>
                <Nationality>IN</Nationality>
                <EmployerCategory>D</EmployerCategory>
             </Salary>
             <Salary>
                <SalaryAmount>12000</SalaryAmount>
                <SalaryDate>20230331</SalaryDate>
                <AccountNo>XXXXXXXXXXXXXXX</AccountNo>
                <EmployerCode>33358</EmployerCode>
                <EmployerName>GRAND MILLS PJSC</EmployerName>
                <SourceEmployerCode/>
                <SourceEmployerName>1/GRAND MILLS COMPANY P J S C</SourceEmployerName>
                <Nationality>IN</Nationality>
                <EmployerCategory>D</EmployerCategory>
             </Salary>
          </SalaryDetails>
       </MessageResponseBody>
    </PFPostTransferResponse>
        """
        
        
    import json
    import base64
    from datetime import datetime
    import math
    
    response_1442 = replace_nulls(xml_to_dict(slot_1442_response))
    
    slot_abort = "yes"
    slot_DateOfJoining = ""
    slot_InstallmentDueDays=""
    
    
    # Success Case for 1442
    if get_value_of(response_1442,"StatusCode") == "GTWCCNT0000":
        slot_InstallmentDueDays=get_value_of(response_1442,"MessageResponseBody").get("OfferDetails").get("Personal").get("InstallmentDueDays")
    
        
        PostTransferResDetails = get_value_of(response_1442,"PostTransferResDetails")
        
        # Found PostTransferResDetails tag
        if PostTransferResDetails:
            slot_abort = "no"
            slot_DateOfJoining = PostTransferResDetails.get("DateOfJoining","")
    
        
        # PostTransferResDetails Tag not found
        else:
            slot_msg = "Oops! cannot fetch details now. Please try after sometime."
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","1442 API Invalid Response - PostTransferResDetails Missing")
    	    
    
    # Failure Case for 1442
    else:
        slot_msg = "Oops! cannot fetch details now. Please try after sometime."
        slot_statuscode = str(get_value_of(response_1442,"StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"1442 API Invalid Response StatusCode - {slot_statuscode}")
    	
    
