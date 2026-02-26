def fetch_pep_adverseMedia_screeningStatus(details):
    clarify_response={
        "pep":False,
        "adverseMedia":False,
        "screeningStatus":False
    }

    matchedRecords=details.get("matchedRecords")
    
    for record in matchedRecords:
        if record.get("listName")=="WC_PEP":
            fields=record.get("fields")
            name_pep_flag=False
            nationality_pep_flag=False
            for field in fields:
                if field.get("name")=="name" and field.get("score")==1:
                    name_pep_flag=True
                elif field.get("name")=="nationality" and field.get("score")==1:
                    nationality_pep_flag=True
            if name_pep_flag and nationality_pep_flag:
                clarify_response["pep"]=True

        elif record.get("listName")=="WC_AMC":
            fields=record.get("fields")
            name_am_flag=False
            nationality_am_flag=False
            for field in fields:
                if field.get("name")=="name" and field.get("score")==1:
                    name_am_flag=True
                elif field.get("name")=="nationality" and field.get("score")==1:
                    name_am_flag=True
            if name_am_flag and name_am_flag:
                clarify_response["adverseMedia"]=True

        else:
            fields=record.get("fields")
            name_ss_flag=False
            nationality_ss_flag=False
            for field in fields:
                if field.get("name")=="name" and field.get("score")==1:
                    name_ss_flag=True
                elif field.get("name")=="nationality" and field.get("score")==1:
                    nationality_ss_flag=True
            if name_ss_flag and nationality_ss_flag:
                clarify_response["screeningStatus"]=True

    return clarify_response
