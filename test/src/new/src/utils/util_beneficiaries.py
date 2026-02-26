class BeneficiaryManager:
    def addBeneficiary(self, beneficiaries: dict, account_number: str, name: str, nick_name: str, phone_number: str, ifsc_code: str) -> tuple[dict, str]:
    
        if account_number in beneficiaries:
            return beneficiaries, "already exist"
        else: 
            beneficiaries[account_number] = {
                                                    "beneficiaryName": name,
                                                    "beneficiaryNickName": nick_name,
                                                    "beneficiaryPhoneNumber": phone_number,
                                                    "beneficiaryIFSCCode": ifsc_code
                                                }
            return beneficiaries, "success"
        
        return beneficiaries, "fail"
        
    def editBeneficiary(self, beneficiaries: dict, account_number: str, name: str, nick_name: str, phone_number: str, ifsc_code: str) -> tuple[dict, str]:
        if account_number in beneficiaries:
            beneficiaries[account_number] = {
                                                    "beneficiaryName": name,
                                                    "beneficiaryNickName": nick_name,
                                                    "beneficiaryPhoneNumber": phone_number,
                                                    "beneficiaryIFSCCode": ifsc_code
                                                }
            return beneficiaries, "success"
        else:
            return beneficiaries, "not found"
        
        return beneficiaries, "fail"

    def removeBeneficiary(self, beneficiaries: dict, account_number: str) -> tuple[dict, str]:
        if account_number in beneficiaries:
            del beneficiaries[account_number]
            return beneficiaries, "success"
        else:
            return  beneficiaries, "not found"
        
        if len(beneficiaries) == 0:
            beneficiaries = {"status" : "empty"}
        
        return beneficiaries, "fail"

    def getBeneficiaries(self, beneficiaries: dict) -> tuple[dict, str]:
        if beneficiaries and len(beneficiaries) > 1:
            beneficiaries["status"] = "not_empty"
            return beneficiaries, "success"
        elif len(beneficiaries) == 1:
            beneficiaries["status"] == "empty"
            return beneficiaries, "empty"
        else:
            return beneficiaries, "none"
        
        return beneficiaries, "fail"

    def getBeneficiary(self, beneficiaries: dict, account_number: str) -> tuple[dict, str]:
        if account_number in beneficiaries:
            return beneficiaries[account_number], "success"
        else:
            return beneficiaries, "not found"
        
        return beneficiaries, "fail"


class ProviderManager:
    def addProvider(self, providers: dict, account_number: str, name: str, nick_name: str, customer_id: str) -> tuple[dict, str]:
    
        if customer_id in providers:
            return providers, "already exist"
        else: 
            providers[customer_id] = {
                                        "providerName": name,
                                        "providerNickName": nick_name,
                                        "providerAccountNumber": account_number
                                    }

            return providers, "success"
        
        return providers, "fail"
        
    def editProvider(self, providers: dict, account_number: str, name: str, nick_name: str, customer_id: str) -> tuple[dict, str]:
        if customer_id in providers:
            providers[customer_id] = {
                                        "providerName": name,
                                        "providerNickName": nick_name,
                                        "providerAccountNumber": account_number
                                    }

            return providers, "success"
        else:
            return providers, "not found"
        
        return providers, "fail"

    def removeProvider(self, providers: dict, customer_id: str) -> tuple[dict, str]:
        if customer_id in providers:
            del providers[customer_id]
            return providers, "success"
        else:
            return  providers, "not found"
        
        if len(providers) == 0:
            providers = {"status" : "empty"}
        
        return providers, "fail"

    def getProviders(self, providers: dict) -> tuple[dict, str]:
        if providers and len(providers) > 1:
            providers["status"] = "not_empty"
            return providers, "success"
        elif len(providers) == 1:
            providers["status"] == "empty"
            return providers, "empty"
        else:
            return providers, "none"
        
        return providers, "fail"

    def getProvider(self, providers: dict, customer_id: str) -> tuple[dict, str]:
        if customer_id in providers:
            return providers[customer_id], "success"
        else:
            return providers, "not found"
        
        return providers, "fail"