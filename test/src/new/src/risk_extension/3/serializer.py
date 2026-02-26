from rest_framework import serializers
from .constant_variables import CustomerType, Reason
from .risk_score_mapping import INDUSTRY_RISK_STATUS, COUNTRY_RISK_MAPPING, PRODUCT_USAGE, \
    CUSTOMER_TYPE, DELIVERY_CHANNEL, AUTO_RISK_LEVEL
from .risk_score_mapping import ALLOWED_VALUES, ALLOWED_HOST_COUNTRIES
from .utils import remove_items, check_for_duplicates


# class InputValidatorSerializer(serializers.Serializer):
#     """
#     The purpose of this serializer is to validate the input.
#     """
#     # Section 1
#     host_country = serializers.ChoiceField(ALLOWED_HOST_COUNTRIES, required=True)
#     dual_nationality = serializers.ChoiceField(ALLOWED_VALUES, required=True)
#     nationality_1 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True)
#     nationality_2 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), allow_blank=True, required=False)
#     country_of_residence = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True)
#     mailing_address_country = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True)
#     # Section 2
#     occupation_type = serializers.ChoiceField(list(CUSTOMER_TYPE.keys()), required=True)
#     designation_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
#     position_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
#     official_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
#     nature_of_business = serializers.ChoiceField(list(INDUSTRY_RISK_STATUS.keys()), required=True, allow_blank=True)
#     # Section 3
#     product_usage = serializers.ChoiceField(list(PRODUCT_USAGE.keys()), required=True)
#     international_payment_status = serializers.ChoiceField(ALLOWED_VALUES, required=True)
#     # section 4
#     country_1 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
#     country_2 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
#     country_3 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
#     country_4 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
#     country_5 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
#     country_6 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
#     country_7 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
#     country_8 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
#     # Section 5
#     delivery_channel = serializers.ChoiceField(list(DELIVERY_CHANNEL), required=True)
#     # Section 6
#     mandatory_high_risk = serializers.ChoiceField(AUTO_RISK_LEVEL, required=True)
#     assessment_of_political_exposure = serializers.ChoiceField(ALLOWED_VALUES, required=True)
#     political_exposure_status = serializers.ChoiceField(ALLOWED_VALUES, required=True)
#     override_pep_1_value = serializers.ChoiceField(ALLOWED_VALUES, required=True)
#     override_pep_2_value = serializers.ChoiceField(ALLOWED_VALUES, required=True)
#
#     def validate(self, value):
#         dual_nationality = value['dual_nationality']
#         nationality_1 = value['nationality_1']
#         nationality_2 = value['nationality_2']
#         occupation_type = value['occupation_type']
#         designation_status = value['designation_status']
#         position_status = value['position_status']
#         official_status = value['official_status']
#         international_payment_status = value['international_payment_status']
#         country_1 = value['country_1']
#         country_2 = value['country_2']
#         country_3 = value['country_3']
#         country_4 = value['country_4']
#         country_5 = value['country_5']
#         country_6 = value['country_6']
#         country_7 = value['country_7']
#         country_8 = value['country_8']
#         list_of_countries = [country_1, country_2, country_3, country_4, country_5, country_6, country_7, country_8]
#         country_list_modified = remove_items(list_of_countries, '')
#         country_list_status = check_for_duplicates(country_list_modified)
#         nature_of_business = value['nature_of_business']
#         salaried = [CustomerType.SALARIED, CustomerType.SALARIED_ON_CONTRACT,
#                     CustomerType.SALARIED_KEY_POST_IN_A_HIGH_RISK_INDUSTRY]
#
#         if dual_nationality == Reason.NO and nationality_1 not in COUNTRY_RISK_MAPPING.keys():
#             raise serializers.ValidationError("Invalid Nationality 1", code='invalid_nationality_1')
#         # if dual_nationality == Reason.NO and nationality_2 != '':
#         #     raise serializers.ValidationError("Invalid Nationality 2", code='invalid_nationality_2')
#         if dual_nationality == Reason.YES and nationality_1 not in COUNTRY_RISK_MAPPING.keys():
#             raise serializers.ValidationError("Invalid Nationality 1", code='invalid_nationality_1')
#         if dual_nationality == Reason.YES and nationality_2 not in COUNTRY_RISK_MAPPING.keys():
#             raise serializers.ValidationError("Invalid Nationality 2", code='invalid_nationality_2')
#         if nationality_1 == nationality_2:
#             raise serializers.ValidationError("Both Nationalities cannot be same ", code='invalid_nationalities')
#
#         if occupation_type in salaried:
#             if designation_status == '' or position_status == '' or official_status == '' or nature_of_business == '':
#                 raise serializers.ValidationError("Incomplete Occupation Details", code='incomplete_details')
#         # elif occupation_type not in salaried:
#         #     if designation_status != '' or position_status != '' or official_status != '':
#         #         raise serializers.ValidationError("Invalid Occupation Details", code='incomplete_details')
#
#         if international_payment_status == Reason.YES and max(list_of_countries) == '':
#             raise serializers.ValidationError("Invalid expected transaction country", code='incomplete_details')
#
#         if country_list_status:
#             raise serializers.ValidationError("Duplicates not allowed in expected transaction countries",
#                                               code='incomplete_details')
#
#         return value
#
#
class InputValidatorAutofillSerializer(serializers.Serializer):
    """
    The purpose of this serializer is to validate the input.
    """
    # Section 2
    occupation_type = serializers.ChoiceField(list(CUSTOMER_TYPE.keys()), required=True)
    designation_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
    position_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
    official_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
    nature_of_business = serializers.ChoiceField(list(INDUSTRY_RISK_STATUS.keys()), required=True, allow_blank=True)
    world_check_output = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
    google_check_output = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)


