def run():
    global slot_bookingDate
    global slot_AF_FINANCE_AMOUNT
    global slot_eid_details
    global slot_eid_issueDate
    global slot_eid_expiryDate
    global slot_ntb_fullName
    global slot_efr_firstNameEnglish
    global slot_efr_lastNameEnglish
    global slot_efr_firstNameArabic
    global slot_efr_lastNameArabic
    global slot_ntb_employerCode
    global slot_ntb_employerName
    global slot_moiAreaDescription
    global slot_moiAreaCode
    global slot_moiPOBOX
    global slot_moiBuildingName
    global slot_moiPhoneNumberHome
    global slot_moiCityCode
    global slot_moiCityDescription
    global slot_moiStreetDescription
    global slot_moiStreetCode
    global slot_moiLocationCode
    global slot_moiLocationDescription
    global slot_moiPlaceOfBirth
    global slot_moiGenderDescription
    global slot_moiGenderCode
    global slot_moiNationalityCode
    global slot_moiNationalityDescription
    global slot_moiFullNameArabic
    global slot_moiMotherName
    global slot_moiFamilyBookNumber
    global slot_moiDateOfBirth
    global slot_moiMaritalDescription
    global slot_moiMaritalCode
    global slot_moiPassportNumber
    global slot_passport_issueDate
    global slot_passport_expiryDate
    global slot_passport_issuingCountry
    global slot_review_addressType
    global slot_isIdentitySuccess
    global slot_user_moi_nationality
    global slot_moiNationalityCode
    global slot_customer_type_core
    global slot_passport_expiryDate
    global slot_etb_Passport_ExpireDate
    global slot_passport_issueDate
    global slot_etb_Passport_IssueDate
    global slot_passport_issuingCountry
    global slot_etb_Passport_Issuer
    global slot_moiBuildingName
    global slot_etb_buildingName
    global slot_moiCityDescription
    global slot_etb_cityDescription
    global slot_moiStreetDescription
    global slot_etb_streetDescription
    global slot_moiDateOfBirth
    global slot_DateOfBirth
    global slot_moiPassportNumber
    global slot_PassportNumber
    global slot_etb_buildingName
    global slot_facematch_review
    global slot_eid_details
    global slot_eid_issueDate
    global slot_eid_issueDate
    global slot_eid_expiryDate
    global slot_eid_expiryDate
    global slot_moiFullNameArabic
    global slot_moiNationalityCode
    global slot_eid_expiryDate
    global slot_moiNationalityCode
    global slot_efr_nationality
    global slot_moiNationalityDescription
    global slot_efr_country
    global slot_moiPassportNumber
    global slot_efr_passport_number
    global slot_passport_expiryDate
    global slot_efr_passport_expiry
    global slot_ntb_employerName
    global slot_efr_employer_name
    global slot_ntb_fullName
    global slot_efr_passport_name
    global slot_moiBuildingName
    global slot_efr_passport_name
    global slot_moiBuildingName
    global slot_efr_data
    global slot_eid_details
    global slot_eid_details
    global slot_efr_data
    global slot_customer_type_core
    global slot_ntb_employerName
    global slot_moiNationalityCode
    global slot_country
    global slot_user_nationality
    global slot_country
    global slot_eid_details
    global slot_ntb_fullName
    global slot_efr_firstNameEnglish
    global slot_efr_lastNameEnglish
    global slot_efr_firstNameArabic
    global slot_efr_lastNameArabic
    global slot_ntb_employerName
    global slot_moiAreaDescription
    global slot_moiAreaCode
    global slot_moiPOBOX
    global slot_moiBuildingName
    global slot_moiPhoneNumberHome
    global slot_moiCityCode
    global slot_moiCityDescription
    global slot_moiStreetDescription
    global slot_moiStreetCode
    global slot_moiLocationCode
    global slot_moiLocationDescription
    global slot_moiPlaceOfBirth
    global slot_moiGenderDescription
    global slot_moiGenderCode
    global slot_moiNationalityCode
    global slot_moiNationalityCode
    global slot_moiNationalityDescription
    global slot_moiMotherName
    global slot_moiFamilyBookNumber
    global slot_moiDateOfBirth
    global slot_moiMaritalDescription
    global slot_moiMaritalCode
    global slot_moiPassportNumber
    global slot_passport_issueDate
    global slot_passport_expiryDate
    global slot_passport_expiryDate
    global slot_passport_issuingCountry
    global slot_moiNationalityCode
    global slot_etb_cityDescription
    global slot_etb_streetDescription
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_efr_data
    global slot_moiNationalityCode
    global slot_efr_data
    global slot_passport_expiryDate
    global slot_eid_issueDate
    global slot_eid_expiryDate
    global slot_efr_eid_expiry
    _, current_date = get_current_uae_date()
    slot_bookingDate = (str(current_date).split()[0]).replace("-", "")
    slot_AF_FINANCE_AMOUNT = get_env_or_default("AF_FINANCE_AMOUNT", "1000000")
    slot_eid_details = ""
    slot_eid_issueDate = ""
    slot_eid_expiryDate = ""
    slot_ntb_fullName = ""
    slot_efr_firstNameEnglish = ""
    slot_efr_lastNameEnglish = ""
    slot_efr_firstNameArabic = ""
    slot_efr_lastNameArabic = ""
    slot_ntb_employerCode = ""
    slot_ntb_employerName = ""
    slot_moiAreaDescription = ""
    slot_moiAreaCode = ""
    slot_moiPOBOX = ""
    slot_moiBuildingName = ""
    slot_moiPhoneNumberHome = ""
    slot_moiCityCode = ""
    slot_moiCityDescription = ""
    slot_moiStreetDescription = ""
    slot_moiStreetCode = ""
    slot_moiLocationCode = ""
    slot_moiLocationDescription = ""
    slot_moiPlaceOfBirth = ""
    slot_moiGenderDescription = ""
    slot_moiGenderCode = ""
    slot_moiNationalityCode = ""
    slot_moiNationalityDescription = ""
    slot_moiFullNameArabic = ""
    slot_moiMotherName = ""
    slot_moiFamilyBookNumber = ""
    slot_moiDateOfBirth = ""
    slot_moiMaritalDescription = ""
    slot_moiMaritalCode = ""
    slot_moiPassportNumber = ""
    slot_passport_issueDate = ""
    slot_passport_expiryDate = ""
    slot_passport_issuingCountry = ""
    slot_review_addressType = "CURRES"
    slot_isIdentitySuccess = "Y"
    if slot_customer_type_core == "etb":
        # slot_eid_expiryDate = slot_NationIdExpiryDate
        slot_passport_expiryDate = slot_etb_Passport_ExpireDate
        slot_passport_issueDate = slot_etb_Passport_IssueDate
        slot_passport_issuingCountry = slot_etb_Passport_Issuer
        slot_moiBuildingName = slot_etb_buildingName
        slot_moiCityDescription = slot_etb_cityDescription
        slot_moiStreetDescription = slot_etb_streetDescription
        slot_moiDateOfBirth = slot_DateOfBirth
        slot_moiPassportNumber = slot_PassportNumber
        
        if slot_etb_buildingName:
            pass
        else:
            slot_moiBuildingName = slot_etb_cityDescription + slot_etb_streetDescription
    if slot_facematch_review == "Success":
        slot_eid_details = get_element_from_dict(slot_efr_data, "emiratesId")
        slot_eid_issueDate = get_element_from_dict(slot_eid_details, "moiDateOfIssuance")
        slot_eid_issueDate = datetime.strptime(slot_eid_issueDate, "%Y-%m-%d").strftime("%d-%b-%Y").upper()
        slot_eid_expiryDate = get_element_from_dict(slot_eid_details, "moiExpiryDate")
        slot_eid_expiryDate = datetime.strptime(slot_eid_expiryDate, "%Y-%m-%d").strftime("%d-%b-%Y").upper()
        
        slot_moiFullNameArabic = get_element_from_dict(slot_efr_data, "moiFullNameArabic")
        if slot_customer_type_core == "etb":
            # slot_ntb_employerCode = get_element_from_dict(slot_efr_data, "moiSponsorCode")
            slot_ntb_employerName = get_element_from_dict(slot_efr_data, "moiSponsorName")
            slot_moiNationalityCode = slot_country
            slot_user_nationality = slot_country
        else:
            slot_eid_details = get_element_from_dict(slot_efr_data, "emiratesId")
            # slot_eid_issueDate = get_element_from_dict(slot_eid_details, "moiDateOfIssuance") #.replace("-", "")
            # slot_eid_expiryDate = get_element_from_dict(slot_eid_details, "moiExpiryDate")
            # slot_eid_expiryDate = datetime.strptime(slot_eid_expiryDate, "%Y-%m-%d").strftime("%d-%b-%Y").upper()
            slot_ntb_fullName = get_element_from_dict(slot_efr_data, "moiFullName")
            slot_efr_firstNameEnglish = get_element_from_dict(slot_efr_data, "moiFirstNameEnglish")
            slot_efr_lastNameEnglish = get_element_from_dict(slot_efr_data, "moiLastNameEnglish")
            slot_efr_firstNameArabic = get_element_from_dict(slot_efr_data, "moiFirstNameArabic")
            slot_efr_lastNameArabic = get_element_from_dict(slot_efr_data, "moiLastNameArabic")
            # slot_ntb_employerCode = get_element_from_dict(slot_efr_data, "moiSponsorCode")
            slot_ntb_employerName = get_element_from_dict(slot_efr_data, "moiSponsorName")
            slot_moiAreaDescription = get_element_from_dict(slot_efr_data, "areaDescription")
            slot_moiAreaCode = get_element_from_dict(slot_efr_data, "moiAreaCode")
            slot_moiPOBOX = get_element_from_dict(slot_efr_data, "moiPOBOX")
            slot_moiBuildingName = get_element_from_dict(slot_efr_data, "moiBuildingName")
            slot_moiPhoneNumberHome = get_element_from_dict(slot_efr_data, "moiPhoneNumberHome")
            slot_moiCityCode = get_element_from_dict(slot_efr_data, "moiCityCode")
            slot_moiCityDescription = get_element_from_dict(slot_efr_data, "cityDescription")
            slot_moiStreetDescription = get_element_from_dict(slot_efr_data, "streetDescription")
            slot_moiStreetCode = get_element_from_dict(slot_efr_data, "moiStreetCode")
            slot_moiLocationCode = get_element_from_dict(slot_efr_data, "moiLocationCode")
            slot_moiLocationDescription = get_element_from_dict(slot_efr_data, "locationCodeDescription")
            slot_moiPlaceOfBirth = get_element_from_dict(slot_efr_data, "moiPlaceOfBirth")
            slot_moiGenderDescription = get_element_from_dict(slot_efr_data, "genderDescription")
            slot_moiGenderCode = get_element_from_dict(slot_efr_data, "moiGenderCode")
            slot_moiNationalityCode = get_element_from_dict(slot_efr_data, "moiNationalityCode")
            slot_moiNationalityCode = get_core_country_code(slot_moiNationalityCode.upper()) # getting core country id from efr country id
            slot_moiNationalityDescription = get_element_from_dict(slot_efr_data, "nationalityDescription")
            slot_moiMotherName = get_element_from_dict(slot_efr_data, "moiMotherName")
            slot_moiFamilyBookNumber = get_element_from_dict(slot_efr_data, "moiFamilyBookNumber")
            slot_moiDateOfBirth = get_element_from_dict(slot_efr_data, "moiDateOfBirth").replace("-", "")
            slot_moiMaritalDescription = get_element_from_dict(slot_efr_data, "maritalStatusDescription")
            slot_moiMaritalCode = get_element_from_dict(slot_efr_data, "moiMaritalCode")
            passport_details = get_element_from_dict(slot_efr_data, "passport")
            slot_moiPassportNumber = get_element_from_dict(passport_details, "moiPassportNumber")
            slot_passport_issueDate = get_element_from_dict(passport_details, "moiDateOfIssuance").replace("-", "")
            slot_passport_expiryDate = get_element_from_dict(passport_details, "moiExpiryDate")
            slot_passport_expiryDate = datetime.strptime(slot_passport_expiryDate, "%Y-%m-%d").strftime("%Y%m%d")
            slot_passport_issuingCountry = get_element_from_dict(passport_details, "moiIssuingState")
            
        slot_moiNationalityCode = get_country_details_from_dict("code", slot_moiNationalityCode, "country_id")
        
    else:
        slot_eid_expiryDate = datetime.strptime(slot_efr_eid_expiry, "%Y%m%d").strftime("%d-%b-%Y").upper()
        slot_moiNationalityCode = slot_efr_nationality
        slot_moiNationalityDescription = slot_efr_country
        slot_moiPassportNumber = slot_efr_passport_number
        slot_passport_expiryDate = slot_efr_passport_expiry # datetime.strptime(slot_efr_passport_expiry, "%Y%m%d")
        slot_ntb_employerName = slot_efr_employer_name
        slot_ntb_fullName = slot_efr_passport_name
        slot_moiBuildingName = slot_efr_passport_name
        
        
    slot_user_moi_nationality = slot_moiNationalityCode
