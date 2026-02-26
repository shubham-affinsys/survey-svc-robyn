def run():
    global slot_temp_request_id
    global slot_service_9220_request
    global slot_uaepgs_BillerName
    global slot_uaepgs_MerchantID
    global slot_uaepgs_CreditAccountNo
    global slot_uaepgs_TxnReferenceNo
    global slot_uaepgs_TxnFlowStatus
    global slot_uaepgs_TxnDateTime
    global slot_margin_money
    global slot_uaepgs_BillReference
    global slot_uaepgs_AuthCode
    global slot_uaepgs_BankID
    global slot_uaepgs_MCC
    global slot_uaepgs_ProductID
    global slot_temp_request_id
    global slot_uaepgs_TxnReferenceNo
    global slot_uaepgs_CustomerNo
    global slot_uaepgs_ServiceProvider
    global slot_uaepgs_Channel
    global slot_uaepgs_UserID
    global slot_FinnOneAPSID
    global slot_processing_fee
    from datetime import datetime
    time_stamp = datetime.today().strftime('%Y%m%d')
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    slot_temp_request_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    txt=f"""<per:PerformStorePaymentRequest>
             <per:MessageRequestHeader>
                <mes:ServiceId>9221</mes:ServiceId>
                <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
                <mes:ServiceProviderId>SOA</mes:ServiceProviderId>
                <mes:RequestID>{req_id}</mes:RequestID>
                <mes:Language>Canonical</mes:Language>
                <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
                <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
                <mes:MessageStatus>Y</mes:MessageStatus>
                <DigitalSignature/>
             </per:MessageRequestHeader>
             <per:MessageRequestBody>
                <per:PerformStorePaymentDetails>
                      <per:MerchantID>{slot_uaepgs_MerchantID}</per:MerchantID>
                      <per:CreditAccountNo>{slot_uaepgs_CreditAccountNo}</per:CreditAccountNo>
                      <per:TxnType>D</per:TxnType>
                      <per:TxnReferenceNo>{slot_uaepgs_TxnReferenceNo}</per:TxnReferenceNo>
                      <per:TxnFlowStatus>{slot_uaepgs_TxnFlowStatus}</per:TxnFlowStatus>
                      <per:TxnCurrency>AED</per:TxnCurrency>
                      <per:TxnDateTime>{slot_uaepgs_TxnDateTime}</per:TxnDateTime>
                      <per:TxnAmount>{slot_margin_money}</per:TxnAmount>
                      <per:BillReference>{slot_uaepgs_BillReference}</per:BillReference>
                      <per:AuthCode>{slot_uaepgs_AuthCode}</per:AuthCode>
                      <per:BankID>{slot_uaepgs_BankID}</per:BankID>
                      <per:MCC>{slot_uaepgs_MCC}</per:MCC>
                      <per:ProductID>{slot_uaepgs_ProductID}</per:ProductID>
                      <per:ServiceID>9221</per:ServiceID>
                      <per:ServiceRequesterID>DPA</per:ServiceRequesterID>
                      <per:ServiceRequestID>{slot_temp_request_id}</per:ServiceRequestID>
                      <per:CoreXref>{slot_uaepgs_TxnReferenceNo}</per:CoreXref>
                      <per:CustomerNo>{slot_uaepgs_CustomerNo}</per:CustomerNo>
                      <per:ServiceProvider>{slot_uaepgs_ServiceProvider}</per:ServiceProvider>
                      <per:Channel>{slot_uaepgs_Channel}</per:Channel>
                      <per:BillerName>slot_uaepgs_BillerName</per:BillerName>
                      <per:UserID>{slot_uaepgs_UserID}</per:UserID>
                      <per:ApplicationId>{slot_FinnOneAPSID}</per:ApplicationId>
                      <per:FeeAmount>{slot_processing_fee}</per:FeeAmount>
                </per:PerformStorePaymentDetails>
             </per:MessageRequestBody>
          </per:PerformStorePaymentRequest>"""
    
    xml=xml_preprocess(txt)
    xml=xml.replace("slot_uaepgs_BillerName", slot_uaepgs_BillerName)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_service_9220_request=str(DigitalSignatureClient3(xml,privkey))
