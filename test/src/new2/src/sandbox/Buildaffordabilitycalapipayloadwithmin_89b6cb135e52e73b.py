def run():
    global slot_6326_payload
    global slot_FinnOneAPSID
    global slot_lowest_salary
    global slot_no_child
    global slot_NoOfDependents
    global slot_accommodation
    global slot_NoDomesticWorkerEmployed
    global slot_min_FoodExpenses
    global slot_min_AvgHealthcareExpenses
    global slot_min_TravelExpenses
    global slot_min_InsuranceTakafulExpenses
    global slot_min_UtilityInternetMobileCosts
    global slot_min_OthersExpectedExpenses
    global slot_min_MiscellaneousExpenses
    global slot_min_HousingRentExpenses
    global slot_min_PropertyTaxes
    global slot_min_WagesPaidDomesticWorkers
    global slot_min_AverageEducationExpenses
    global slot_min_ChildSpousalExpenses
    global slot_min_CostMaintenanceServices
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    from datetime import datetime
    import math
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DPA" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    current_date = datetime.now()
    formatted_date = current_date.strftime("%d-%b-%Y")
 
 
 
    payload_6326 = f"""
    <GetAffordabilityDetailsRequest xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Finance/GetAffordabilityDetails" xmlns:s="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
       <MessageRequestHeader>
          <ServiceId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6326</ServiceId>
          <ServiceRequestorId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ServiceRequestorId>
          <ServiceProviderId xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ServiceProviderId>
          <RequestID xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{req_id}</RequestID>
          <Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language>
          <TimeStamp xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">{time_stamp}</TimeStamp>
          <RequestLifeCycleStage xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RQST</RequestLifeCycleStage>
          <MessageStatus xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</MessageStatus>
          <DigitalSignature/>
       </MessageRequestHeader>
       <MessageRequestBody>
          <GetAffordabilityComputeRequest>
             <GetAffordabilityHeader>
                <FinnOneAPSID>{slot_FinnOneAPSID}</FinnOneAPSID>
                <SourceChannel>DPA</SourceChannel>
                <XRefNo>{req_id}</XRefNo>
                <TxnDate>{formatted_date}</TxnDate>
             </GetAffordabilityHeader>
             <CustomerAffordabilityInputRequest>
                <AffordFlag>N</AffordFlag>
                <Income>{slot_lowest_salary}</Income>
                <FamilyInUAE>Y</FamilyInUAE>
                <NoOfchildAtSchool>{slot_no_child}</NoOfchildAtSchool>
                <NoOfDependents>{slot_NoOfDependents}</NoOfDependents>
                <Accommodation>{slot_accommodation}</Accommodation>
                <NoDomesticWorkerEmployed>{slot_NoDomesticWorkerEmployed}</NoDomesticWorkerEmployed>
                <WagesPaidDomesticWorkers>{slot_min_WagesPaidDomesticWorkers}</WagesPaidDomesticWorkers>
                <MislFinancialObligation>0</MislFinancialObligation>
             </CustomerAffordabilityInputRequest>
             <CustomerExpenses>
                <MonthlyFoodExpenses>{slot_min_FoodExpenses}</MonthlyFoodExpenses>
                <AvgHealthcareExpenses>{slot_min_AvgHealthcareExpenses}</AvgHealthcareExpenses>
                <TravelExpenses>{slot_min_TravelExpenses}</TravelExpenses>
                <InsuranceTakafulExpenses>{slot_min_InsuranceTakafulExpenses}</InsuranceTakafulExpenses>
                <UtilityInternetMobileCosts>{slot_min_UtilityInternetMobileCosts}</UtilityInternetMobileCosts>
                <OthersExpectedExpenses>{slot_min_OthersExpectedExpenses}</OthersExpectedExpenses>
                <MiscellaneousExpenses>{slot_min_MiscellaneousExpenses}</MiscellaneousExpenses>
                <HousingRentExpenses>{slot_min_HousingRentExpenses}</HousingRentExpenses>
                <PropertyTaxes>{slot_min_PropertyTaxes}</PropertyTaxes>
                <WagesPaidDomesticWorkers>{slot_min_WagesPaidDomesticWorkers}</WagesPaidDomesticWorkers>
                <AverageEducationExpenses>{slot_min_AverageEducationExpenses}</AverageEducationExpenses>
                <ChildSpousalExpenses>{slot_min_ChildSpousalExpenses}</ChildSpousalExpenses>
                <CostMaintenanceServices>{slot_min_CostMaintenanceServices}</CostMaintenanceServices>
             </CustomerExpenses>
          </GetAffordabilityComputeRequest>
       </MessageRequestBody>
    </GetAffordabilityDetailsRequest>
    """
 
    xml=xml_preprocess(payload_6326)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_6326_payload=str(DigitalSignatureClient3(xml,privkey))