class InputValidatorNoOverrideSerializer(serializers.Serializer):
    """
    The purpose of this serializer is to validate the input.
    """
    # Section 1
    host_country = serializers.ChoiceField(ALLOWED_HOST_COUNTRIES, required=True)
    dual_nationality = serializers.ChoiceField(ALLOWED_VALUES, required=True)
    nationality_1 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True)
    nationality_2 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), allow_blank=True, required=False)
    country_of_residence = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True)
    mailing_address_country = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True)
    # Section 2
    occupation_type = serializers.ChoiceField(list(CUSTOMER_TYPE.keys()), required=True)
    designation_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
    position_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
    official_status = serializers.ChoiceField(ALLOWED_VALUES, required=True, allow_blank=True)
    nature_of_business = serializers.ChoiceField(list(INDUSTRY_RISK_STATUS.keys()), required=True, allow_blank=True)
    # Section 3
    product_usage = serializers.ChoiceField(list(PRODUCT_USAGE.keys()), required=True)
    international_payment_status = serializers.ChoiceField(ALLOWED_VALUES, required=True)
    # section 4
    country_1 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)
    country_2 = serializers.ChoiceField(list(COUNTRY_RISK_MAPPING.keys()), required=True, allow_blank=True)

    # Section 5
    delivery_channel = serializers.ChoiceField(list(DELIVERY_CHANNEL), required=True)
    # Section 6
    mandatory_high_risk = serializers.ChoiceField(AUTO_RISK_LEVEL, required=True)
    political_exposure_status = serializers.ChoiceField(ALLOWED_VALUES, required=True)

    def validate(self, value):
        dual_nationality = value['dual_nationality']
        nationality_1 = value['nationality_1']
        nationality_2 = value['nationality_2']
        occupation_type = value['occupation_type']
        designation_status = value['designation_status']
        position_status = value['position_status']
        official_status = value['official_status']
        international_payment_status = value['international_payment_status']
        country_1 = value['country_1']
        country_2 = value['country_2']
        list_of_countries = [country_1, country_2]
        country_list_modified = remove_items(list_of_countries, '')
        country_list_status = check_for_duplicates(country_list_modified)
        nature_of_business = value['nature_of_business']
        salaried = [CustomerType.SALARIED, CustomerType.SALARIED_ON_CONTRACT,
                    CustomerType.SALARIED_KEY_POST_IN_A_HIGH_RISK_INDUSTRY]

        if dual_nationality == Reason.NO and nationality_1 not in COUNTRY_RISK_MAPPING.keys():
            raise serializers.ValidationError("Invalid Nationality 1", code='invalid_nationality_1')
        # if dual_nationality == Reason.NO and nationality_2 != '':
        #     raise serializers.ValidationError("Invalid Nationality 2", code='invalid_nationality_2')
        if dual_nationality == Reason.YES and nationality_1 not in COUNTRY_RISK_MAPPING.keys():
            raise serializers.ValidationError("Invalid Nationality 1", code='invalid_nationality_1')
        if dual_nationality == Reason.YES and nationality_2 not in COUNTRY_RISK_MAPPING.keys():
            raise serializers.ValidationError("Invalid Nationality 2", code='invalid_nationality_2')
        if nationality_1 == nationality_2:
            raise serializers.ValidationError("Both Nationalities cannot be same ", code='invalid_nationalities')

        if occupation_type in salaried:
            if designation_status == '' or position_status == '' or official_status == '' or nature_of_business == '':
                raise serializers.ValidationError("Incomplete Occupation Details", code='incomplete_occupation_details')
        # elif occupation_type not in salaried:
        #     if designation_status != '' or position_status != '' or official_status != '':
        #         raise serializers.ValidationError("Invalid Occupation Details", code='incomplete_details')

        if international_payment_status == Reason.YES and max(list_of_countries) == '':
            raise serializers.ValidationError("Invalid expected transaction country", code='incomplete_country_details')

        if country_list_status:
            raise serializers.ValidationError("Duplicates not allowed in expected transaction countries",
                                              code='incomplete_details')

        return value
