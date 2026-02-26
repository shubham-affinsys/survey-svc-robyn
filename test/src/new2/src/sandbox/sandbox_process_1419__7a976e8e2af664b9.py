def run():
    global response_offer_details
    global slot_bypass_1419
    global slot_bypass_0701
    global slot_card_list_response_dict
    global slot_existing_card_families
    global slot_offer_desc
    global slot_abort
    global slot_msg
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_FirstInstallmentStartDate
    global slot_FirstInstallmentStartDate_temp
    global slot_card_offer_data
    global slot_card_offer_image
    global slot_card_offer_length
    global slot_card_choice_data
    global slot_picsum_card_1
    global slot_picsum_card_2
    global slot_profitrate
    global slot_card_choice
    global slot_1420_Reserved4
    global slot_my_offer_res
    global slot_card_list_response
    global slot_0701_ReturnValue
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_card_list_response
    global slot_my_offer_res
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_card_list_response_dict
    global slot_existing_card_families
    global slot_card_offer_data
    global slot_txn_log_to_producer
    global slot_msg
    global channel_id
    global slot_card_list_response_dict
    global slot_card_list_response_dict
    global slot_existing_card_families
    global slot_card_offer_length
    global slot_card_offer_image
    global slot_card_offer_data
    global slot_card_offer_data
    global slot_abort
    global slot_card_offer_data
    global slot_picsum_card_1
    global slot_card_offer_image
    global slot_SupplierGracePeriod
    global slot_CustomerGracePeriod
    global slot_FirstInstallmentStartDate
    global slot_FirstInstallmentStartDate_temp
    global slot_CreditLimit
    global slot_CashLimit
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_OutStandingLimit
    global slot_acc_num
    global slot_AccountNo
    global slot_EmployerCode
    global slot_EmployerName
    global slot_logo
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_statuscode
    global slot_existing_card_families
    global slot_card_choice_data
    global slot_card_choice_data
    global slot_FirstInstallmentStartDate
    global slot_FirstInstallmentStartDate
    global slot_OutStandingLimit
    global slot_1420_Reserved4
    global slot_card_offer_image
    global channel_id
    global slot_existing_card_families
    global slot_existing_card_families
    global slot_card_choice
    global slot_OutStandingLimit
    global slot_country
    global slot_FirstInstallmentStartDate
    global slot_OutStandingLimit
    global slot_AccountNo
    global slot_OutStandingLimit
    global slot_MonthlySalary
    if slot_bypass_1419:
        slot_my_offer_res = """
      <soapenv:Envelope
    	xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
    	<env:Header
    		xmlns:wsa="http://www.w3.org/2005/08/addressing"
    		xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    		<wsa:Action>http://xmlns.soa.dib.ae/wsdl/CompositeService2/PFPostTransfer</wsa:Action>
    		<wsa:MessageID>urn:8011f547-2d09-11ee-b39a-0021f68ea719</wsa:MessageID>
    		<wsa:ReplyTo>
    			<wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address>
    			<wsa:ReferenceParameters>
    				<instra:tracking.ecid
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0060OMAdLVEDg^T_I9h8if000M7f0000Kb
    				</instra:tracking.ecid>
    				<instra:tracking.FlowEventId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">483228660
    				</instra:tracking.FlowEventId>
    				<instra:tracking.FlowId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">22659677
    				</instra:tracking.FlowId>
    				<instra:tracking.CorrelationFlowId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OaR1Cs6Dg^T_I9w0yf1^kOua0002NJ
    				</instra:tracking.CorrelationFlowId>
    				<instra:tracking.quiescing.SCAEntityId
    					xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">12431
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
    		<PFPostTransferResponse
    			xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas"
    			xmlns:xsd="http://www.w3.org/2001/XMLSchema"
    			xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    			xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer"
    			xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer">
    			<inp1:MessageResponseHeader>
    				<ns1:ServiceId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1419
    				</ns1:ServiceId>
    				<ns1:ServiceRequestorId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
    				</ns1:ServiceRequestorId>
    				<ns1:ServiceProviderId
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM
    				</ns1:ServiceProviderId>
    				<ns1:RequestID
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1690522928468
    				</ns1:RequestID>
    				<Language
    					xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
    				</Language>
    				<ns1:TimeStamp
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230728
    				</ns1:TimeStamp>
    				<ns1:RequestLifeCycleStage
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP
    				</ns1:RequestLifeCycleStage>
    				<ns1:MessageStatus
    					xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
    				</ns1:MessageStatus>
    			</inp1:MessageResponseHeader>
    			<inp1:MessageResponseBody>
    				<inp1:CRATRating/>
    				<inp1:CRMCaseCreated/>
    				<inp1:StatusCode>GTWCCNT0000</inp1:StatusCode>
    				<inp1:StatusDescription>Success</inp1:StatusDescription>
    				<inp1:IsCustomerConsent>Y</inp1:IsCustomerConsent>
    				<inp1:OTPRequired/>
    				<inp1:SecurityQuestionRequired/>
    				<inp1:ProductConfigs>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>DER</inp1:productcode>
    						<inp1:productdesc>REWARDS - PREAPPROVED ASSET - CONSUMER CARD</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>2103</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>100000</inp1:upperlimit>
    						<inp1:rfield1>DED</inp1:rfield1>
    						<inp1:rfield2>CE</inp1:rfield2>
    						<inp1:rfield3>5000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCC</inp1:productcode>
    						<inp1:productdesc>CLASSIC - PREAPPROVED ASSET - PRIME CARD</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>1086</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>100000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>5000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCG</inp1:productcode>
    						<inp1:productdesc>GOLD - PREAPPROVED ASSET - PRIME CARD</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>1087</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>125000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>5000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCP</inp1:productcode>
    						<inp1:productdesc>PLATINUM - PREAPPROVED ASSET - PRIME CARD</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>1088</inp1:scheme_type>
    						<inp1:lowerlimit>5000</inp1:lowerlimit>
    						<inp1:upperlimit>150000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>5000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKP</inp1:productcode>
    						<inp1:productdesc>PLATINUM - PREAPPROVED ASSET - EK</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>2223</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>150000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>5000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKS</inp1:productcode>
    						<inp1:productdesc>SIGNATURE - PREAPPROVED ASSET - EK</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>2193</inp1:scheme_type>
    						<inp1:lowerlimit>20000</inp1:lowerlimit>
    						<inp1:upperlimit>250000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>15000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCS</inp1:productcode>
    						<inp1:productdesc>SIGNATURE - PREAPPROVED ASSET - PRIME CARD</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>1089</inp1:scheme_type>
    						<inp1:lowerlimit>20000</inp1:lowerlimit>
    						<inp1:upperlimit>250000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>15000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCI</inp1:productcode>
    						<inp1:productdesc>INFINITE - PREAPPROVED ASSET - PRIME CARD</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>1090</inp1:scheme_type>
    						<inp1:lowerlimit>50000</inp1:lowerlimit>
    						<inp1:upperlimit>300000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>20000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARD</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKI</inp1:productcode>
    						<inp1:productdesc>INFINITE - PREAPPROVED ASSET - EK</inp1:productdesc>
    						<inp1:segment_type>532</inp1:segment_type>
    						<inp1:scheme_type>2208</inp1:scheme_type>
    						<inp1:lowerlimit>30000</inp1:lowerlimit>
    						<inp1:upperlimit>300000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>20000</inp1:rfield3>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCC</inp1:productcode>
    						<inp1:productdesc>CLASSIC - STL</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>1031</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>100000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>DER</inp1:productcode>
    						<inp1:productdesc>REWARDS - STL - CONSUMER CARD</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>2092</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>100000</inp1:upperlimit>
    						<inp1:rfield1>DED</inp1:rfield1>
    						<inp1:rfield2>CE</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCG</inp1:productcode>
    						<inp1:productdesc>GOLD - STL</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>1032</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>125000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCP</inp1:productcode>
    						<inp1:productdesc>PLATINUM - STL</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>1033</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>150000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKP</inp1:productcode>
    						<inp1:productdesc>PLATINUM - STL - EK</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>2213</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>150000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>DEP</inp1:productcode>
    						<inp1:productdesc>PLATINUM - STL - CONSUMER CARD</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>2108</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>150000</inp1:upperlimit>
    						<inp1:rfield1>DED</inp1:rfield1>
    						<inp1:rfield2>CE</inp1:rfield2>
    						<inp1:rfield3>15000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCS</inp1:productcode>
    						<inp1:productdesc>SIGNATURE - STL</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>1034</inp1:scheme_type>
    						<inp1:lowerlimit>20000</inp1:lowerlimit>
    						<inp1:upperlimit>250000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>15000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKS</inp1:productcode>
    						<inp1:productdesc>SIGNATURE - STL - EK</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>2183</inp1:scheme_type>
    						<inp1:lowerlimit>10000</inp1:lowerlimit>
    						<inp1:upperlimit>250000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>15000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCI</inp1:productcode>
    						<inp1:productdesc>INFINITE - STL</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>1035</inp1:scheme_type>
    						<inp1:lowerlimit>20000</inp1:lowerlimit>
    						<inp1:upperlimit>300000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>20000</inp1:rfield3>
    						<inp1:rfield4>N</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTL</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKI</inp1:productcode>
    						<inp1:productdesc>INFINITE - STL - EK</inp1:productdesc>
    						<inp1:segment_type>527</inp1:segment_type>
    						<inp1:scheme_type>2198</inp1:scheme_type>
    						<inp1:lowerlimit>30000</inp1:lowerlimit>
    						<inp1:upperlimit>1000000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>20000</inp1:rfield3>
    						<inp1:rfield4>W</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>DER</inp1:productcode>
    						<inp1:productdesc>REWARDS - STL NON-TML - CONSUMER CARD</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>2105</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>100000</inp1:upperlimit>
    						<inp1:rfield1>DED</inp1:rfield1>
    						<inp1:rfield2>CE</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCC</inp1:productcode>
    						<inp1:productdesc>CLASSIC - STL NON-TML</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>1096</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>100000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCG</inp1:productcode>
    						<inp1:productdesc>GOLD - STL NON-TML</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>1097</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>125000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKP</inp1:productcode>
    						<inp1:productdesc>PLATINUM - STL NON-TML - EK</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>2225</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>150000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>DEP</inp1:productcode>
    						<inp1:productdesc>PLATINUM - STL NON-TML - CONSUMER CARD</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>2121</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>150000</inp1:upperlimit>
    						<inp1:rfield1>DED</inp1:rfield1>
    						<inp1:rfield2>CE</inp1:rfield2>
    						<inp1:rfield3>15000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCP</inp1:productcode>
    						<inp1:productdesc>PLATINUM - STL NON-TML</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>1099</inp1:scheme_type>
    						<inp1:lowerlimit>3000</inp1:lowerlimit>
    						<inp1:upperlimit>150000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>4000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCS</inp1:productcode>
    						<inp1:productdesc>SIGNATURE - STL NON-TML</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>1100</inp1:scheme_type>
    						<inp1:lowerlimit>10000</inp1:lowerlimit>
    						<inp1:upperlimit>250000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>15000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKS</inp1:productcode>
    						<inp1:productdesc>SIGNATURE - STL NON-TML - EK</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>1096</inp1:scheme_type>
    						<inp1:lowerlimit>10000</inp1:lowerlimit>
    						<inp1:upperlimit>250000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>15000</inp1:rfield3>
    						<inp1:rfield4>B</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>SCI</inp1:productcode>
    						<inp1:productdesc>INFINITE - STL NON-TML</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>1098</inp1:scheme_type>
    						<inp1:lowerlimit>50000</inp1:lowerlimit>
    						<inp1:upperlimit>300000</inp1:upperlimit>
    						<inp1:rfield1>SC</inp1:rfield1>
    						<inp1:rfield2>LP</inp1:rfield2>
    						<inp1:rfield3>20000</inp1:rfield3>
    						<inp1:rfield4>N</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>CARDSTLNTML</inp1:producttype>
    						<inp1:productcategory>CREDIT</inp1:productcategory>
    						<inp1:code>COVR_CRD</inp1:code>
    						<inp1:description>PRIME CARD</inp1:description>
    						<inp1:productcode>EKI</inp1:productcode>
    						<inp1:productdesc>INFINITE - STL NON-TML - EK</inp1:productdesc>
    						<inp1:segment_type>534</inp1:segment_type>
    						<inp1:scheme_type>2210</inp1:scheme_type>
    						<inp1:lowerlimit>30000</inp1:lowerlimit>
    						<inp1:upperlimit>1000000</inp1:upperlimit>
    						<inp1:rfield1>EK</inp1:rfield1>
    						<inp1:rfield2>TB</inp1:rfield2>
    						<inp1:rfield3>20000</inp1:rfield3>
    						<inp1:rfield4>W</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>PF</inp1:producttype>
    						<inp1:productcategory>PERSONAL</inp1:productcategory>
    						<inp1:code>SUKMUR</inp1:code>
    						<inp1:description>PREAPPROVED</inp1:description>
    						<inp1:productcode>PREAPPROVED</inp1:productcode>
    						<inp1:productdesc>SUKUK MURABAHA - PREAPPROVED</inp1:productdesc>
    						<inp1:segment_type>561</inp1:segment_type>
    						<inp1:scheme_type>1167</inp1:scheme_type>
    						<inp1:lowerlimit>10000</inp1:lowerlimit>
    						<inp1:upperlimit/>
    						<inp1:rfield1>PF</inp1:rfield1>
    						<inp1:rfield2/>
    						<inp1:rfield3/>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>PF-STAFF</inp1:producttype>
    						<inp1:productcategory>PERSONAL</inp1:productcategory>
    						<inp1:code>SUKMUR</inp1:code>
    						<inp1:description>PREAPPROVED</inp1:description>
    						<inp1:productcode>PREAPPROVED</inp1:productcode>
    						<inp1:productdesc>SUKUK MURABAHA - PREAPPROVED</inp1:productdesc>
    						<inp1:segment_type>555</inp1:segment_type>
    						<inp1:scheme_type>1161</inp1:scheme_type>
    						<inp1:lowerlimit>10000</inp1:lowerlimit>
    						<inp1:upperlimit/>
    						<inp1:rfield1>PF</inp1:rfield1>
    						<inp1:rfield2/>
    						<inp1:rfield3/>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>PF-STL</inp1:producttype>
    						<inp1:productcategory>PERSONAL</inp1:productcategory>
    						<inp1:code>SUKMUR</inp1:code>
    						<inp1:description>PREAPPROVED</inp1:description>
    						<inp1:productcode>PREAPPROVED</inp1:productcode>
    						<inp1:productdesc>SUKUK MURABAHA - PREAPPROVED</inp1:productdesc>
    						<inp1:segment_type>555</inp1:segment_type>
    						<inp1:scheme_type>1161</inp1:scheme_type>
    						<inp1:lowerlimit>10000</inp1:lowerlimit>
    						<inp1:upperlimit/>
    						<inp1:rfield1>PF</inp1:rfield1>
    						<inp1:rfield2/>
    						<inp1:rfield3/>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>PF-TOPUP</inp1:producttype>
    						<inp1:productcategory>PERSONAL</inp1:productcategory>
    						<inp1:code>SUKMURLC</inp1:code>
    						<inp1:description>PREAPPROVED</inp1:description>
    						<inp1:productcode>PREAPPROVED</inp1:productcode>
    						<inp1:productdesc>SUKUK MURABAHA LC - PREAPPROVED</inp1:productdesc>
    						<inp1:segment_type>568</inp1:segment_type>
    						<inp1:scheme_type>1174</inp1:scheme_type>
    						<inp1:lowerlimit>10000</inp1:lowerlimit>
    						<inp1:upperlimit/>
    						<inp1:rfield1>PF</inp1:rfield1>
    						<inp1:rfield2/>
    						<inp1:rfield3/>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5/>
    					</inp1:ConfigDetail>
    					<inp1:ConfigDetail>
    						<inp1:producttype>PF-TOPUPSTL</inp1:producttype>
    						<inp1:productcategory>PERSONAL</inp1:productcategory>
    						<inp1:code>SUKMURLC</inp1:code>
    						<inp1:description>SUKUK MURABAHA-LIABILITY CONSOL</inp1:description>
    						<inp1:productcode>TOPUPSTL</inp1:productcode>
    						<inp1:productdesc>SUKUK MURABAHA LC - STL</inp1:productdesc>
    						<inp1:segment_type>562</inp1:segment_type>
    						<inp1:scheme_type>1168</inp1:scheme_type>
    						<inp1:lowerlimit>10000</inp1:lowerlimit>
    						<inp1:upperlimit/>
    						<inp1:rfield1>PF</inp1:rfield1>
    						<inp1:rfield2/>
    						<inp1:rfield3/>
    						<inp1:rfield4>DEFAULT</inp1:rfield4>
    						<inp1:rfield5>7.5</inp1:rfield5>
    					</inp1:ConfigDetail>
    				</inp1:ProductConfigs>
    				<inp1:OfferDetails>
    					<inp1:Auto
    						xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension"/>
    						<inp1:Personal>
    							<inp1:PreApproved>
    								<inp1:Tenor>12</inp1:Tenor>
    								<inp1:Limit>24581</inp1:Limit>
    								<inp1:OutstandingLimit>24581.0</inp1:OutstandingLimit>
    								<inp1:AccountNo>001520000334201</inp1:AccountNo>
    								<inp1:ProfitRate>7</inp1:ProfitRate>
    							</inp1:PreApproved>
    							<inp1:PreApproved>
    								<inp1:Tenor>24</inp1:Tenor>
    								<inp1:Limit>47506</inp1:Limit>
    								<inp1:OutstandingLimit>47506.0</inp1:OutstandingLimit>
    								<inp1:AccountNo>001520000334201</inp1:AccountNo>
    								<inp1:ProfitRate>7</inp1:ProfitRate>
    							</inp1:PreApproved>
    							<inp1:PreApproved>
    								<inp1:Tenor>36</inp1:Tenor>
    								<inp1:Limit>68886</inp1:Limit>
    								<inp1:OutstandingLimit>68886.0</inp1:OutstandingLimit>
    								<inp1:AccountNo>001520000334201</inp1:AccountNo>
    								<inp1:ProfitRate>7</inp1:ProfitRate>
    							</inp1:PreApproved>
    							<inp1:PreApproved>
    								<inp1:Tenor>48</inp1:Tenor>
    								<inp1:Limit>88823</inp1:Limit>
    								<inp1:OutstandingLimit>88823.0</inp1:OutstandingLimit>
    								<inp1:AccountNo>001520000334201</inp1:AccountNo>
    								<inp1:ProfitRate>7</inp1:ProfitRate>
    							</inp1:PreApproved>
    							<inp1:Channel>Y</inp1:Channel>
    							<inp1:SalaryDate>20220924</inp1:SalaryDate>
    							<inp1:availed>N</inp1:availed>
    						</inp1:Personal>
    						<inp1:Card>
    							<inp1:PreApproved>
    								<inp1:ProductCode/>
    								<inp1:ProductTitle/>
    								<inp1:ProductDescription/>
    								<inp1:CreditLimit>24600</inp1:CreditLimit>
    								<inp1:CashLimit/>
    								<inp1:OutStandingLimit>24600.0</inp1:OutStandingLimit>
    								<inp1:AccountNo>009580000225501</inp1:AccountNo>
    								<inp1:EmployerCode/>
    								<inp1:EmployerName/>
    							</inp1:PreApproved>
    						</inp1:Card>
    						<inp1:UtilizedAmount>0.0</inp1:UtilizedAmount>
    						<inp1:AmountInPipeline>0.0</inp1:AmountInPipeline>
    						<inp1:SupplierGracePeriod>14</inp1:SupplierGracePeriod>
    						<inp1:CustomerGracePeriod>44</inp1:CustomerGracePeriod>
    						<inp1:FirstInstallmentStartDate>20231024</inp1:FirstInstallmentStartDate>
    					</inp1:OfferDetails>
    				</inp1:MessageResponseBody>
    			</PFPostTransferResponse>
    		</env:Body>
    	</soapenv:Envelope>
    
    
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
    									<ns3:CardType>C</ns3:CardType>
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
    								<ns3:TotalApprovedTransaction/>
    								<ns3:CardInformation>
    									<ns3:CardNumber>NDU3ODI2MDExNDI1NTY5Mg==</ns3:CardNumber>
    									<ns3:CardType>C</ns3:CardType>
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
    								<ns3:ProductType>PRIME</ns3:ProductType>
    								<ns3:TotalPendingTransactionAmount/>
    								<ns3:ForcePINChange>1</ns3:ForcePINChange>
    								<ns3:StatusReason>NM</ns3:StatusReason>
    								<ns3:StatusDescription>NORMAL CARD</ns3:StatusDescription>
    								<ns3:Reserved1>N</ns3:Reserved1>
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
    
    
    
    response_offer_details= replace_nulls(xml_to_dict(slot_my_offer_res))
    #print(json.dumps(response_card_stmt_epp, indent=4))
    import math
    
    # def get_credit_card_options(salary):
    #     salary = float(salary)
    #     if 5000 <= salary <= 14999:
    #         return ["DER", "EKP"]
    #     elif 15000 <= salary <= 19999:
    #         return ["DEP", "EKS"]
    #     else:
    #         return ["DEP", "EKI"]
    
    # def get_card_by_salary_picsum(salary):
    #     salary = float(salary)
    #     if 5000 <= salary <= 14999:
    #         return "CC_PA_OPT1.png"
    #     elif 15000 <= salary <= 19999:
    #         return "CC_PA_OPT2.png"
    #     else:
    #         return "CC_PA_OPT3.png"
    
    slot_offer_desc = ""
    slot_abort = "yes"
    slot_msg = ""
    slot_SupplierGracePeriod = ""
    slot_CustomerGracePeriod = ""
    slot_FirstInstallmentStartDate = ""
    slot_FirstInstallmentStartDate_temp = ""
    
    slot_card_offer_data = []
    slot_card_offer_image = ""
    slot_card_offer_length = 0
    
    slot_card_choice_data = {}
    slot_picsum_card_1 = ""
    slot_picsum_card_2 = ""
    slot_profitrate = ""
    slot_card_choice = []
    slot_1420_Reserved4 = "N"
    
    
    # Response Success
    if get_value_of(response_offer_details,"StatusCode") == "GTWCCNT0000":
        
         # Product cofig tag found
        if get_value_of(response_offer_details,"MessageResponseBody").get("ProductConfigs"):
            
            
            temp = get_value_of(response_offer_details, "ConfigDetail") if type(get_value_of(response_offer_details, "ConfigDetail")) == list else [get_value_of(response_offer_details, "ConfigDetail")]
            
            cards_from_api = []
            cards_data = {}
            
            for x in temp:
                if x.get("producttype") == "CARD" and x.get("productcategory") == "CREDIT" and x.get("segment_type") == "532":
                    if ( x.get("rfield2") == "CE" and x.get("rfield1") == "DED") or \
                        ( x.get("rfield2") == "TB" and x.get("rfield1") == "EK" ) or \
                            ( x.get("rfield2") == "LP" and x.get("rfield1") =="SC" and x.get("productcode") in ["SHI","SHP","SHS"]):
                        cards_from_api.append(x.get("productcode"))
                        cards_data[x.get("productcode")] = x
            
            print("cards_from_api", cards_from_api)
            
            
            
            get_user_cards_result = get_user_cards(str(slot_MonthlySalary).strip().replace(" ", "").replace(",", ""),cards_from_api,slot_existing_card_families)
            
            if get_user_cards_result:
                
                # Unpacking 3 values from filtering
                slot_card_offer_length,slot_card_offer_image,slot_card_offer_data = get_user_cards_result
            
                
                # Collecting details of each card like lowerlimit....
                print("slot_user_cards_productcode--->",slot_card_offer_data)
                for i in slot_card_offer_data:
                    slot_card_choice_data[i["product_code"]] = cards_data[i["product_code"]]
                    print("Card Details ", slot_card_choice_data)
        
                prepproved_card = get_value_of(response_offer_details,"Card").get("PreApproved")
                
                # Card Offer found 
                if prepproved_card:
                    slot_abort = "no"
    
                    for card in slot_card_offer_data:
                        slot_card_choice.append({
                        "payload": card["display_name"].lower(),
                        "type":"payload",
                        "title":  card["display_name"]
                        })
                    
                    slot_picsum_card_1 = slot_card_offer_image
                        
                    slot_SupplierGracePeriod = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("SupplierGracePeriod","")
                    slot_CustomerGracePeriod = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("CustomerGracePeriod","")
                    slot_FirstInstallmentStartDate = get_value_of(response_offer_details,"MessageResponseBody").get("OfferDetails").get("FirstInstallmentStartDate","")
                    slot_FirstInstallmentStartDate_temp = datetime.strptime(slot_FirstInstallmentStartDate, '%Y%m%d').strftime('%d/%m/%Y') if slot_FirstInstallmentStartDate else slot_FirstInstallmentStartDate
                    
                    
                    slot_CreditLimit = prepproved_card.get("CreditLimit")
                    slot_CashLimit = prepproved_card.get("CashLimit")
                    slot_OutStandingLimit = prepproved_card.get("OutStandingLimit")
                    slot_OutStandingLimit = str(slot_OutStandingLimit).replace(" ","").replace(",","")
                    slot_OutStandingLimit = float(slot_OutStandingLimit)
                    slot_OutStandingLimit = str(int(slot_OutStandingLimit - slot_OutStandingLimit % 500))
                    slot_acc_num = slot_AccountNo = prepproved_card.get("AccountNo")
                    
                    if str(slot_AccountNo)[3:6] == "580" and not(slot_country == "AE"):
                        slot_1420_Reserved4 = "Y"
                    
                    slot_EmployerCode = prepproved_card.get("EmployerCode") if prepproved_card.get("EmployerCode") is not None else "" 
                    slot_EmployerName = prepproved_card.get("EmployerName") if prepproved_card.get("EmployerName") is not None else ""
                    
                
                    # For Picsum
                    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/" + slot_card_offer_image
                
                # Card block not found
                else:
                    slot_msg = "Unable to process your request. Please try after some time."
                    slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Offer Details API Invalid Response - Card Missing")
                    pass
                
            else:
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Card Grid Mismatch with Offer Service")
                slot_msg = "Unable to process your request. Please try after some time."
            
            
                
        
                
        # We did not get any ProductConfig tag
        else:
            slot_msg = "Unable to process your request. Please try after some time."
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Offer Details API Invalid Response - ProductConfig Missing")
    
    # Non success status code
    else:
        slot_msg = "Oops! cannot fetch details now. Please try after sometime."
        
        slot_statuscode = str(get_value_of(response_offer_details,"StatusCode"))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Get Offer Details API Invalid Response StatusCode - {slot_statuscode}")
        pass
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
