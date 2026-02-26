def run():
    global slot_uaepgs_ServiceProvider
    global slot_uaepgs_Channel
    global slot_uaepgs_BillerName
    global slot_uaepgs_UserID
    global slot_service_9516_request
    global slot_uaepgs_Channel
    from datetime import datetime
    time_stamp = datetime.today().strftime('%Y%m%d')
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY") 
    slot_uaepgs_ServiceProvider = get_env_or_default("ENV_3X1_UAEPGS_ServiceProvider", "15")
    slot_uaepgs_Channel = get_env_or_default("ENV_3X1_UAEPGS_Channel", "UAEPGS")
    slot_uaepgs_BillerName = get_env_or_default("ENV_3X1_UAEPGS_BillerName", "OQJR QGBVFIDOCETED JWVQPOQT")
    slot_uaepgs_UserID = get_env_or_default("ENV_3X1_UAEPGS_UserID", "462484") 
    txt=f"""
    <get:GetConfigurationParametersRequest xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader" xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status" xmlns:get="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Authentication/GetConfigurationParameters">
       <mes:MessageHeader>
          <mes:ServiceId>9516</mes:ServiceId>
          <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
          <mes:ServiceProviderId>OMNI</mes:ServiceProviderId>
          <mes:RequestID>{req_id}</mes:RequestID>
          <mes:Language>Canonical</mes:Language>
          <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
          <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
          <mes:MessageStatus>Y</mes:MessageStatus>
          <DigitalSignature/>
       </mes:MessageHeader>
       <get:MessageRequestBody>
          <get:ConfigurationData>
                <get:ParameterType>UAEPGS</get:ParameterType>
                <get:ParameterKey></get:ParameterKey>
                <get:ChannelIdentifier>{slot_uaepgs_ServiceProvider}</get:ChannelIdentifier>
          </get:ConfigurationData>
       </get:MessageRequestBody>
    </get:GetConfigurationParametersRequest>""" 
    xml=xml_preprocess(txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_service_9516_request=str(DigitalSignatureClient3(xml,privkey))
    # print("_------------------------>",slot_service_9516_request)
