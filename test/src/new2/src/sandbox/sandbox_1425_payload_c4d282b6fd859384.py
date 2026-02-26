def run():
    global slot_current_date
    global slot_current_datetime
    global slot_1425_payload
    global slot_1425_payload
    global slot_1425_payload
    global slot_1425_payload
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_1425_payload
    global slot_user_first_name
    global slot_rmn
    global slot_user_cif
    global slot_CustomerSegment
    global slot_rmn
    global slot_DateOfBirth
    global slot_1425_EventID
    global slot_1425_ServiceID
    global slot_1425_producttype
    global slot_1425_productcode
    global slot_current_date
    global slot_1425_Remarks
    global slot_1425_TransactionType
    global slot_user_primary_lang
    global slot_1425_payload
    global slot_rmn
    global slot_user_last_name
    global slot_FullName
    global slot_1425_payload
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    from datetime import datetime
    import math
    
    
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_current_date = datetime.now().strftime("%Y%m%d")
    slot_current_datetime = datetime.now().strftime("%m/%d/%Y %H:%M:%S %p")
    
    
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn[1:]
        
    
    
    slot_1425_payload = f"""
    <tran:TransactionAuditRequest xmlns:cus="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerRecord" xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:pas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Passbook/PassbookInformation" xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" xmlns:cor="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CorporateInformation" xmlns:vat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/VATInformation" xmlns:ban="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BankInformation" xmlns:kyc="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/KYCInformation" xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress" xmlns:bas="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/BaseEnvironment" xmlns:fat="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/FATCAInformation" xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation" xmlns:cus3="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerStatus" xmlns:tran="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Transaction/TransactionAudit" xmlns:cus1="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerIdentification" xmlns:cus2="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Customer/V1/CustomerInformation">
        <tran:MessageRequestHeader>
          <mes:ServiceId>1425</mes:ServiceId>
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
          <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
          <mes:RequestID>{req_id}</mes:RequestID>
          <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
          <mes:Language>Canonical</mes:Language>
          <DigitalSignature/>
          <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
          <mes:MessageStatus>Y</mes:MessageStatus>
       </tran:MessageRequestHeader>
       <tran:MessageRequestBody>
          <tran:ReqDetails>
             <cus:CustomerRecord>
                <cus1:CustomerIdentification>
                   <cus1:CustomerLoginName></cus1:CustomerLoginName>
                   <cus1:CustomerLoginId></cus1:CustomerLoginId>
                   <cus1:CustomerRole></cus1:CustomerRole>
                </cus1:CustomerIdentification>
                <cus2:CustomerInformation>
                   <cus2:CustomerId>{slot_user_cif}</cus2:CustomerId>
                   <cus2:CustomerSegment>{slot_CustomerSegment}</cus2:CustomerSegment>
                   <per:PersonInformation>
                      <per:FullName>slot_FullName</per:FullName>
                      <per:PersonName>
                         <per:LastName>slot_user_last_name</per:LastName>
                         <per:FirstName>slot_user_first_name</per:FirstName>
                         <per:FullName>slot_FullName</per:FullName>
                      </per:PersonName>
                      <con:ContactInformation>
                          <con:MobileNumbers>
                            <con:MobileNumber>{slot_rmn}</con:MobileNumber>
                         </con:MobileNumbers>
                      </con:ContactInformation>
                      <per:DateOfBirth>{slot_DateOfBirth}</per:DateOfBirth>
                   </per:PersonInformation>
                </cus2:CustomerInformation>
             </cus:CustomerRecord>
             <tran:ExternalRefernceNumber>{req_id}</tran:ExternalRefernceNumber>
             <tran:EventID>{slot_1425_EventID}</tran:EventID>
             <tran:ServiceID>{slot_1425_ServiceID}</tran:ServiceID>
             <tran:ProductType>{slot_1425_producttype}</tran:ProductType>
             <tran:ProductCode>{slot_1425_productcode}</tran:ProductCode>
             <tran:RequestDate>{slot_current_date}</tran:RequestDate>
             <tran:Fields>
                <tran:FieldID></tran:FieldID>
                <tran:FieldValue></tran:FieldValue>
             </tran:Fields>
             <tran:Remarks>{slot_1425_Remarks}</tran:Remarks>
             <tran:Channel>DPA</tran:Channel>
             <tran:BranchCode>998</tran:BranchCode>
             <tran:TransactionType>{slot_1425_TransactionType}</tran:TransactionType>
             <tran:TransactionStatus>S</tran:TransactionStatus>
             <tran:RField1/>
             <tran:RField2>{slot_user_primary_lang}</tran:RField2>
             <tran:RField4>SC</tran:RField4>
             <tran:RemindMeLaterInDays/>
          </tran:ReqDetails>
       </tran:MessageRequestBody>
    </tran:TransactionAuditRequest>"""
    
    
    slot_1425_payload=xml_preprocess(slot_1425_payload)
    slot_1425_payload = slot_1425_payload.replace("slot_FullName",slot_FullName).replace("slot_user_last_name",slot_user_last_name).replace("slot_user_first_name",slot_user_first_name)
    
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_1425_payload=str(DigitalSignatureClient3(slot_1425_payload,privkey))
