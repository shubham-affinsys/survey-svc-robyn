def run():
    global slot_dedup_status
    global slot_Bypass_dedup
    global slot_dedup_service_res
    global slot_dedup_status
    global slot_dedup_status
    global slot_dedup_service_res
    slot_dedup_status = ""
    
    if slot_Bypass_dedup == "yes":
        slot_dedup_service_res = """<DeDupKYCResponse xmlns:ns18="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CRATInformation" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PerformDeDeupKYCCheck" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/PerformDeDeupKYCCheck">
       <ns1:MessageResponseHeader>
          <ns8:ServiceId xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">2681</ns8:ServiceId>
          <ns8:ServiceRequestorId xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ns8:ServiceRequestorId>
          <ns8:ServiceProviderId xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">ESB</ns8:ServiceProviderId>
          <ns8:RequestID xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA0730142716073</ns8:RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canon1i1cal</Language>
              <ns8:TimeStamp xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20240730</ns8:TimeStamp>
              <ns8:RequestLifeCycleStage xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</ns8:RequestLifeCycleStage>
              <ns8:MessageStatus xmlns:ns8="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns8:MessageStatus>
           </ns1:MessageResponseHeader>
           <ns1:MessageResponseBody>
              <ns1:ReturnCodeDetails>
                 <ns1:StatusCode>GTWNTB00000</ns1:StatusCode>
                 <ns1:StatusDesc>Success</ns1:StatusDesc>
              </ns1:ReturnCodeDetails>
           </ns1:MessageResponseBody>
        </DeDupKYCResponse>"""
    
    if get_value_of(xml_to_dict(slot_dedup_service_res),"StatusCode")=="GTWNTB00000":
        slot_dedup_status = "new_user"
    else:
        slot_dedup_status = "dedup_customer"
        
