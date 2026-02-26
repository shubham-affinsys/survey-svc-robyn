from rest_framework import serializers


class RiskParametersSerializer(serializers.Serializer):
    """
    The purpose of this serializer is to validate the Risk payload input.
    """
    method_of_customer_acquisition = serializers.CharField(required=True)
    purpose_of_account_opening = serializers.CharField(required=True)
    country_risk = serializers.CharField(required=True)
    residential_status = serializers.CharField(required=True)
    country_of_residence = serializers.CharField(required=True)
    nature_of_business = serializers.CharField(required=True)
    preferred_transaction_mode = serializers.CharField(required=True)
    monthly_average_turnover = serializers.CharField(required=True)
    pep = serializers.CharField(required=True)
    adverse_media = serializers.CharField(required=True)
    screening_status = serializers.CharField(required=True)
    # share_holding = serializers.CharField(required=True)
    internal_reference = serializers.CharField(required=True)

    def validate(self, value):
        method_of_customer_acquisition = value['method_of_customer_acquisition']
        purpose_of_account_opening = value['purpose_of_account_opening']
        country_risk = value['country_risk']
        residential_status = value['residential_status']
        country_of_residence = value['country_of_residence']
        nature_of_business = value['nature_of_business']
        preferred_transaction_mode = value['preferred_transaction_mode']
        monthly_average_turnover = value['monthly_average_turnover']
        pep = value['pep']
        adverse_media = value['adverse_media']
        screening_status = value['screening_status']
        # share_holding = value['share_holding']
        internal_reference = value['internal_reference']

        if method_of_customer_acquisition is None:
            raise serializers.ValidationError("Invalid method of customer acquisition", code='invalid_method_of_customer_acquisition')
        if purpose_of_account_opening is None:
            raise serializers.ValidationError("Invalid purpose of account opening", code='invalid_purpose_of_account_opening')
        if country_risk is None:
            raise serializers.ValidationError("Invalid country risk", code='invalid_country_risk')
        if residential_status is None:
            raise serializers.ValidationError("Invalid residential status", code='invalid_residential_status')
        if country_risk == 'KE' and country_of_residence is None:
            raise serializers.ValidationError("Country of Residence can't be None if applicant is kenyan diaspora", code='invalid_country_of_residence')
        if nature_of_business is None:
            raise serializers.ValidationError("Invalid nature of business", code='invalid_nature_of_business')
        if preferred_transaction_mode is None:
            raise serializers.ValidationError("Invalid preferred transaction mode", code='invalid_preferred_transaction_mode')
        if monthly_average_turnover is None:
            raise serializers.ValidationError("Invalid monthly average turnover", code='invalid_monthly_average_turnover')
        if pep is None:
            raise serializers.ValidationError("Invalid pep", code='invalid_pep')
        if adverse_media is None:
            raise serializers.ValidationError("Invalid adverse media", code='invalid_adverse_media')
        if screening_status is None:
            raise serializers.ValidationError("Invalid screening status", code='invalid_screening_status')
        # if share_holding is None:
        #     raise serializers.ValidationError("Invalid share holding", code='invalid_share_holding')
        if internal_reference is None:
            raise serializers.ValidationError("Invalid internal reference", code='invalid_internal_reference')
        return value