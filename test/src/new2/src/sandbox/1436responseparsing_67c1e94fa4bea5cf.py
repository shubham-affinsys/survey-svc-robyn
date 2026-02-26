def run():
    global slot_bypass_1436
    global slot_profit_rate
    global slot_acc_num
    global slot_DateOfJoining
    global slot_InstallmentDueDays
    global slot_abort
    global slot_1436_response
    global slot_abort
    global slot_profit_rate
    global slot_DateOfJoining
    global slot_InstallmentDueDays
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_profit_rate
    global slot_acc_num
    global slot_DateOfJoining
    global slot_InstallmentDueDays
    global slot_1436_response
    global channel_id
    if slot_bypass_1436:
        slot_1436_response="""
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
    
    import json
    
    response_profitrate_details=replace_nulls(xml_to_dict(slot_1436_response))
    slot_profit_rate = ""
    slot_acc_num=""
    slot_DateOfJoining=""
    slot_InstallmentDueDays=""
    slot_abort="yes"
    if get_value_of(response_profitrate_details,"MessageResponseBody").get("StatusCode")=="GTWCCNT0000":
        slot_abort="no"
        slot_profit_rate = get_value_of(response_profitrate_details,"OfferDetails").get("PersonalLCSTL").get("ProfitRate")
        slot_DateOfJoining = get_value_of(response_profitrate_details,"PostTransferResDetails").get("DateOfJoining","")
        slot_InstallmentDueDays=get_value_of(response_profitrate_details,"OfferDetails").get("PersonalLCSTL").get("InstallmentDueDays")
    
        #slot_profitrate = slot_profit_rate=get_value_of(response_profitrate_details,"OfferDetails").get("Personal").get("PreApproved").get("ProfitRate")
    
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Profit Rate API Invalid Response")
    
    print("slot_profit_rate==>",slot_profit_rate)
    print("slot_acc_num==>",slot_acc_num)
    print("slot_DateOfJoining==>",slot_DateOfJoining)
    print("slot_InstallmentDueDays==>",slot_InstallmentDueDays)
    
