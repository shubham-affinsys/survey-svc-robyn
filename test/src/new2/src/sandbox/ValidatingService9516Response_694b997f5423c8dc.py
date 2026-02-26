def run():
   global slot_uaepgs_configs_params
   global slot_abort
   global slot_uaepgs_configs_params
   global slot_Bypass_service_9516
   global slot_service_9516_response
   global slot_uaepgs_configs_params
   global slot_statuscode
   global slot_txn_log_to_producer
   global slot_abort
   global slot_txn_log_to_producer
   global channel_id
   global channel_id
   global slot_service_9516_response
   global slot_uaepgs_configs_params
   global slot_statuscode
   if slot_Bypass_service_9516 != "no":
      slot_service_9516_response = """<GetConfigurationParametersResponse xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Authentication/GetConfigurationParameters" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Authentication/GetConfigurationParameters">
                       <ns0:MessageHeader xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">
                          <ns0:ServiceId>9516</ns0:ServiceId>
                          <ns0:ServiceRequestorId>DBK</ns0:ServiceRequestorId>
                          <ns0:ServiceProviderId>OMNI</ns0:ServiceProviderId>
                          <ns0:RequestID>1212121212</ns0:RequestID>
                          <ns0:TimeStamp>20092021</ns0:TimeStamp>
                          <ns0:RequestLifeCycleStage>RESP</ns0:RequestLifeCycleStage>
                          <ns0:MessageStatus>Y</ns0:MessageStatus>
                       </ns0:MessageHeader>
                       <MessageResponseBody>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmbf_5</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmpf_1</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmpf_2</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>WebServiceURL</ParameterKey>
                             <ParameterValue>https://pgt.cbuaepay.ae/PGExternalStatusService /StatusService_v11.svc</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>DeliveryStatus</ParameterKey>
                             <ParameterValue>CFM</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ServiceCode</ParameterKey>
                             <ParameterValue>DBSSYSTEM</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>InStringECode</ParameterKey>
                             <ParameterValue>E</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>AuthStatus</ParameterKey>
                             <ParameterValue>A</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>AAAAAA</ParameterKey>
                             <ParameterValue>5fydbs9t02</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_BillReference</ParameterKey>
                             <ParameterValue>billRef</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>MinAmountVal</ParameterKey>
                             <ParameterValue>5</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>MaxAmountVal</ParameterKey>
                             <ParameterValue>999999999</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>MaxInwardAmtVal</ParameterKey>
                             <ParameterValue>40000</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>IsUAEPGSEnabled</ParameterKey>
                             <ParameterValue>Y</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>UploadBranch</ParameterKey>
                             <ParameterValue>092</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ReceivableGLBranch</ParameterKey>
                             <ParameterValue>092</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ExpenseGLBranch</ParameterKey>
                             <ParameterValue>092</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>Fee</ParameterKey>
                             <ParameterValue>2</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>TransactionCode</ParameterKey>
                             <ParameterValue>U05</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ReversalProductCode</ParameterKey>
                             <ParameterValue>RP04</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ReversalTransactionCode</ParameterKey>
                             <ParameterValue>U06</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>RetryCount</ParameterKey>
                             <ParameterValue>4</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>RedirectionURL</ParameterKey>
                             <ParameterValue>https://pgt.cbuaepay.ae/PGCustomerPortal/transactionmanagement/merchantform</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_Description</ParameterKey>
                             <ParameterValue>Digital banking</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_Language</ParameterKey>
                             <ParameterValue>EN</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_MerchantID</ParameterKey>
                             <ParameterValue>Test601202K007</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_Password</ParameterKey>
                             <ParameterValue>8wtf6044sz</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>WA_pp_ProductID</ParameterKey>
                             <ParameterValue>RETL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_ReturnURL</ParameterKey>
                             <ParameterValue>https://mobilitydevnew.dib.ae/uaepgs</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_SubMerchantID</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_TxnCurrency</ParameterKey>
                             <ParameterValue>AED</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ProductCode</ParameterKey>
                             <ParameterValue>UP03</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ReceivableGL</ParameterKey>
                             <ParameterValue>172075575</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ExpenseGL</ParameterKey>
                             <ParameterValue>472072053</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>IBAN</ParameterKey>
                             <ParameterValue>999108031350656</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>WA_UAEPGSGL</ParameterKey>
                             <ParameterValue>472072051</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>WA_UAEPGSGLBranch</ParameterKey>
                             <ParameterValue>092108031350601</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmpf_3</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmpf_4</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmpf_5</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_TxnExpiryDateTime</ParameterKey>
                             <ParameterValue>-1</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_TxnType</ParameterKey>
                             <ParameterValue>DD</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>pp_Version</ParameterKey>
                             <ParameterValue>1.1</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmbf_1</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmbf_2</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmbf_3</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                          <ConfigurationParams>
                             <StatusCode>000</StatusCode>
                             <StatusDescription/>
                             <ParameterType>UAEPGS</ParameterType>
                             <ParameterKey>ppmbf_4</ParameterKey>
                             <ParameterValue>NULL</ParameterValue>
                          </ConfigurationParams>
                       </MessageResponseBody>
                    </GetConfigurationParametersResponse>"""
   response_dict = replace_nulls(xml_to_dict(slot_service_9516_response.replace("NULL", "")))
   response_body = get_value_of(response_dict, "MessageResponseBody")

   slot_uaepgs_configs_params = {}
   slot_abort = "yes"

   try:
      if "FaultDetails" in response_body:
         slot_statuscode = get_element_from_dict(response_body, "ErrorCode")
         slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"UAE PGS Get Configuration API Invalid Response ErrorCode - {slot_statuscode}")
      else:
         slot_abort = "no"
         temp_values = response_body["ConfigurationParams"]
 
         for item in temp_values:
               slot_uaepgs_configs_params[item['ParameterKey']] = item['ParameterValue']
 
   except Exception as e:
      slot_txn_log_to_producer = log_stage( "Final Response", "System Aborted", "UAE PGS Get Configuration API Invalid Response")
 
   slot_uaepgs_configs_params = replace_nulls(slot_uaepgs_configs_params)
