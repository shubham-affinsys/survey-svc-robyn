def run():
    global slot_bypass_1445
    global response_profitrate_details
    global slot_profit_rate
    global slot_acc_num
    global slot_abort
    global slot_1445_response
    global slot_abort
    global slot_profitrate
    global slot_profit_rate
    global slot_acc_num
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_profit_rate
    global slot_acc_num
    global slot_1445_response
    global channel_id
    if slot_bypass_1445:
        slot_1445_response="""<PFPostTransferResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageResponseHeader>
          <ns7:ServiceId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1445</ns7:ServiceId>
          <ns7:ServiceRequestorId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns7:ServiceRequestorId>
          <ns7:ServiceProviderId xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns7:ServiceProviderId>
          <ns7:RequestID xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000100056469</ns7:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"/>
          <ns7:TimeStamp xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20230605</ns7:TimeStamp>
          <ns7:RequestLifeCycleStage xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns7:RequestLifeCycleStage>
          <ns7:MessageStatus xmlns:ns7="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns7:MessageStatus>
       </MessageResponseHeader>
       <MessageResponseBody>
          <StatusCode>GTWCCNT0000</StatusCode>
          <StatusDescription>Success</StatusDescription>
          <PostTransferResDetails>
             <EmployerDesc>AL SOUM REAL ESTATE</EmployerDesc>
             <EmployerCode/>
             <EmployerName/>
             <DateOfJoining/>
          </PostTransferResDetails>
          <OfferDetails>
             <Personal>
                <PreApproved>
                   <AccountNo>001520696360901</AccountNo>
                   <ProfitRate>7.49</ProfitRate>
                </PreApproved>
                <Channel/>
                <SalaryDate>20230527</SalaryDate>
                <availed/>
                <EmployerCode/>
                <EmployerName/>
                <LastSalEmployerName>AL SOUM REAL ESTATE</LastSalEmployerName>
                <InstallmentDueDays>90</InstallmentDueDays>
             </Personal>
             <SupplierGracePeriod>15</SupplierGracePeriod>
             <CustomerGracePeriod>37</CustomerGracePeriod>
             <FirstInstallmentStartDate>20230827</FirstInstallmentStartDate>
          </OfferDetails>
       </MessageResponseBody>
    </PFPostTransferResponse>"""
    
    import json
    
    response_profitrate_details=replace_nulls(xml_to_dict(slot_1445_response))
    slot_profit_rate = ""
    slot_acc_num=""
    slot_abort="yes"
    if get_value_of(response_profitrate_details,"MessageResponseBody").get("StatusCode")=="GTWCCNT0000":
        slot_abort="no"
        slot_profitrate = slot_profit_rate=get_value_of(response_profitrate_details,"OfferDetails").get("Personal").get("PreApproved").get("ProfitRate")
        slot_acc_num=get_value_of(response_profitrate_details,"OfferDetails").get("Personal").get("PreApproved").get("AccountNo")
    
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Profit Rate API Invalid Response")
    
    print("slot_profit_rate==>",slot_profit_rate)
    print("slot_acc_num==>",slot_acc_num)
