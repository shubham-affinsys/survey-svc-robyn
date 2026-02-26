def run():
    global slot_reinput
    global slot_loan_purpose
    global slot_loan_purpose
    purpose_of_finance_codes = {
    	"EDUC": "EDU",
    	"HOMEIMPR": "HI",
    	"FAMILYM": "FAM",
    	"SAVING": "SAV",
    	"MEDICAL": "MED",
    	"WEDDINGR": "WR",
    	"TRAVEL": "TRVL"
    }
    
    if slot_reinput == "no":
        slot_loan_purpose = purpose_of_finance_codes[slot_loan_purpose]
    
