def run():
    global slot_bypass_1516
    global slot_response_1516
    global slot_response_1516
    global slot_abort
    global slot_msg
    global slot_statuscode
    global slot_txn_log_to_producer
    global slot_response_1516
    global slot_abort
    global slot_logo
    global slot_1516_CardReferenceNumber
    global slot_1516_CardNumberGenerated
    global slot_1516_ApplicationID
    global slot_1516_EmbossedName
    global slot_1516_CardProductCode
    global slot_1516_CardLimit
    global slot_1516_CardLimit_picsum
    global slot_1516_CardLimit_picsum
    global slot_1516_CardLimit_picsum
    global slot_1516_CardLimit_picsum
    global slot_1516_EKMobileNumber
    global slot_1516_EKEmailID
    global slot_1516_CardNumberGenerated
    global slot_1516_CardNumberGenerated
    global slot_1516_card_type
    global slot_abort
    global slot_msg
    global channel_id
    global slot_response_1516
    global slot_final_image
    global slot_1516_CardLimit_picsum
    global slot_1516_CardLimit_picsum
    global slot_1516_CardNumberGenerated
    global slot_response_1516
    global slot_1516_CardLimit_picsum
    global slot_1516_CardNumberGenerated
    global slot_productcode
    global slot_response_1516
    global slot_statuscode
    global slot_response_1516
    global slot_1516_CardNumberGenerated
    global slot_1516_CardLimit
    if slot_bypass_1516:
        slot_response_1516 = """
           <CompositeInstantCardIssueResponse xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance" xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:dtime="http://www.oracle.com/XSL/Transform/java/ae.dib.soa.CustomJavaExtension" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Composites/CompositeInstantCardIssuance" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
    
       <MessageResponseHeader>
    
          <ns3:ServiceId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">1516</ns3:ServiceId>
    
          <ns3:ServiceRequestorId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA</ns3:ServiceRequestorId>
    
          <ns3:ServiceProviderId xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns3:ServiceProviderId>
    
          <ns3:RequestID xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">MBA0000000506440</ns3:RequestID>
    
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
    
          <ns3:TimeStamp xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20220720</ns3:TimeStamp>
    
          <ns3:RequestLifeCycleStage xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns3:RequestLifeCycleStage>
    
          <ns3:MessageStatus xmlns:ns3="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns3:MessageStatus>
    
       </MessageResponseHeader>
    
       <MessageResponseBody>
    
          <ReturnCodeDetails>
    
             <StatusCode>0</StatusCode>
    
             <StatusDesc>SUCCESS</StatusDesc>
    
          </ReturnCodeDetails>
    
          <ResponseDetails>
    
             <CardReferenceNumber>MBA0000000506440</CardReferenceNumber>
    
             <CardNumberGenerated>4546491000245971</CardNumberGenerated>
    
             <ApplicationID>7728215</ApplicationID>
    
             <EmbossedName>TEST NAME</EmbossedName>
    
             <CardProductCode>DEP</CardProductCode>
    
             <CardLimit>12000</CardLimit>
    
             <EKMobileNumber>0585602204</EKMobileNumber>
    
             <EKEmailID>pravin.jeno-uat@dibuat.ae</EKEmailID>
    
             <ReferenceName1/>
    
             <ReferencePhone1/>
    
             <ReferenceName2/>
    
             <ReferencePhone2/>
    
             <DebitPaymentOption>F</DebitPaymentOption>
    
          </ResponseDetails>
    
       </MessageResponseBody>
    
    </CompositeInstantCardIssueResponse>
    
     
        """
    
    CREDIT_CARDS_DESCRIPTION = {
        "DER": {
            "name": "Consumer Reward",
        },
    
        "DEP": {
            "name": "Consumer Platinum",
        },
    
        "EKP": {
            "name": "Emirates Skywards Platinum"
        },
    
        "EKI": {
            "name": "Emirates Skywards Infinite"
        },
    
        "EKS": {
            "name": "Emirates Skywards Signature"
        },
        "SHI":{
            "name":"Shams Infinite"
        },
        "SHP":{
                
                "name": "Shams Platinum"
            },
        "SHS":{
                "name":"Shams Signature"
         }
    }
    
    PRODUCT_CODE_IMAGE_MAPPING = {
        "DEP":"CP","DER":"CR","EKI":"EKI","EKP":"EKP","EKS":"EKS"
    }
    slot_response_1516 = replace_nulls(xml_to_dict(slot_response_1516))
    
    # 1516 Success
    if get_value_of(slot_response_1516,"ReturnCodeDetails").get("StatusCode") and get_value_of(slot_response_1516,"ReturnCodeDetails").get("StatusCode") == "0":   
        ResponseDetails = get_value_of(slot_response_1516,"MessageResponseBody")["ResponseDetails"]
       
        # Card details Found
        if ResponseDetails:
    
            slot_abort = "no"  
            slot_logo =  MINIO_URL_INTERNAL + "/files/picsum_assets/"+ slot_final_image
    
    
            slot_1516_CardReferenceNumber = ResponseDetails.get("CardReferenceNumber")
            slot_1516_CardNumberGenerated = ResponseDetails.get("CardNumberGenerated")
            slot_1516_ApplicationID = ResponseDetails.get("ApplicationID")
            slot_1516_EmbossedName = ResponseDetails.get("EmbossedName")
            slot_1516_CardProductCode = ResponseDetails.get("CardProductCode")
                
            slot_1516_CardLimit = ResponseDetails.get("CardLimit")
            slot_1516_CardLimit_picsum = str(slot_1516_CardLimit).replace(",","").replace(" ","")
            slot_1516_CardLimit_picsum = float(slot_1516_CardLimit_picsum)
            slot_1516_CardLimit_picsum = customize_amount(slot_1516_CardLimit_picsum)[:-3]
            slot_1516_CardLimit_picsum = "AED " + slot_1516_CardLimit_picsum
       
       
            slot_1516_EKMobileNumber = ResponseDetails.get("EKMobileNumber")
            slot_1516_EKEmailID = ResponseDetails.get("EKEmailID")
            slot_1516_CardNumberGenerated = str(slot_1516_CardNumberGenerated)
            slot_1516_CardNumberGenerated = slot_1516_CardNumberGenerated[:6] + "*" * 6 + slot_1516_CardNumberGenerated[-4:]
            slot_1516_card_type = CREDIT_CARDS_DESCRIPTION[slot_productcode]["name"]
    
       # No Card details Found
        else:
            slot_abort = "yes"
            slot_msg = "Unable to process your request. Please try after some time."
           
    
    # 1516 Failure
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        
        slot_statuscode = get_value_of(slot_response_1516,"ReturnCodeDetails").get("StatusCode")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"CCSTL Confirm API Invalid Response StatusCode - {slot_statuscode}")
    
     
     
     
