def run():
    global slot_fetch_app_response
    global slot_abort
    global slot_application_status
    global slot_Bypass_fetch_application
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_abort
    global slot_txn_log_to_producer
    global slot_application_status
    global slot_fetch_app_response
    global slot_application_status
    global slot_txn_log_to_producer
    global slot_abort
    global slot_application_status
    global slot_application_status
    global slot_txn_log_to_producer
    global slot_application_status
    global slot_application_status
    global slot_txn_log_to_producer
    global slot_application_status
    global slot_application_status
    global slot_txn_log_to_producer
    global slot_application_status
    global slot_application_status
    global slot_application_status
    global slot_txn_log_to_producer
    global slot_application_status
    global slot_txn_log_to_producer
    if slot_Bypass_fetch_application != "no":
      slot_fetch_app_response = {
                  "MessageResponseHeader" : {
                    "ServiceRequestorId" : None,
                    "RequestID" : "DPA1730201329105"
                  },
                  "Data" : {
                    "customerInformation" : {
                      "customerId" : "9599819",
                      "customerSegment" : "509",
                      "individual" : {
                        "name" : {
                          "fullName" : "Arun Kumar"
                        },
                        "employments" : {
                          "placeOfWork" : "1",
                          "salaryInformation" : {
                            "marginMoney" : "10000",
                            "income" : "50000"
                          }
                        },
                        "identities" : {
                          "identityInformation" : {
                            "identityType" : "NATIONALID",
                            "identityNumber" : "784198249653688"
                          }
                        }
                      },
                      "contact" : {
                        "contactInformation" : [ {
                          "contactType" : "EMAIL",
                          "isContactEnabled" : None,
                          "primaryContactValue" : "Pravin.jeno-uat@dibuat.ae"
                        }, {
                          "contactType" : "MOBILE",
                          "isContactEnabled" : None,
                          "primaryContactValue" : "0507704377"
                        } ]
                      },
                      "personal" : {
                        "nationality" : {
                          "nationalityCode" : {
                            "moiNationalityCode" : "1"
                          }
                        },
                        "maritalStatus" : {
                          "maritalStatusDescription" : [ None ]
                        },
                        "familiesDetails" : {
                          "noofChildren" : None,
                          "childInSchool" : "1",
                          "noOfdependencies" : "2",
                          "demosticWorkersEmployed" : "0",
                          "totalWages" : "1200"
                        },
                        "propertyDetails" : {
                          "accommodation" : "Owned",
                          "accommodationType" : None,
                          "noOfProperties" : "1",
                          "mothlyPayment" : None,
                          "maintenance" : "0",
                          "averageExpenses" : "414",
                          "extendedFamilyMaintenance" : "0"
                        }
                      }
                    },
                    "CustomerAffordabilityDetails" : {
                      "MonthlyFoodExpenses" : "991",
                      "TravelExpenses" : "792",
                      "InsuranceTakafulExpenses" : "446",
                      "UtilityInternetMobileCosts" : "645",
                      "OthersExpectedExpenses" : "1882",
                      "HousingRentExpenses" : "0",
                      "PropertyTaxes" : "0",
                      "WagesPaidDomesticWorkers" : "1200",
                      "AverageEducationExpenses" : "600",
                      "CostMaintenanceServices" : "0"
                    },
                    "accountInformation" : {
                      "accountNumber" : "005580010423701"
                    },
                    "financeInformation" : {
                      "financeApplicationId" : "41875454",
                      "templateId" : "REFERRAL",
                      "Stage" : "PDOC",
                      "StageStatus" : "Started",
                      "financeAmount" : "5000",
                      "processingFee" : "520",
                      "dpPaymentMode": "CS",
                      "feePaymentMode": "AC",
                      "product" : {
                        "productCode" : "AUTO",
                        "F1ProductCode" : "AUTO",
                        "schemeType" : "930"
                      },
                      "profits" : {
                        "profitRate" : "4.5"
                      },
                      "installment" : {
                        "installmentFreq" : "Monthly",
                        "installmentAmount" : "11250.69",
                        "firstInstallmentAmount" : "11250.39",
                        "StartDate" : "29/11/2024",
                        "maturityDate" : "29/10/2029",
                        "finalEMIAmount" : "11250.39",
                        "profitAmount" : "75041.1"
                      },
                      "assetInformation" : {
                        "salePrice" : "1075041.1",
                        "costPrice" : "1000000",
                        "DealerName" : "AL FUTAIM MOTORS",
                        "CarMake" : "ALFA ROMEO",
                        "CarModel" : "ALFA 147",
                        "CarYear" : "2023"
                      },
                      "tenor" : {
                        "tenorInMonths" : "60"
                      }
                    },
                    "stage" : "FEES_CHARGES_COLL",
                    "transactionType" : "AUTO",
                    "documentList": "735"
                  },
                  "APIStatus" : {
                    "statusCode" : "000",
                    "statusMessage" : "Success",
                    "appStatusDetails" : [ {
                      "appStatusCode" : "000",
                      "appStatusMessage" : "Success"
                    } ]
                  }
                }
    # print(f"slot_fetch_app_response ---> {slot_fetch_app_response}")
    slot_fetch_app_response = replace_nulls(slot_fetch_app_response)
    api_status = get_element_from_dict(slot_fetch_app_response, "APIStatus")
    statusCode = get_element_from_dict(api_status, "statusCode")
    slot_abort = "no"
    slot_application_status = ""
    if statusCode == "000":
        statusMessage = get_element_from_dict(api_status, "statusMessage").lower()
        if "no record" in statusMessage:
            slot_application_status = "pre_approval"
        elif statusMessage == "success":
            financeInformation = get_element_from_dict(slot_fetch_app_response, "financeInformation")
            stage = get_element_from_dict(financeInformation, "Stage")
            stage_status = get_element_from_dict(financeInformation, "StageStatus").lower()
            print(stage, stage_status)
            if stage == "DDE":
                if stage_status == "started":
                    slot_application_status = "docs_upload"
                elif stage_status == "inprogress":
                    slot_application_status = "inprogress"
                    slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "Application In Progress - DDE Stage")
    
            elif stage == "PDOC":
                if stage_status == "started":
                    slot_application_status = "application"
                elif stage_status == "inprogress":
                    slot_application_status = "inprogress"
                    slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "Application In Progress - PDOC Stage")
    
    
            elif stage == "FEES_CHARGES_COLL":
                if stage_status == "started":
                    slot_application_status = "margin_money"
                elif stage_status == "inprogress":
                    slot_application_status = "payment_initiated"
                    # slot_txn_log_to_producer = log_stage(channel_id,"Final Response","Goal Not Completed", "Application In Progress - RAO Stage")
            elif stage == "RAO":
                slot_application_status = "inprogress"
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "Application In Progress - RAO Stage")
    
            elif stage == "DDS2":
                if stage_status == "started":
                    slot_application_status = "contract"
                elif stage_status == "inprogress":
                    slot_application_status = "inprogress"
                    slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "Application In Progress - DDS2 Stage")
    
            elif stage == "COMPLETED":
                slot_application_status = "completed" # get message from PO
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted", "Contract Completed Previously")
    
    
            if slot_application_status == "":
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Fetch Application API Invalid Stage & Stage Status - {stage + ', ' + stage_status}")
                slot_abort = "yes"
    else:
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted",f"Fetch Application API Invalid Status Code - {statusCode}")
    
    
    # print(f"slot_application_status --> {slot_application_status}")
