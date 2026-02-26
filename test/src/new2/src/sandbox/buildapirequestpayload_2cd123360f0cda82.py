def run():
    global slot_submit_card_block_request
    global slot_block_card_reason
    global slot_block_card_reason
    global slot_card_num
    global slot_user_cif
    #print("Debug msg",slot_debug)
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    time_stamp = datetime.today().strftime('%Y%m%d')
    temp_reason = ""
    if slot_block_card_reason == "1":
       temp_reason = "RL"
    elif slot_block_card_reason == "2":
       temp_reason = "RS"
    else:
       temp_reason = "PC"
    
    # slot_card_num = "1111222233334444"
    
    txt=f"""
    <upd:UpdateRequest xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes" xmlns:car="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData" xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation" xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation" xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:upd="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update">
       <upd:MessageRequestHeader>
          <mes:ServiceId>0709</mes:ServiceId>
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
          <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
          <mes:RequestID>{req_id}</mes:RequestID>
          <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
          <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
          <mes:MessageStatus>Y</mes:MessageStatus>
          <mes:Language>Canonical</mes:Language>
          <DigitalSignature/>
       </upd:MessageRequestHeader>
       <upd:MessageRequestBody>
          <upd:RequestDetails>
             <upd:SourceCode>DPASYSTEM</upd:SourceCode>
             <upd:Comments></upd:Comments>
             <upd:DeliveryChoice>B</upd:DeliveryChoice>
             <upd:Reason>{temp_reason}</upd:Reason>
             <car:CardData>
                <car:CardInformation>
                   <car:CardNumber>{slot_card_num}</car:CardNumber>
                </car:CardInformation>
                <car:CIFNumber>{slot_user_cif}</car:CIFNumber>
                <car:RequestforReissue>1</car:RequestforReissue>
             </car:CardData>
          </upd:RequestDetails>
       </upd:MessageRequestBody>
    </upd:UpdateRequest>
    """
    
    # txt="""<upd:UpdateRequest
    # 	xmlns:car="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData"
    # 	xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes"
    # 	xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
    # 	xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
    # 	xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
    # 	xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
    # 	xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
    # 	xmlns:upd="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Update">
    # 	<upd:MessageRequestHeader>
    # 		<mes:ServiceId>0709</mes:ServiceId>
    # 		<mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
    # 		<mes:ServiceProviderId>ESB</mes:ServiceProviderId>
    # 		<mes:RequestID>DPA1664453774446</mes:RequestID>
    # 		<mes:TimeStamp>20220929</mes:TimeStamp>
    # 		<mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
    # 		<mes:MessageStatus>Y</mes:MessageStatus>
    # 		<mes:Language>Canonical</mes:Language>
    # 		<DigitalSignature/>
    # 	</upd:MessageRequestHeader>
    # 	<upd:MessageRequestBody>
    # 		<upd:RequestDetails>
    # 			<upd:SourceCode>DPASYSTEM</upd:SourceCode>
    # 			<upd:Comments/>
    # 			<upd:DeliveryChoice>B</upd:DeliveryChoice>
    # 			<upd:Reason>RS</upd:Reason>
    # 			<car:CardData>
    # 				<car:CardInformation>
    # 					<car:CardNumber>NDU2ODM1MDAwMzU4MTEzNA==</car:CardNumber>
    # 				</car:CardInformation>
    # 				<car:CIFNumber>0241135</car:CIFNumber>
    # 				<car:RequestforReissue>1</car:RequestforReissue>
    # 			</car:CardData>
    # 		</upd:RequestDetails>
    # 	</upd:MessageRequestBody>
    # </upd:UpdateRequest>"""
    
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_submit_card_block_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_card_list_request)
