def run():
    global slot_1436_payload
    global slot_user_cif
    global slot_CustomerType
    global slot_employer_name
    global slot_employer_id
    global slot_country
    global slot_CustomerSegment
    global slot_user_cif
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    print(f"time_stamp ---> {time_stamp}")
    
    pf_rate_request = f"""<pfp:PFPostTransferRequest 
                xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes" 
                xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" 
                xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation" 
                xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation" 
                xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation" 
                xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation" 
                xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress" 
                xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" 
                xmlns:pfp="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/NationalBonds/PFPostTransfer" 
                xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" 
                xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation" 
                xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" 
                xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation" 
                xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification" 
                xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation" 
                xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment" 
                xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord" 
                xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus" 
                xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation">
       <pfp:MessageRequestHeader>
    
          <mes:ServiceId>1436</mes:ServiceId>
    
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
    
          <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
    
          <mes:RequestID>{req_id}</mes:RequestID>
    
          <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
    
          <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
    
          <mes:MessageStatus>Y</mes:MessageStatus>
    
          <mes:Language>Canonical</mes:Language>
    
          <DigitalSignature/>
    
       </pfp:MessageRequestHeader>
    
       <pfp:MessageRequestBody>
    
          <pfp:PostTransferReqDetails>
    
             <cus:CustomerRecord>
    
                <cus2:CustomerInformation>
    
                   <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
    
                   <cus2:CustomerType>{slot_CustomerType}</cus2:CustomerType>
    
                     <per:PersonInformation>
                         <per:NameAddressType></per:NameAddressType>
                         <per:EmploymentData>
                             <per:EmployerIdentification>
                                 <per:EmployerName>{slot_employer_name}</per:EmployerName>
                                 <per:EmployerIdentNum>{slot_employer_id}</per:EmployerIdentNum>
                             </per:EmployerIdentification>
                         </per:EmploymentData>
                         <per:NationalityCode>{slot_country}</per:NationalityCode>
                     </per:PersonInformation>
    
                   <cus2:CustomerSegment>{slot_CustomerSegment}</cus2:CustomerSegment>
    
                </cus2:CustomerInformation>
    
             </cus:CustomerRecord>
    
             <pfp:CustomerNumber>{slot_user_cif}</pfp:CustomerNumber>
    
             <pfp:ProductType>ALL</pfp:ProductType>
    
             <pfp:JourneyVersion>PFSTLTOPUP2</pfp:JourneyVersion>
    
             <pfp:EmployerCategory></pfp:EmployerCategory>
    
          </pfp:PostTransferReqDetails>
    
       </pfp:MessageRequestBody>
    
    </pfp:PFPostTransferRequest>"""
    
    xml=xml_preprocess(pf_rate_request)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_1436_payload=str(DigitalSignatureClient3(xml,privkey))
