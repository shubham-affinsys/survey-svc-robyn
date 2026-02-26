def run():
    global slot_correlation_id
    global slot_callback_to_validate
    global slot_generic_link_generated_for
    global slot_link_title
    global slot_uaepgs_Amount_temp
    global slot_service_6329
    global slot_service_6329
    global slot_service_6329_request
    global slot_transaction_id
    global slot_customer_type_core
    global slot_uaepgs_web_url
    global slot_uaepgs_AAAAAA
    global slot_uaepgs_Amount_temp
    global slot_uaepgs_BankID
    global slot_uaepgs_BillReference
    global slot_uaepgs_Description
    global slot_uaepgs_CustomerCardNo
    global slot_uaepgs_Language
    global slot_uaepgs_MerchantID
    global slot_uaepgs_Password
    global slot_uaepgs_ProductID
    global slot_uaepgs_ReturnURL
    global slot_uaepgs_SubMerchantID
    global slot_uaepgs_SettlementExpiry
    global slot_uaepgs_TxnCurrency
    global slot_uaepgs_TxnDateTime
    global slot_uaepgs_TxnExpiryDateTime
    global slot_uaepgs_TxnRefNo
    global slot_uaepgs_TxnType
    global slot_uaepgs_Version
    global slot_uaepgs_ppmbf_1
    global slot_uaepgs_ppmbf_2
    global slot_uaepgs_ppmbf_3
    global slot_uaepgs_ppmbf_4
    global slot_uaepgs_ppmbf_5
    global slot_uaepgs_ppmpf_1
    global slot_uaepgs_ppmpf_2
    global slot_uaepgs_ppmpf_3
    global slot_uaepgs_ppmpf_4
    global slot_uaepgs_ppmpf_5
    global slot_NationId
    global slot_rmn_contry_code
    global slot_correlation_id
    global slot_service_6329
    global slot_service_6329
    global slot_uaepgs_Amount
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
    slot_callback_to_validate = "UAE PGS Payment"
    slot_generic_link_generated_for = "uae_pgs"
    slot_link_title = "UAE PGS Payment"
    
    CustomerKey = "ETB" if slot_customer_type_core == "etb" else "NTB"
    
    slot_uaepgs_Amount_temp = "{:.2f}".format(slot_uaepgs_Amount).replace(".", "")
    
    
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
                   <key>UAEPGS_URL</key>
                   <value>{slot_uaepgs_web_url}</value>
                </entry>
                <entry>
                   <key>AAAAAA</key>
                   <value>{slot_uaepgs_AAAAAA}</value>
                </entry>
                <entry>
                   <key>pp_Amount</key>
                   <value>{slot_uaepgs_Amount_temp}</value>
                </entry>
                <entry>
                   <key>pp_BankID</key>
                   <value>{slot_uaepgs_BankID}</value>
                </entry>
                <entry>
                   <key>pp_BillReference</key>
                   <value>{slot_uaepgs_BillReference}</value>
                </entry>
                <entry>
                   <key>pp_Description</key>
                   <value>{slot_uaepgs_Description}</value>
                </entry>
                <entry>
                   <key>pp_CustomerCardNo</key>
                   <value>{slot_uaepgs_CustomerCardNo}</value>
                </entry>
                <entry>
                   <key>pp_Language</key>
                   <value>{slot_uaepgs_Language}</value>
                </entry>
                <entry>
                   <key>pp_MerchantID</key>
                   <value>{slot_uaepgs_MerchantID}</value>
                </entry>
                <entry>
                   <key>pp_Password</key>
                   <value>{slot_uaepgs_Password}</value>
                </entry>
                <entry>
                   <key>pp_ProductID</key>
                   <value>{slot_uaepgs_ProductID}</value>
                </entry>
                <entry>
                   <key>pp_ReturnURL</key>
                   <value>{slot_uaepgs_ReturnURL}</value>
                </entry>
                <entry>
                   <key>pp_SubMerchantID</key>
                   <value>{slot_uaepgs_SubMerchantID}</value>
                </entry>
                <entry>
                   <key>pp_SettlementExpiry</key>
                   <value>{slot_uaepgs_SettlementExpiry}</value>
                </entry>
                <entry>
                   <key>pp_TxnCurrency</key>
                   <value>{slot_uaepgs_TxnCurrency}</value>
                </entry>
                <entry>
                   <key>pp_TxnDateTime</key>
                   <value>{slot_uaepgs_TxnDateTime}</value>
                </entry>
                <entry>
                   <key>pp_TxnExpiryDateTime</key>
                   <value>{slot_uaepgs_TxnExpiryDateTime}</value>
                </entry>
                <entry>
                   <key>pp_TxnRefNo</key>
                   <value>{slot_uaepgs_TxnRefNo}</value>
                </entry>
                <entry>
                   <key>pp_TxnType</key>
                   <value>{slot_uaepgs_TxnType}</value>
                </entry>
                <entry>
                   <key>pp_Version</key>
                   <value>{slot_uaepgs_Version}</value>
                </entry>
                <entry>
                   <key>ppmbf_1</key>
                   <value>{slot_uaepgs_ppmbf_1}</value>
                </entry>
                <entry>
                   <key>ppmbf_2</key>
                   <value>{slot_uaepgs_ppmbf_2}</value>
                </entry>
                <entry>
                   <key>ppmbf_3</key>
                   <value>{slot_uaepgs_ppmbf_3}</value>
                </entry>
                <entry>
                   <key>ppmbf_4</key>
                   <value>{slot_uaepgs_ppmbf_4}</value>
                </entry>
                <entry>
                   <key>ppmbf_5</key>
                   <value>{slot_uaepgs_ppmbf_5}</value>
                </entry>
                <entry>
                   <key>ppmpf_1</key>
                   <value>{slot_uaepgs_ppmpf_1}</value>
                </entry>
                <entry>
                   <key>ppmpf_2</key>
                   <value>{slot_uaepgs_ppmpf_2}</value>
                </entry>
                <entry>
                   <key>ppmpf_3</key>
                   <value>{slot_uaepgs_ppmpf_3}</value>
                </entry>
                <entry>
                   <key>ppmpf_4</key>
                   <value>{slot_uaepgs_ppmpf_4}</value>
                </entry>
                <entry>
                   <key>ppmpf_5</key>
                   <value>{slot_uaepgs_ppmpf_5}</value>
                </entry>
                <entry>
                   <key>eidaNumber</key>
                   <value>{slot_NationId}</value>
                </entry>
                <entry>
                   <key>mobileNumber</key>
                   <value>{slot_rmn_contry_code}</value>
                </entry>
                <entry>
                   <key>correlationId</key>
                   <value>{slot_correlation_id}</value>
                </entry>
                <entry>
                   <key>TemplateType</key>
                   <value>UAEPGS_LINK</value>
                </entry>
            </MessageRequestBody>
        </TransactionAlertRequest>
    """
    slot_service_6329 = slot_service_6329.replace(",", " ")
    #xml=xml_preprocess(slot_service_6329)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_service_6329_request=str(DigitalSignatureClient3(slot_service_6329,privkey))
    # print("_------------------------>",slot_service_6329_request)
