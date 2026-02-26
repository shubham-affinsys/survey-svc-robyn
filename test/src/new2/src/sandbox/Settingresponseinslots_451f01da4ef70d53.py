def run():
    global slot_efr_data
    global slot_Bypass_efr_in_froms
    global slot_facematch_done
    global slot_efr_data
    global slot_efr_data
    global slot_facematch_done
    global slot_efr_data
    if slot_Bypass_efr_in_froms == "yes":
        slot_facematch_done = "yes"
        slot_efr_data = {}
        
        if slot_facematch_done == "yes":
            slot_efr_data ={
                  "UserInformation": {
                    "cif": "0104237",
                    "eidaNumber": 784198249653688,
                    "mobileNumber": 971527634242
                  },
                  "addresses": {
                    "addressType": "LOCAL",
                    "area": {
                      "areaCode": {
                        "moiAreaCode": 550
                      },
                      "areaDescription": None
                    },
                    "buildingName": {
                      "moiBuildingName": "Business Village"
                    },
                    "city": {
                      "cityCode": {
                        "moiCityCode": 1
                      },
                      "cityDescription": None
                    },
                    "email": {
                      "moiEmail": "chandramouli.reddy@dib.in"
                    },
                    "location": {
                      "locationCode": {
                        "moiLocationCode": 3
                      },
                      "locationCodeDescription": None
                    },
                    "phoneNumberHome": {
                      "moiPhoneNumberHome": "02-123-4567"
                    },
                    "phoneNumberMobile": {
                      "moiPhoneNumberMobile": "052-763-4242"
                    },
                    "poBOX": {
                      "moiPOBOX": 22334455
                    },
                    "street": {
                      "streetCode": {
                        "moiStreetCode": 24569
                      },
                      "streetDescription": None
                    }
                  },
                  "correlationID": "af9ed380-93fe-43af-8bda-26668f5fb4a8",
                  "formDetail": {
                    "formType": "EFR_Update_DPA"
                  },
                  "formResult": {
                    "formErrorCode": 0,
                    "formErrorDescription": "Face Matched",
                    "formResultData": {
                      "element": {
                        "fieldName": None,
                        "fieldValue": None
                      }
                    },
                    "formStatus": "Success"
                  },
                  "identityDocuments": {
                    "emiratesId": {
                      "cardCode": {
                        "moiCardtCode": "IL"
                      },
                      "cardIdNumber": {
                        "moiCardIdNumber": 123531234
                      },
                      "dateOfIssuance": {
                        "moiDateOfIssuance": "2022-08-29"
                      },
                      "expiryDate": {
                        "moiExpiryDate": "2025-08-28"
                      },
                      "idRegistrantNumber": {
                        "moiIdRegistrantNumber": 784198249653688
                      }
                    },
                    "passport": {
                      "dateOfIssuance": {
                        "moiDateOfIssuance": "2016-12-15"
                      },
                      "expiryDate": {
                        "moiExpiryDate": "2026-12-14"
                      },
                      "issuingState": {
                        "moiIssuingState": "IND"
                      },
                      "passportNumber": {
                        "moiPassportNumber": "P5898672"
                      },
                      "passportType": {
                        "moiPassportType": 2
                      }
                    },
                    "visa": {
                      "dateOfIssuance": {
                        "moiDateOfIssuance": "2022-08-29T00:00:00"
                      },
                      "expiryDate": {
                        "moiExpiryDate": "2025-08-28T00:00:00"
                      },
                      "issuingState": {
                        "moiIssuingState": "ARE"
                      },
                      "visaCode": {
                        "moiVisaCode": 2
                      },
                      "visaNumber": {
                        "moiVisaNumber": "201/2022/2/869829"
                      },
                      "visaTypeDescription": None
                    }
                  },
                  "personal": {
                    "dateOfBirth": {
                      "moiDateOfBirth": "1982-07-20"
                    },
                    "familyBookNumber": {
                      "moiFamilyBookNumber": 1234579
                    },
                    "fullName": {
                      "moiFullName": "Chandramouliswara Reddy"
                    },
                    "fullNameArabic": {
                      "moiFullNameArabic": None
                    },
                    "gender": {
                      "genderCode": {
                        "moiGenderCode": 1
                      },
                      "genderDescription": None
                    },
                    "maritalStatus": {
                      "maritalStatusCode": {
                        "moiMaritalCode": 2
                      },
                      "maritalStatusDescription": None
                    },
                    "motherName": {
                      "moiMotherName": "Dummy Name"
                    },
                    "nationality": {
                      "nationalityCode": {
                        "moiNationalityCode": "IND"
                      },
                      "nationalityDescription": None
                    },
                    "placeOfBirth": {
                      "moiPlaceOfBirth": "INDIA"
                    }
                  },
                  "qualifications": {
                    "occupation": {
                      "occupationCode": {
                        "moiOccupationCode": 1118
                      },
                      "qualificationDescription": None
                    },
                    "qualification": {
                      "qualificationCode": {
                        "moiQualificationCode": 6
                      },
                      "qualificationDescription": None
                    }
                  },
                  "sponsor": {
                    "sponsorCode": {
                      "moiSponsorCode": 19
                    },
                    "sponsorCodeDescription": None,
                    "sponsorName": {
                      "moiSponsorName": "Abu Dhabi Ports"
                    },
                    "sponsorNationality": {
                      "moiSponsorNationality": "IND"
                    },
                    "sponsorNumber": {
                      "moiSponsorNumber": 2345667
                    },
                    "sponsorRegistrantNumber": {
                      "moiSponsorRegistrantNumber": "784198249653688"
                    }
                  }
            }
            
            
            
    slot_efr_data = replace_nulls((slot_efr_data))
