def run():
    global slot_callback_to_validate
    global slot_generic_link_generated_for
    global slot_link_title
    global slot_cheque_required
    global slot_cheque_amount
    global slot_sale_price
    global slot_service_6329
    global slot_service_6329
    global slot_service_6329_request
    global slot_user_moi_nationality
    global slot_cheque_required
    global slot_cheque_amount
    global slot_customer_type_core
    global slot_user_cif
    global slot_NationId
    global slot_review_fullName
    global slot_email
    global slot_rmn_contry_code
    global slot_user_nationality
    global slot_employerName
    global slot_monthly_salary
    global slot_FinnOneAPSID
    global slot_contract_account
    global slot_cost_price
    global slot_profit_amount
    global slot_sale_price
    global slot_tenor_selection
    global slot_processing_fee
    global slot_installment_frequency
    global slot_first_installment_amount
    global slot_last_installment_amount
    global slot_first_installment_date
    global slot_last_installment_date
    global slot_dealer_name
    global slot_car_make
    global slot_car_model
    global slot_car_year
    global slot_correlation_id
    global slot_docs_list
    global slot_cheque_required
    global slot_cheque_amount
    global slot_review_fullName
    global slot_first_installment_amount
    global slot_FinnOneAPSID
    global slot_contract_account
    global slot_service_6329
    global slot_service_6329
    global slot_cheque_amount
    global slot_cheque_amount
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import uuid
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y-%m-%dT%H:%M:%S')
    # slot_correlation_id = str(uuid.uuid4())
    slot_callback_to_validate = "Contract"
    slot_generic_link_generated_for = "contract"
    slot_link_title = "Contract Completion"
    
    slot_cheque_required = "Y"
    
    slot_cheque_amount = slot_sale_price # slot_amt = str(float(slot_financeAmount) + float(slot_profit_amount))
    
    if slot_user_moi_nationality == "1":
        slot_cheque_required = "N"
    
    
    if len(str(slot_cheque_amount).split(".")) >1:
        before_decimal,after_decimal = str(slot_cheque_amount).split(".")
        if int(after_decimal) == 0:
            slot_cheque_amount = before_decimal
    
    
    CustomerKey = "ETB" if slot_customer_type_core == "etb" else "NTB"
    
    slot_service_6329 = f"""<TransactionAlertRequest
        xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Utility/TransactionAlert"
        xmlns:xsd="http://www.w3.org/2001/XMLSchema"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
        <MessageRequestHeader>
            <ServiceId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6329</ServiceId>
            <ServiceRequestorId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
            <ServiceProviderId
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IST</ServiceProviderId>
            <RequestID
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
            <Language
                xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>    
                <TimeStamp
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
                <RequestLifeCycleStage
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
                <MessageStatus
                    xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
                <DigitalSignature/>
            </MessageRequestHeader>
            <MessageRequestBody>
                <entry>
                   <key>TemplateID</key>
                   <value>Temp1</value>
                </entry>
                <entry>
                   <key>CustomerCIF</key>
                   <value>{slot_user_cif}</value>
                </entry>
                <entry>
                   <key>EmiratesID</key>
                   <value>{slot_NationId}</value>
                </entry>
                <entry>
                   <key>CustomerName</key>
                   <value>{slot_review_fullName}</value>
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
                   <key>Language</key>
                   <value>ENG</value>
                </entry>
                <entry>
                   <key>TransactionType</key>
                   <value>Auto Finance</value>
                </entry>
                <entry>
                   <key>Nationality</key>
                   <value>{slot_user_nationality}</value>
                </entry>
                <entry>
                   <key>PlaceOfWork</key>
                   <value>{slot_employerName}</value>
                </entry>
                <entry>
                   <key>MonthlySalary</key>
                   <value>{slot_monthly_salary}</value>
                </entry>
                <entry>
                   <key>ApplicationID</key>
                   <value>{slot_FinnOneAPSID}</value>
                </entry>
                <entry>
                   <key>AccountNumber</key>
                   <value>{slot_contract_account}</value>
                </entry>
                <entry>
                   <key>CostPrice</key>
                   <value>{slot_cost_price}</value>
                </entry>
                <entry>
                   <key>Profit</key>
                   <value>{slot_profit_amount}</value>
                </entry>
                <entry>
                   <key>SalePrice</key>
                   <value>{slot_sale_price}</value>
                </entry>
                <entry>
                   <key>Tenure</key>
                   <value>{slot_tenor_selection}</value>
                </entry>
                <entry>
                   <key>ProcessingFee</key>
                   <value>{slot_processing_fee}</value>
                </entry>
                <entry>
                   <key>InstPaymentFreq</key>
                   <value>{slot_installment_frequency}</value>
                </entry>
                <entry>
                   <key>FirstInstAmount</key>
                   <value>{slot_first_installment_amount}</value>
                </entry>
                <entry>
                   <key>LastInstAmount</key>
                   <value>{slot_last_installment_amount}</value>
                </entry>
                <entry>
                   <key>FirstInstDate</key>
                   <value>{slot_first_installment_date}</value>
                </entry>
                <entry>
                   <key>LastInstDate</key>
                   <value>{slot_last_installment_date}</value>
                </entry>
                <entry>
                   <key>DealerName</key>
                   <value>{slot_dealer_name}</value>
                </entry>
                <entry>
                   <key>CarMake</key>
                   <value>{slot_car_make}</value>
                </entry>
                <entry>
                   <key>CarModel</key>
                   <value>{slot_car_model}</value>
                </entry>
                <entry>
                   <key>CarYear</key>
                   <value>{slot_car_year}</value>
                </entry>
                <entry>
                    <key>ChequeImage</key>
                    <value></value>
                </entry>
                <entry>
                    <key>ChannelRefNo</key>
                    <value>{slot_correlation_id}</value>
                </entry>
                <entry>
                   <key>DocumentList</key>
                   <value>{slot_docs_list}</value>
                </entry>
                <entry>
                    <key>TemplateType</key>
                    <value>ContractForm</value>
                </entry>
                <entry>
                    <key>Cheque Required</key>
                    <value>{slot_cheque_required}</value>
                </entry>
                <entry>
                    <key>Cheque Amount</key>
                    <value>{slot_cheque_amount}</value>
                </entry>
                <entry>
                    <key>Purchaser Name</key>
                    <value>{slot_review_fullName}</value>
                </entry>
                <entry>
                    <key>First Installment Amount</key>
                    <value>{slot_first_installment_amount}</value>
                </entry>
                <entry>
                    <key>Application Number</key>
                    <value>{slot_FinnOneAPSID}</value>
                </entry>
                <entry>
                    <key>Branch Name</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Account Number</key>
                    <value>{slot_contract_account}</value>
                </entry>
                <entry>
                    <key>Cheque Image1</key>
                    <value></value>
                </entry>
                <entry>
                    <key>Cheque Image2</key>
                    <value></value>
                </entry>
            </MessageRequestBody>
        </TransactionAlertRequest>
    """
    
    slot_service_6329 = slot_service_6329.replace(",", " ")
    # xml=xml_preprocess(slot_service_6329)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_service_6329_request=str(DigitalSignatureClient3(slot_service_6329,privkey))
    # print("_------------------------>",slot_service_6329_request)
    
