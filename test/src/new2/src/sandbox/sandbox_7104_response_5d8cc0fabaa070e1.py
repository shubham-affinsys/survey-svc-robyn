def run():
    global slot_bypass_7104
    global slot_7104_response
    global slot_abort
    global slot_CardResponseData
    global slot_7104_response
    global slot_CardResponseData
    global slot_CardResponseData
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_7104_response
    global slot_7104_response
    global slot_abort
    global slot_limit_modified
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_statuscode
    global slot_7104_response
    global slot_7104_response
    if slot_bypass_7104:
        slot_7104_response = """
        <CreditLimitIncDecResponse xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Card/V1/CreditLimitIncDec" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Card/V1/CreditLimitIncDec">
    
       <ns1:MessageResponseHeader>
    
          <ns2:ServiceId xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">7104</ns2:ServiceId>
    
          <ns2:ServiceRequestorId xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DBK</ns2:ServiceRequestorId>
    
          <ns2:ServiceProviderId xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">FINNONE</ns2:ServiceProviderId>
    
          <ns2:RequestID xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DBK0000003587249</ns2:RequestID>
    
          <ns2:TimeStamp xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220321</ns2:TimeStamp>
    
          <ns2:RequestLifeCycleStage xmlns:ns2="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns2:RequestLifeCycleStage>
    
       </ns1:MessageResponseHeader>
    
       <ns1:MessageResponseBody>
    
          <ns1:ReturnCodeDetails>
    
             <ns1:StatusCode>S-000</ns1:StatusCode>
    
             <ns1:StatusDesc>Success</ns1:StatusDesc>
    
          </ns1:ReturnCodeDetails>
    
          <ns1:ResponseDetails>
    
             <ns1:ErrorCode>000</ns1:ErrorCode>
    
             <ns1:ErrorMessage>SUCCESS</ns1:ErrorMessage>
    
            <ns1:ReviewResponse>
    
                <ns1:tenor>120</ns1:tenor>
    
                <ns1:approvedOffer>5600369</ns1:approvedOffer>
    
                <ns1:approvedAmount>30500</ns1:approvedAmount>
    
                <ns1:F1ProductCode>CREDIT</ns1:F1ProductCode>
    
                <ns1:salePrice>145790</ns1:salePrice>
    
                <ns1:totalQuantity>5.67</ns1:totalQuantity>
    
                <ns1:salePriceWords>One Hundred Forty-Five thousand Seven Hundred Ninety</ns1:salePriceWords>
    
                <ns1:unitPrice>25714.5</ns1:unitPrice>
    
                <ns1:monthlyQuantity>.0374</ns1:monthlyQuantity>
    
                <ns1:tenorCard>120</ns1:tenorCard>
    
             </ns1:ReviewResponse>
    
             <ns1:ProductConfigs/>
    
             <ns1:CardResponseData>
    
                <ns1:LascdTenorCard>120</ns1:LascdTenorCard>
    
                <ns1:LascdMonthlyQuantity>.0374</ns1:LascdMonthlyQuantity>
    
                <ns1:LascdTotalQuantity>5.67</ns1:LascdTotalQuantity>
    
                <ns1:LascdSalePriceWords>One Hundred Forty-Five thousand Seven Hundred Ninety</ns1:LascdSalePriceWords>
    
                <ns1:LascdTenor>120</ns1:LascdTenor>
    
                <ns1:LascdPurchasePrice>30500</ns1:LascdPurchasePrice>
    
                <ns1:LascdSalePrice>145790</ns1:LascdSalePrice>
    
                <ns1:LascdProfit>115290</ns1:LascdProfit>
    
                <ns1:LascdMeasurmentUnit>MT</ns1:LascdMeasurmentUnit>
    
                <ns1:LascdUnitPrice>25714.5</ns1:LascdUnitPrice>
    
             </ns1:CardResponseData>
    ReturnCodeDetails
          </ns1:ResponseDetails>
    
       </ns1:MessageResponseBody>
    
    </CreditLimitIncDecResponse>
        """
        
        
    
    import json
    import base64
    import math
    
    slot_7104_response = replace_nulls(xml_to_dict(slot_7104_response))
    slot_abort = "yes"
    slot_CardResponseData = {}
    
    
    # Success Status code 
    if get_value_of(slot_7104_response,"MessageResponseBody").get("ReturnCodeDetails",{}).get("StatusCode","") == "S-000":
        
        slot_CardResponseData = get_value_of(slot_7104_response,"CardResponseData")
        
        # Got CardResponseData tag
        if slot_CardResponseData:
            slot_abort = "no"
            slot_limit_modified = True
        
        # Empty CardResponse Date
        else:
        	slot_msg = "Unable to process your request. Please try after some time."
        	slot_txn_log_to_producer = log_stage("Final Response","System Aborted","7104 API Invalid Response - Missing CardResponse")
            
        
        
    # Error Status code
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        slot_statuscode = str(get_value_of(slot_7104_response,"MessageResponseBody").get("ReturnCodeDetails",{}).get("StatusCode",""))
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"7104 API Invalid Response StatusCode - {slot_statuscode}")
    
    
    
    
    
    
    
    
