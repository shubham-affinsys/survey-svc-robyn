def run():
    global slot_reference_number
    global slot_rmn_contry_code
    global channel_id
    global slot_email
    global slot_email_before_otp
    global slot_iban_letter_request
    global slot_iban_selection
    global slot_IBANNumberDetails
    global slot_IBANNumberDetails
    global slot_IBANNumberDetails
    global slot_POBOX
    global slot_City
    global slot_FullName
    global slot_iban_letter_acc_mapping
    global slot_iban_selection
    global slot_user_cif
    global slot_email
    global slot_rmn_contry_code
    global slot_IBANNumberDetails
    global slot_iban_letter_acc_mapping
    privkey = get_from_url(DPA_PRIVATE_KEY, "KEY")
    from datetime import datetime
    
    slot_reference_number = req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime("%Y%m%d")
    slot_rmn_contry_code = channel_id
    slot_email = slot_email_before_otp
    
    if slot_iban_selection != "select_all":
        data = slot_iban_letter_acc_mapping[slot_iban_selection]
        acc_num = data.get("acc_num")
        acc_type = "Current" if data.get("acc_type") == "CA" else "Savings"
        currency = data.get("currency")
        iban_num = data.get("iban_num")
        acc_open_date = data.get("acc_open_date")
        slot_IBANNumberDetails = ":".join([acc_num, acc_type, currency,iban_num,acc_open_date])
    
    else:
        slot_IBANNumberDetails = ""
        iban_details_list = []
        for _,data in slot_iban_letter_acc_mapping.items():
            acc_num = data.get("acc_num")
            acc_type = "Current" if data.get("acc_type") == "CA" else "Savings"
            currency = data.get("currency")
            iban_num = data.get("iban_num")
            acc_open_date = data.get("acc_open_date")
            iban_details_list.append(":".join([acc_num, acc_type, currency, iban_num,acc_open_date]))
        slot_IBANNumberDetails = ";".join(iban_details_list)
    
    
    pac_offers = f"""
    <TransactionAlertRequest
       xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert"
       xmlns:xsd="http://www.w3.org/2001/XMLSchema"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageRequestHeader>
          <ServiceId
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
             6329</ServiceId>
          <ServiceRequestorId
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
             DPA</ServiceRequestorId>
          <ServiceProviderId
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
             IST</ServiceProviderId>
          <RequestID
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
          <Language
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
             Canonical</Language>
          <TimeStamp
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
          <RequestLifeCycleStage
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
             RQST</RequestLifeCycleStage>
          <MessageStatus
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
             Y</MessageStatus>
          <DigitalSignature/>
       </MessageRequestHeader>
       <MessageRequestBody>
          <entry>
             <key>CustomerNumber</key>
             <value>{slot_user_cif}</value>
          </entry>
          <entry>
             <key>CustomerName</key>
             <value>slot_FullName</value>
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
             <key>POBOX</key>
             <value>slot_POBOX</value>
          </entry>
          <entry>
             <key>City</key>
             <value>slot_City</value>
          </entry>
          <entry>
             <key>IBANNumberDetails</key>
             <value>{slot_IBANNumberDetails}</value>
          </entry>
          <entry>
             <key>TemplateType</key>
             <value>Letter</value>
          </entry>
          <entry>
             <key>DocumentType</key>
             <value>Account</value>
          </entry>
       </MessageRequestBody>
    </TransactionAlertRequest>
    """
    
    xml = xml_preprocess(pac_offers)
    xml = xml.replace("slot_POBOX", slot_POBOX)
    xml = xml.replace("slot_City", slot_City)
    xml = xml.replace("slot_FullName", slot_FullName)
    
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    
    slot_iban_letter_request = str(DigitalSignatureClient3(xml, privkey))
    # print("_------------------------>",slot_get_offer_request)
    
