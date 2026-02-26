def run():
    global slot_correlation_id
    global slot_callback_to_validate
    global slot_generic_link_generated_for
    global slot_link_title
    global slot_service_6329
    global slot_service_6329_request
    global slot_transaction_id
    global slot_customer_type_core
    global slot_user_cif
    global slot_NationId
    global slot_FinnOneAPSID
    global slot_review_fullName
    global slot_email
    global slot_rmn_contry_code
    global slot_correlation_id
    global slot_correlation_id
    global slot_service_6329
    global slot_transaction_id
    global slot_transaction_id
    global slot_transaction_id
    global slot_transaction_id
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import uuid
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y-%m-%dT%H:%M:%S')
    slot_correlation_id = slot_transaction_id[:8] + '-' + slot_transaction_id[8:12] + '-' + slot_transaction_id[12:16] + '-' + slot_transaction_id[16:20] + '-' + slot_transaction_id[20:]
    slot_callback_to_validate = "Documents Upload"
    slot_generic_link_generated_for = "docs_upload"
    slot_link_title = "Upload Documents"
    
    CustomerKey = "ETB" if slot_customer_type_core == "etb" else "NTB"
    
    slot_service_6329 = f"""<TransactionAlertRequest
        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert"
        xmlns:xsd="http://www.w3.org/2001/XMLSchema"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
        <MessageRequestHeader>
            <ServiceId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6329</ServiceId>
            <ServiceRequestorId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
            <ServiceProviderId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IST</ServiceProviderId>
            <RequestID
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
            <Language
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>    
                <TimeStamp
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
                <RequestLifeCycleStage
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
                <MessageStatus
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
                <DigitalSignature/>
            </MessageRequestHeader>
            <MessageRequestBody>
                <entry>
                   <key>TemplateID</key>
                   <value>Temp</value>
                </entry>
                <entry>
                   <key>CustomerCIF</key>
                   <value>{slot_user_cif}</value>
                </entry>
                <entry>
                   <key>EmiratesID</key>
                   <value>{slot_NationId}</value>
                </entry>  
                <entry>
                   <key>ApplicationID</key>
                   <value>{slot_FinnOneAPSID}</value>
                </entry>        
                <entry>
                   <key>CustomerName</key>
                   <value>{slot_review_fullName}</value>
                </entry>
                <entry>
                   <key>EmailID</key>
                   <value>{slot_email}</value>
                </entry>
                <entry>
                   <key>MobileNumber</key>
                   <value>{slot_rmn_contry_code}</value>
                </entry>
                <entry>
                   <key>Language</key>
                   <value>ENG</value>
                </entry>
                <entry>
                    <key>CustomerKey</key>
                    <value>{CustomerKey}</value>
                </entry>
                <entry>
                    <key>ChannelRefNo</key>
                    <value>{slot_correlation_id}</value>
                </entry>
                <entry>
                    <key>TemplateType</key>
                    <value>Upload_Document</value>
                </entry>
                <entry>
                   <key>correlationId</key>
                   <value>{slot_correlation_id}</value>
                </entry>
            </MessageRequestBody>
        </TransactionAlertRequest>
    """
    
    #xml=xml_preprocess(slot_service_6329)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_service_6329_request=str(DigitalSignatureClient3(slot_service_6329,privkey))
    # print("_------------------------>",slot_service_6329_request)
