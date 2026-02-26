def run():
    global slot_6326_payload
    global slot_FinnOneAPSID
    global slot_lowest_salary
    global slot_no_child
    global slot_NoOfDependents
    global slot_accommodation
    global slot_NoDomesticWorkerEmployed
    global slot_avg_FoodExpenses
    global slot_avg_AvgHealthcareExpenses
    global slot_avg_TravelExpenses
    global slot_avg_InsuranceTakafulExpenses
    global slot_avg_UtilityInternetMobileCosts
    global slot_avg_OthersExpectedExpenses
    global slot_avg_MiscellaneousExpenses
    global slot_avg_HousingRentExpenses
    global slot_avg_PropertyTaxes
    global slot_avg_WagesPaidDomesticWorkers
    global slot_avg_AverageEducationExpenses
    global slot_avg_ChildSpousalExpenses
    global slot_avg_CostMaintenanceServices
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
                <WagesPaidDomesticWorkers>{slot_avg_WagesPaidDomesticWorkers}</WagesPaidDomesticWorkers>
                <MislFinancialObligation>0</MislFinancialObligation>
             </CustomerAffordabilityInputRequest>
             <CustomerExpenses>
                <MonthlyFoodExpenses>{slot_avg_FoodExpenses}</MonthlyFoodExpenses>
                <AvgHealthcareExpenses>{slot_avg_AvgHealthcareExpenses}</AvgHealthcareExpenses>
                <TravelExpenses>{slot_avg_TravelExpenses}</TravelExpenses>
                <InsuranceTakafulExpenses>{slot_avg_InsuranceTakafulExpenses}</InsuranceTakafulExpenses>
                <UtilityInternetMobileCosts>{slot_avg_UtilityInternetMobileCosts}</UtilityInternetMobileCosts>
                <OthersExpectedExpenses>{slot_avg_OthersExpectedExpenses}</OthersExpectedExpenses>
                <MiscellaneousExpenses>{slot_avg_MiscellaneousExpenses}</MiscellaneousExpenses>
                <HousingRentExpenses>{slot_avg_HousingRentExpenses}</HousingRentExpenses>
                <PropertyTaxes>{slot_avg_PropertyTaxes}</PropertyTaxes>
                <WagesPaidDomesticWorkers>{slot_avg_WagesPaidDomesticWorkers}</WagesPaidDomesticWorkers>
                <AverageEducationExpenses>{slot_avg_AverageEducationExpenses}</AverageEducationExpenses>
                <ChildSpousalExpenses>{slot_avg_ChildSpousalExpenses}</ChildSpousalExpenses>
                <CostMaintenanceServices>{slot_avg_CostMaintenanceServices}</CostMaintenanceServices>
             </CustomerExpenses>
          </GetAffordabilityComputeRequest>
    </MessageRequestBody>
    </GetAffordabilityDetailsRequest>
    """
 
    xml=xml_preprocess(payload_6326)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_6326_payload=str(DigitalSignatureClient3(xml,privkey))
