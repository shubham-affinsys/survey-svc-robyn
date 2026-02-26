def run():
    global slot_app_date
    global slot_app_date
    global slot_no_of_shares
    global slot_ipo_confirm_request
    global slot_ipo_confirm_request
    global slot_app_date
    global slot_user_amount_input
    global slot_ipo_code
    global slot_lead_bank_code
    global slot_receiving_bank_code
    global slot_app_date
    global slot_category
    global slot_nin_input
    global slot_ipo_dob
    global slot_country
    global slot_city
    global slot_poBox
    global slot_rmn
    global slot_no_of_shares
    global slot_subscription_charges
    global slot_user_amount_input
    global slot_broker_acc
    global slot_broker_id
    global slot_user_amount_input
    global slot_acc_num
    global slot_acc_num
    global slot_citizenship
    global slot_gender
    global slot_minor
    global slot_name
    global slot_nin_input
    global slot_acc_num
    global slot_branch_id
    global slot_ipo_req_type
    global slot_exchange_name
    global slot_ipo_category
    global slot_ipo_tranche
    global slot_ipo_name
    global slot_user_cif
    global slot_exchange_name
    # print("Debug msg",slot_debug)
    import uuid
    from datetime import datetime
    
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime("%d%m%Y")
    slot_app_date = datetime.today()
    slot_app_date = slot_app_date.strftime("%d/%m/%Y")
    request_id = str(uuid.uuid1())
    privkey = get_from_url(DPA_PRIVATE_KEY, "KEY")
    slot_no_of_shares = int(float(slot_user_amount_input))
    EXCHANGE_DATA_MAPPING = {
        "adx": {
            "typeId": "I",
            "refundType": "Credit",
            "paymentType": "Debit",
            "currencyId": "AED",
        }
    }
    data = EXCHANGE_DATA_MAPPING.get(slot_exchange_name.lower(), {})
    
    txt = f"""
    <ipos:IPOServiceRequest>
             <ipos:MessageRequestHeader>
                <mes:ServiceId>3055</mes:ServiceId>
                <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
                <mes:ServiceProviderId>IPO</mes:ServiceProviderId>
                <mes:RequestID>{req_id}</mes:RequestID>
                <mes:Language>Canonical</mes:Language>
                <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
                <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
                <mes:MessageStatus>Y</mes:MessageStatus>
                <DigitalSignature/>
             </ipos:MessageRequestHeader>
             <ipos:MessageRequestBody>
                <ipos:arg0>
                   <ipos:ipoCode>{slot_ipo_code}</ipos:ipoCode>
                   <ipos:leadBankCode>{slot_lead_bank_code}</ipos:leadBankCode>
                   <ipos:recBankCode>{slot_receiving_bank_code}</ipos:recBankCode>
                   <ipos:reqUIID>{request_id}</ipos:reqUIID>
                   <ipos:requestType>CRS</ipos:requestType>
                   <ipos:subscriptionFormVO>
                      <ipos:applicationDate>{slot_app_date}</ipos:applicationDate>
                      <ipos:subscriptionNumber></ipos:subscriptionNumber>
                      <ipos:typeId>{data.get('typeId','1')}</ipos:typeId>
                      <ipos:categoryId>1</ipos:categoryId>
                      <ipos:categoryTypeName>{slot_category}</ipos:categoryTypeName>                  
                      <ipos:nin>{slot_nin_input}</ipos:nin>
                      <ipos:dateOfBirth>{slot_ipo_dob}</ipos:dateOfBirth>
                      <ipos:country>{slot_country}</ipos:country>
                      <ipos:city>{slot_city}</ipos:city>
                      <ipos:poBox>{slot_poBox}</ipos:poBox>
                      <ipos:mobileNumber>{slot_rmn}</ipos:mobileNumber>
                      <ipos:numberOfShares>{slot_no_of_shares}</ipos:numberOfShares>
                      <ipos:shareAmount>1</ipos:shareAmount>
                      <ipos:subscriptionCharges>{slot_subscription_charges}</ipos:subscriptionCharges>
                      <ipos:totalAmount>{slot_user_amount_input}</ipos:totalAmount>
                      <ipos:brokerAccount>{slot_broker_acc}</ipos:brokerAccount>
                      <ipos:brokerId>{slot_broker_id}</ipos:brokerId>
                      <ipos:currencyAmount>{slot_user_amount_input}</ipos:currencyAmount>
                      <ipos:currencyId>{data.get('currencyId','1')}</ipos:currencyId>
                      <ipos:currencyCharges>0</ipos:currencyCharges>
                      <ipos:sharePrice>1</ipos:sharePrice>
                      <ipos:individualTypeId>1</ipos:individualTypeId>
                      <ipos:companyTypeId>2</ipos:companyTypeId>
                      <ipos:paymentType>{data.get('paymentType','1')}</ipos:paymentType>
                      <ipos:debitAccountNumber>{slot_acc_num}</ipos:debitAccountNumber>
                      <ipos:debitAccountBank>013</ipos:debitAccountBank>
                      <ipos:refundType>{data.get('refundType','1')}</ipos:refundType>
                      <ipos:refundAccountNumber>{slot_acc_num}</ipos:refundAccountNumber>
                      <ipos:refundAccountBank>013</ipos:refundAccountBank>
                      <ipos:action>new</ipos:action>
                      <ipos:bankId>013</ipos:bankId>
                      <ipos:branchCode>00001</ipos:branchCode>
                      <ipos:channelId>1</ipos:channelId>
                      <ipos:citizenship>{slot_citizenship}</ipos:citizenship>
                      <ipos:deleted>0</ipos:deleted>
                      <ipos:gender>{slot_gender}</ipos:gender>
                      <ipos:generateSubNo>flase</ipos:generateSubNo>
                      <ipos:minor>{slot_minor}</ipos:minor>
                      <ipos:name>{slot_name}</ipos:name>
                      <ipos:subType>PREPR</ipos:subType>
                      <ipos:version>0</ipos:version>
                      <ipos:xmlAction>1</ipos:xmlAction>
                   </ipos:subscriptionFormVO>
                </ipos:arg0>
                <ipos:arg1>{slot_nin_input}</ipos:arg1>
                <ipos:arg2>050</ipos:arg2>
                <ipos:ServiceCode>DPSSYSTEM</ipos:ServiceCode>
    		    <ipos:FromAccount>{slot_acc_num}</ipos:FromAccount>
                <ipos:Currency>AED</ipos:Currency>
                <ipos:Branch>{slot_branch_id}</ipos:Branch>
                <ipos:IPOReqType>{slot_ipo_req_type}</ipos:IPOReqType>
                <ipos:ExchangeName>{slot_exchange_name}</ipos:ExchangeName>
                <ipos:IPOCategory>{slot_ipo_category}</ipos:IPOCategory>
                <ipos:IPOTranche>{slot_ipo_tranche}</ipos:IPOTranche>
                <ipos:IPOName>{slot_ipo_name}</ipos:IPOName>
                 <cus:CustomerRecord>
                   <cus2:CustomerInformation>
                      <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
                    </cus2:CustomerInformation>
                   </cus:CustomerRecord>
             </ipos:MessageRequestBody>
          </ipos:IPOServiceRequest>"""
    # xml=xml_preprocess(txt)
    # xml = xml.replace(slot_name.replace(" ",""),slot_name)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    
    slot_ipo_confirm_request = str(DigitalSignatureClient3(txt, privkey))
    print("_------------------------>", slot_ipo_confirm_request)
    
