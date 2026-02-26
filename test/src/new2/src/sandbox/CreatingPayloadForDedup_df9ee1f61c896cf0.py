def run():
    global slot_dedup_service_req
    global slot_NationId
    global slot_NationId
    from datetime import datetime
    
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    
    dedup_req = f"""<DeDupKYCRequest
       xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PerformDeDeupKYCCheck"
       xmlns:cust="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation"
       xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
       xmlns:xsd="http://www.w3.org/2001/XMLSchema">
       <MessageRequestHeader>
          <ServiceId
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0389
          </ServiceId>
          <ServiceRequestorId
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA
          </ServiceRequestorId>
          <ServiceProviderId
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB
          </ServiceProviderId>
          <RequestID
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}
          </RequestID>
          <Language
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical
          </Language>
          <TimeStamp
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}
          </TimeStamp>
          <RequestLifeCycleStage
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST
          </RequestLifeCycleStage>
          <MessageStatus
             xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y
          </MessageStatus>
          <DigitalSignature/>
       </MessageRequestHeader>
       <MessageRequestBody>
          <LoginData>
             <DeDeupType>EID</DeDeupType>
             <ServiceCode>DPASYSTEM</ServiceCode>
             <XRef>{req_id}</XRef>
             <RequestType>D</RequestType>
             <cust:CustomerInformation>
                <per:PersonInformation>
                   <per:NameAddressType>Billing</per:NameAddressType>
                   <per:NationId>{slot_NationId}</per:NationId>
                   <per:GovtIssuedID>
                      <per:IdentSerialNum>{slot_NationId}</per:IdentSerialNum>
                      <per:GovOrg/>
                      <per:IDName>NATIONAL-ID</per:IDName>
                   </per:GovtIssuedID>
                </per:PersonInformation>
             </cust:CustomerInformation>
          </LoginData>
       </MessageRequestBody>
    </DeDupKYCRequest>
    """
    
    xml=xml_preprocess(dedup_req)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_dedup_service_req=str(DigitalSignatureClient3(xml,privkey))
