import logging
from rest_framework import serializers, status
from lib.exception_handling import StandardException
from onboarding.helpers.v1.config.publish_to_eventlogger import publish_onboard_event_amqp

logger = logging.getLogger(__name__)

class ValidationMixin:
    def _validate_simple_field(self, value, field_name, required):
        val = value.get("value")
        if required:
            if val is None or val == "":
                raise serializers.ValidationError(f"{field_name} cannot be empty and must be a string")
        return value


    def _validate_dropdown_field(self, value, field_name, required):
        option = value.get("value")

        if not isinstance(option, dict):
            raise serializers.ValidationError(f"Invalid dropdown structure for {field_name}")

        val = option.get("value")
        label = option.get("label")

        if required:
            if val is None or label is None or val == "" or label == "":
                raise serializers.ValidationError(f"{field_name} dropdown cannot be empty")
            if not isinstance(val, str) or not isinstance(label, str):
                raise serializers.ValidationError(f"{field_name} dropdown values must be strings")
        return value

class AdditionalDataSerializer(serializers.Serializer):
    profile_id = serializers.CharField(required=True)
    
class AdditionalKeysSerializer(serializers.Serializer):
    customer_name = serializers.CharField()
    
class CommonDataSerializer(serializers.Serializer):
    loan_amount = serializers.CharField()

class LoanTermsSerializer(serializers.Serializer, ValidationMixin):
    interest_rate = serializers.DictField(required=True)
    drawdown_account = serializers.DictField()
    day_count_convention = serializers.DictField()
    drawdown_account_type = serializers.DictField()
    penalty_interest_rate = serializers.DictField()
    penalty_principal_rate = serializers.DictField()
    is_autorepayments_enabled = serializers.DictField()
    loan_fees_payment_account = serializers.DictField()
    interest_repayment_account = serializers.DictField()
    principal_repayment_account = serializers.DictField()
    is_partial_disbursal_allowed = serializers.DictField()
    loan_fees_payment_account_type = serializers.DictField()
    interest_repayment_account_type = serializers.DictField()
    principal_repayment_account_type = serializers.DictField()
    penalty_interest_repayment_account = serializers.DictField()
    penalty_principal_repayment_account = serializers.DictField()
    is_partial_interest_repayment_allowed = serializers.DictField() 
    is_partial_principal_repayment_allowed = serializers.DictField()
    penalty_interest_repayment_account_type = serializers.DictField()
    penalty_principal_repayment_account_type = serializers.DictField()
    is_partial_penalty_interest_repayment_allowed = serializers.DictField()
    is_partial_penalty_principal_repayment_allowed = serializers.DictField()

    def validate_interest_rate(self, value):
        val = value.get("value")
        if val is None or not str(val).replace(".", "", 1).isdigit():
            raise serializers.ValidationError("Interest rate must be numeric")
        return value

    def validate_drawdown_account(self, value): 
        return self._validate_simple_field(value, "drawdown_account", required=True)
    def validate_day_count_convention(self, value): 
        return self._validate_dropdown_field(value, "day_count_convention", required=True)
    def validate_drawdown_account_type(self, value): 
        return self._validate_simple_field(value, "drawdown_account_type", required=True)
    def validate_penalty_interest_rate(self, value): 
        return self._validate_simple_field(value, "penalty_interest_rate", required=True)
    def validate_penalty_principal_rate(self, value): 
        return self._validate_simple_field(value, "penalty_principal_rate", required=True)
    def validate_is_autorepayments_enabled(self, value): 
        return self._validate_dropdown_field(value, "is_autorepayments_enabled", required=True)
    def validate_loan_fees_payment_account(self, value): 
        return self._validate_simple_field(value, "loan_fees_payment_account", required=True)
    def validate_interest_repayment_account(self, value): 
        return self._validate_simple_field(value, "interest_repayment_account", required=True)
    def validate_principal_repayment_account(self, value): 
        return self._validate_simple_field(value, "principal_repayment_account", required=True)
    def validate_is_partial_disbursal_allowed(self, value): 
        return self._validate_dropdown_field(value, "is_partial_disbursal_allowed", required=True)
    def validate_loan_fees_payment_account_type(self, value): 
        return self._validate_simple_field(value, "loan_fees_payment_account_type", required=True)
    def validate_interest_repayment_account_type(self, value): 
        return self._validate_simple_field(value, "interest_repayment_account_type", required=True)
    def validate_principal_repayment_account_type(self, value): 
        return self._validate_simple_field(value, "principal_repayment_account_type", required=True)
    def validate_penalty_interest_repayment_account(self, value): 
        return self._validate_simple_field(value, "penalty_interest_repayment_account", required=True)
    def validate_penalty_principal_repayment_account(self, value): 
        return self._validate_simple_field(value, "penalty_principal_repayment_account", required=True)
    def validate_penalty_interest_repayment_account_type(self, value): 
        return self._validate_simple_field(value, "penalty_interest_repayment_account_type", required=True)
    def validate_penalty_principal_repayment_account_type(self, value): 
        return self._validate_simple_field(value, "penalty_principal_repayment_account_type", required=True)
    def validate_is_partial_interest_repayment_allowed(self, value): 
        return self._validate_dropdown_field(value, "is_partial_interest_repayment_allowed", required=True)
    def validate_is_partial_principal_repayment_allowed(self, value): 
        return self._validate_dropdown_field(value, "is_partial_principal_repayment_allowed", required=True)
    def validate_is_partial_penalty_interest_repayment_allowed(self, value): 
        return self._validate_dropdown_field(value, "is_partial_penalty_interest_repayment_allowed", required=True)
    def validate_is_partial_penalty_principal_repayment_allowed(self, value): 
        return self._validate_dropdown_field(value, "is_partial_penalty_principal_repayment_allowed", required=True)

class LoanPurposeSerializer(serializers.Serializer, ValidationMixin):
    take_over = serializers.DictField()
    month_expd = serializers.DictField()
    loan_amount = serializers.DictField()
    installment_amt = serializers.DictField()
    construct_complete = serializers.DictField()
    holidayPeriodRadio = serializers.DictField()
    otherBankAccountNos = serializers.DictField()
    otherBankNameBranch = serializers.DictField()
    relativeDirectorRadio = serializers.DictField()
    relativeDirectorDetails = serializers.DictField()
    purposeOfTheLoandropdown = serializers.DictField()
    monthlyRepaymentObligationLabel = serializers.DictField()
    
    def validate_take_over(self, value): 
        return self._validate_simple_field(value, "take_over", required=False)
    def validate_month_expd(self, value): 
        return self._validate_simple_field(value, "month_expd", required=True)
    def validate_loan_amount(self, value):  
        return self._validate_simple_field(value, "loan_amount", required=True)
    def validate_installment_amt(self, value): 
        return self._validate_simple_field(value, "installment_amt", required=True)
    def validate_construct_complete(self, value): 
        return self._validate_simple_field(value, "construct_complete", required=True)
    def validate_holidayPeriodRadio(self, value): 
        return self._validate_simple_field(value, "holidayPeriodRadio", required=True)
    def validate_otherBankAccountNos(self, value): 
        return self._validate_simple_field(value, "otherBankAccountNos", required=True)
    def validate_otherBankNameBranch(self, value): 
        return self._validate_simple_field(value, "otherBankNameBranch", required=True)
    def validate_relativeDirectorRadio(self, value): 
        return self._validate_simple_field(value, "relativeDirectorRadio", required=True)
    def validate_relativeDirectorDetails(self, value):
        return self._validate_simple_field(value, "relativeDirectorDetails", required=False)
    def validate_purposeOfTheLoandropdown(self, value): 
        return self._validate_dropdown_field(value, "purposeOfTheLoandropdown", required=True)
    def validate_monthlyRepaymentObligationLabel(self, value): 
        return self._validate_simple_field(value, "monthlyRepaymentObligationLabel", required=True)


class PersonalInfoSerializer(serializers.Serializer, ValidationMixin):
    branch = serializers.DictField()
    gender = serializers.DictField()
    id_number = serializers.DictField()
    last_name = serializers.DictField()
    first_name = serializers.DictField()
    middle_name = serializers.DictField()
    nationality = serializers.DictField()
    date_of_birth = serializers.DictField()
    family_status = serializers.DictField()
    place_of_birth = serializers.DictField()
    education_level = serializers.DictField()
    primary_id_type = serializers.DictField()
    illiterate_status = serializers.DictField()
    select_salutation = serializers.DictField()
    non_resident_status = serializers.DictField()
    passport_expiry_date = serializers.DictField()
    upload_primary_id_url = serializers.DictField()
    person_with_disability = serializers.DictField()
    passport_country_of_issue = serializers.DictField()

    def validate_branch(self, value): 
        return self._validate_dropdown_field(value, "branch", required=True)
    def validate_gender(self, value): 
        return self._validate_dropdown_field(value, "gender", required=True)
    def validate_id_number(self, value): 
        return self._validate_simple_field(value, "id_number", required=True)
    def validate_last_name(self, value): 
        return self._validate_simple_field(value, "last_name", required=True)
    def validate_first_name(self, value): 
        return self._validate_simple_field(value, "first_name", required=True)
    def validate_middle_name(self, value): 
        return self._validate_simple_field(value, "middle_name", required=False)
    def validate_nationality(self, value): 
        return self._validate_dropdown_field(value, "nationality", required=True)
    def validate_date_of_birth(self, value): 
        return self._validate_simple_field(value, "date_of_birth", required=True)
    def validate_family_status(self, value): 
        return self._validate_dropdown_field(value, "family_status", required=True)
    def validate_place_of_birth(self, value): 
        return self._validate_simple_field(value, "place_of_birth", required=True)
    def validate_education_level(self, value): 
        return self._validate_dropdown_field(value, "education_level", required=True)
    def validate_primary_id_type(self, value): 
        return self._validate_dropdown_field(value, "primary_id_type", required=True)
    def validate_illiterate_status(self, value): 
        return self._validate_simple_field(value, "illiterate_status", required=False)
    def validate_select_salutation(self, value): 
        return self._validate_dropdown_field(value, "select_salutation", required=True)
    def validate_non_resident_status(self, value): 
        return self._validate_dropdown_field(value, "non_resident_status", required=True)
    def validate_passport_expiry_date(self, value): 
        return self._validate_simple_field(value, "passport_expiry_date", required=False)
    def validate_upload_primary_id_url(self, value): 
        return self._validate_simple_field(value, "upload_primary_id_url", required=False)
    def validate_person_with_disability(self, value): 
        return self._validate_dropdown_field(value, "person_with_disability", required=False)
    def validate_passport_country_of_issue(self, value): 
        return self._validate_dropdown_field(value, "passport_country_of_issue", required=True)

class DocumentUploadSerializer(serializers.Serializer, ValidationMixin):
    selfie_upload_url = serializers.DictField()
    primary_id_back_url = serializers.DictField()
    signature_upload_url = serializers.DictField()
    remediation_document_url = serializers.DictField()
    additional_document_upload_url = serializers.DictField() 
    
    def validate_selfie_upload_url(self, value): 
        return self._validate_simple_field(value, "selfie_upload_url", required=True)
    def validate_primary_id_back_url(self, value): 
        return self._validate_simple_field(value, "primary_id_back_url", required=False)
    def validate_signature_upload_url(self, value): 
        return self._validate_simple_field(value, "signature_upload_url", required=False)
    def validate_remediation_document_url(self, value): 
        return self._validate_simple_field(value, "remediation_document_url", required=False)
    def validate_additional_document_upload_url(self, value): 
        return self._validate_simple_field(value, "additional_document_upload_url", required=False)

class AddressSerializer(serializers.Serializer, ValidationMixin):
    nre_address_line_1 = serializers.DictField()
    nre_address_line_2 = serializers.DictField()
    nre_address_line_3 = serializers.DictField()
    postal_address_town = serializers.DictField()
    postal_address_line1 = serializers.DictField()
    postal_address_line2 = serializers.DictField()
    postal_address_line3 = serializers.DictField()
    physical_address_town = serializers.DictField()
    physical_address_line1 = serializers.DictField()
    physical_address_line2 = serializers.DictField()
    physical_address_line3 = serializers.DictField()
    postal_address_postal_code = serializers.DictField()
    physical_address_postal_code = serializers.DictField()
    
    def validate_nre_address_line_1(self, value): 
        return self._validate_simple_field(value, "nre_address_line_1", required=False)
    def validate_nre_address_line_2(self, value): 
        return self._validate_simple_field(value, "nre_address_line_2", required=False)
    def validate_nre_address_line_3(self, value): 
        return self._validate_simple_field(value, "nre_address_line_3", required=False)
    def validate_postal_address_town(self, value): 
        return self._validate_simple_field(value, "postal_address_town", required=True)
    def validate_postal_address_line1(self, value): 
        return self._validate_simple_field(value, "postal_address_line1", required=True)
    def validate_postal_address_line2(self, value): 
        return self._validate_simple_field(value, "postal_address_line2", required=False)
    def validate_postal_address_line3(self, value): 
        return self._validate_simple_field(value, "postal_address_line3", required=False)
    def validate_physical_address_town(self, value): 
        return self._validate_simple_field(value, "physical_address_town", required=False)
    def validate_physical_address_line1(self, value): 
        return self._validate_simple_field(value, "physical_address_line1", required=True)
    def validate_physical_address_line2(self, value): 
        return self._validate_simple_field(value, "physical_address_line2", required=False)
    def validate_physical_address_line3(self, value): 
        return self._validate_simple_field(value, "physical_address_line3", required=False)
    def validate_postal_address_postal_code(self, value): 
        return self._validate_simple_field(value, "postal_address_postal_code", required=True)
    def validate_physical_address_postal_code(self, value): 
        return self._validate_simple_field(value, "physical_address_postal_code", required=False)

class ContactInfoSerializer(serializers.Serializer, ValidationMixin):
    input_email = serializers.DictField()
    phone_primary_number = serializers.DictField()
    
    def validate_input_email(self, value): 
        return self._validate_simple_field(value, "input_email", required=True)

    def validate_phone_primary_number(self, value):
        return self._validate_simple_field(value, "phone_primary_number", required=True)

class HomeLoanDeclarationSerializer(serializers.Serializer, ValidationMixin):
    date = serializers.DictField()
    place = serializers.DictField()
    declaration_check = serializers.DictField()
    applicant_signature = serializers.DictField()
    guarantor_signature = serializers.DictField()
    co_applicant_signature = serializers.DictField()
    
    def validate_date(self, value): 
        return self._validate_simple_field(value, "date", required=False)
    def validate_place(self, value): 
        return self._validate_simple_field(value, "place", required=False)
    def validate_declaration_check(self, value): 
        return self._validate_dropdown_field(value, "declaration_check", required=False)
    def validate_applicant_signature(self, value): 
        return self._validate_simple_field(value, "applicant_signature", required=False)
    def validate_guarantor_signature(self, value): 
        return self._validate_simple_field(value, "guarantor_signature", required=False)
    def validate_co_applicant_signature(self, value): 
        return self._validate_simple_field(value, "co_applicant_signature", required=False)

class CollateralDetailsSerializer(serializers.Serializer, ValidationMixin):
    state = serializers.DictField()
    country = serializers.DictField()
    category = serializers.DictField()
    hair_cut = serializers.DictField()
    zip_code = serializers.DictField()
    description = serializers.DictField()
    address_line_1 = serializers.DictField()
    address_line_2 = serializers.DictField()
    collateral_type = serializers.DictField()
    collateral_value = serializers.DictField()
    collateral_location = serializers.DictField()
    collateral_amount_considered = serializers.DictField()
    collateral_detail_upload_url = serializers.DictField()
    
    def validate_state(self, value): 
        return self._validate_simple_field(value, "state", required=False)
    def validate_country(self, value): 
        return self._validate_simple_field(value, "country", required=False)
    def validate_category(self, value): 
        return self._validate_dropdown_field(value, "category", required=True)
    def validate_hair_cut(self, value): 
        return self._validate_simple_field(value, "hair_cut", required=False)
    def validate_zip_code(self, value): 
        return self._validate_simple_field(value, "zip_code", required=False)
    def validate_description(self, value): 
        return self._validate_simple_field(value, "description", required=False)
    def validate_address_line_1(self, value): 
        return self._validate_simple_field(value, "address_line_1", required=False)
    def validate_address_line_2(self, value): 
        return self._validate_simple_field(value, "address_line_2", required=False)
    def validate_collateral_type(self, value): 
        return self._validate_dropdown_field(value, "collateral_type", required=True)
    def validate_collateral_value(self, value): 
        return self._validate_simple_field(value, "collateral_value", required=False)
    def validate_collateral_location(self, value): 
        return self._validate_simple_field(value, "collateral_location", required=False)
    def validate_collateral_amount_considered(self, value): 
        return self._validate_simple_field(value, "collateral_amount_considered", required=False)
    def validate_collateral_detail_upload_url(self, value): 
        return self._validate_simple_field(value, "collateral_detail_upload_url", required=False) 

class LoanAffordabilitySerializer(serializers.Serializer, ValidationMixin):
    vehicle = serializers.DictField()
    have_loan = serializers.DictField()
    annual_income = serializers.DictField()
    property_rent = serializers.DictField()
    property_type = serializers.DictField()
    property_value = serializers.DictField()
    vehicles_owned = serializers.DictField()
    any_other_assets = serializers.DictField()
    income_frequency = serializers.DictField()
    monthly_expenses = serializers.DictField()
    no_of_dependents = serializers.DictField()
    total_asset_value = serializers.DictField()
    value_of_vehicles = serializers.DictField()
    affordability_score = serializers.DictField()
    type_of_accommodation = serializers.DictField()
    total_existing_emi_amount = serializers.DictField()
    total_existing_loan_amount = serializers.DictField()
    no_of_school_going_children = serializers.DictField()
    
    def validate_vehicle(self, value):
        return self._validate_dropdown_field(value, "vehicle", required=True)
    def validate_have_loan(self, value):
        return self._validate_dropdown_field(value, "have_loan", required=True)
    def validate_annual_income(self, value):    
        return self._validate_simple_field(value, "annual_income", required=True)
    def validate_property_rented(self, value):    
        return self._validate_simple_field(value, "property_rented", required=False)
    def validate_property_type(self, value):    
        return self._validate_dropdown_field(value, "property_type", required=False)
    def validate_property_value(self, value):    
        return self._validate_simple_field(value, "property_value", required=False)
    def validate_vehicles_owned(self, value):    
        return self._validate_simple_field(value, "vehicles_owned", required=False)
    def validate_any_other_assets(self, value):    
        return self._validate_simple_field(value, "any_other_assets", required=True)
    def validate_income_frequency(self, value):    
        return self._validate_dropdown_field(value, "income_frequency", required=False)
    def validate_monthly_expenses(self, value):    
        return self._validate_simple_field(value, "monthly_expenses", required=True)
    def validate_no_of_dependents(self, value):    
        return self._validate_simple_field(value, "no_of_dependents", required=True)
    def validate_total_asset_value(self, value):    
        return self._validate_simple_field(value, "total_asset_value", required=True)
    def validate_value_of_vehicles(self, value):    
        return self._validate_simple_field(value, "value_of_vehicles", required=False)
    def validate_affordability_score(self, value):    
        return self._validate_simple_field(value, "affordability_score", required=False)
    def validate_type_of_accommodation(self, value):    
        return self._validate_dropdown_field(value, "type_of_accommodation", required=True)
    def validate_total_existing_emi_amount(self, value):    
        return self._validate_simple_field(value, "total_existing_emi_amount", required=True)
    def validate_total_existing_loan_amount(self, value):    
        return self._validate_simple_field(value, "total_existing_loan_amount", required=True)
    def validate_no_of_school_going_children(self, value):    
        return self._validate_simple_field(value, "no_of_school_going_children", required=True)  

class GuarantorSerializer(serializers.Serializer, ValidationMixin):
    guarantor1_dob = serializers.DictField()
    guarantor2_dob = serializers.DictField()
    guarantor3_dob = serializers.DictField()
    guarantor4_dob = serializers.DictField()
    guarantor5_dob = serializers.DictField()
    guarantor1_a_pc = serializers.DictField()
    guarantor2_a_pc = serializers.DictField()
    guarantor3_a_pc = serializers.DictField()
    guarantor4_a_pc = serializers.DictField()
    guarantor5_a_pc = serializers.DictField()
    guarantor1_a_city = serializers.DictField()
    guarantor2_a_city = serializers.DictField()
    guarantor3_a_city = serializers.DictField()
    guarantor4_a_city = serializers.DictField()
    guarantor5_a_city = serializers.DictField()
    guarantor1_a_state = serializers.DictField()
    guarantor2_a_state = serializers.DictField()
    guarantor3_a_state = serializers.DictField()
    guarantor4_a_state = serializers.DictField()
    guarantor5_a_state = serializers.DictField()
    guarantor1_a_street = serializers.DictField()
    guarantor2_a_street = serializers.DictField()
    guarantor3_a_street = serializers.DictField()
    guarantor4_a_street = serializers.DictField()
    guarantor5_a_street = serializers.DictField()
    guarantor1_a_country = serializers.DictField()
    guarantor2_a_country = serializers.DictField()
    guarantor3_a_country = serializers.DictField()
    guarantor4_a_country = serializers.DictField()
    guarantor5_a_country = serializers.DictField()
    guarantor1_id_type = serializers.DictField()
    guarantor2_id_type = serializers.DictField()
    guarantor3_id_type = serializers.DictField()
    guarantor4_id_type = serializers.DictField()
    guarantor5_id_type = serializers.DictField()
    guarantor1_id_number = serializers.DictField()
    guarantor2_id_number = serializers.DictField()
    guarantor3_id_number = serializers.DictField()
    guarantor4_id_number = serializers.DictField()
    guarantor5_id_number = serializers.DictField()
    guarantor1_id_upload_url = serializers.DictField()
    guarantor2_id_upload_url = serializers.DictField()
    guarantor3_id_upload_url = serializers.DictField()
    guarantor4_id_upload_url = serializers.DictField()
    guarantor5_id_upload_url = serializers.DictField()
    guarantor1_first_name = serializers.DictField()
    guarantor2_first_name = serializers.DictField()
    guarantor3_first_name = serializers.DictField()
    guarantor4_first_name = serializers.DictField()
    guarantor5_first_name = serializers.DictField()
    guarantor1_middle_name = serializers.DictField()
    guarantor2_middle_name = serializers.DictField()
    guarantor3_middle_name = serializers.DictField()
    guarantor4_middle_name = serializers.DictField()
    guarantor5_middle_name = serializers.DictField()
    guarantor1_last_name = serializers.DictField()
    guarantor2_last_name = serializers.DictField()
    guarantor3_last_name = serializers.DictField()
    guarantor4_last_name = serializers.DictField()
    guarantor5_last_name = serializers.DictField()
    guarantor1_gender = serializers.DictField()
    guarantor2_gender = serializers.DictField()
    guarantor3_gender = serializers.DictField()
    guarantor4_gender = serializers.DictField()
    guarantor5_gender = serializers.DictField()
    guarantor1_nationality = serializers.DictField()
    guarantor2_nationality = serializers.DictField()
    guarantor3_nationality = serializers.DictField()
    guarantor4_nationality = serializers.DictField()
    guarantor5_nationality = serializers.DictField()
    
    def validate_guarantor1_dob(self, value):
        return self._validate_simple_field(value, "guarantor1_dob", required=False)
    def validate_guarantor2_dob(self, value):
        return self._validate_simple_field(value, "guarantor2_dob", required=False)
    def validate_guarantor3_dob(self, value):
        return self._validate_simple_field(value, "guarantor3_dob", required=False)
    def validate_guarantor4_dob(self, value):
        return self._validate_simple_field(value, "guarantor4_dob", required=False)
    def validate_guarantor5_dob(self, value):
        return self._validate_simple_field(value, "guarantor5_dob", required=False)
    def validate_guarantor1_a_pc(self, value):
        return self._validate_simple_field(value, "guarantor1_a_pc", required=False)
    def validate_guarantor2_a_pc(self, value):
        return self._validate_simple_field(value, "guarantor2_a_pc", required=False)
    def validate_guarantor3_a_pc(self, value):
        return self._validate_simple_field(value, "guarantor3_a_pc", required=False)
    def validate_guarantor4_a_pc(self, value):
        return self._validate_simple_field(value, "guarantor4_a_pc", required=False)
    def validate_guarantor5_a_pc(self, value):
        return self._validate_simple_field(value, "guarantor5_a_pc", required=False)
    def validate_guarantor1_a_city(self, value):
        return self._validate_simple_field(value, "guarantor1_a_city", required=False)
    def validate_guarantor2_a_city(self, value):
        return self._validate_simple_field(value, "guarantor2_a_city", required=False)
    def validate_guarantor3_a_city(self, value):
        return self._validate_simple_field(value, "guarantor3_a_city", required=False)
    def validate_guarantor4_a_city(self, value):
        return self._validate_simple_field(value, "guarantor4_a_city", required=False)
    def validate_guarantor5_a_city(self, value):
        return self._validate_simple_field(value, "guarantor5_a_city", required=False)
    def validate_guarantor1_a_state(self, value):
        return self._validate_simple_field(value, "guarantor1_a_state", required=False)
    def validate_guarantor2_a_state(self, value):
        return self._validate_simple_field(value, "guarantor2_a_state", required=False)
    def validate_guarantor3_a_state(self, value):
        return self._validate_simple_field(value, "guarantor3_a_state", required=False)
    def validate_guarantor4_a_state(self, value):
        return self._validate_simple_field(value, "guarantor4_a_state", required=False)
    def validate_guarantor5_a_state(self, value):
        return self._validate_simple_field(value, "guarantor5_a_state", required=False)
    def validate_guarantor1_a_street(self, value):
        return self._validate_simple_field(value, "guarantor1_a_street", required=False)
    def validate_guarantor2_a_street(self, value):
        return self._validate_simple_field(value, "guarantor2_a_street", required=False)
    def validate_guarantor3_a_street(self, value):
        return self._validate_simple_field(value, "guarantor3_a_street", required=False)
    def validate_guarantor4_a_street(self, value):
        return self._validate_simple_field(value, "guarantor4_a_street", required=False)
    def validate_guarantor5_a_street(self, value):
        return self._validate_simple_field(value, "guarantor5_a_street", required=False)
    def validate_guarantor1_a_country(self, value):
        return self._validate_simple_field(value, "guarantor1_a_country", required=False)
    def validate_guarantor2_a_country(self, value):
        return self._validate_simple_field(value, "guarantor2_a_country", required=False)
    def validate_guarantor3_a_country(self, value):
        return self._validate_simple_field(value, "guarantor3_a_country", required=False)
    def validate_guarantor4_a_country(self, value):
        return self._validate_simple_field(value, "guarantor4_a_country", required=False)
    def validate_guarantor5_a_country(self, value):
        return self._validate_simple_field(value, "guarantor5_a_country", required=False)
    def validate_guarantor1_id_type(self, value):
        return self._validate_dropdown_field(value, "guarantor1_id_type", required=False)
    def validate_guarantor2_id_type(self, value):
        return self._validate_dropdown_field(value, "guarantor2_id_type", required=False)
    def validate_guarantor3_id_type(self, value):
        return self._validate_dropdown_field(value, "guarantor3_id_type", required=False)
    def validate_guarantor4_id_type(self, value):
        return self._validate_dropdown_field(value, "guarantor4_id_type", required=False)
    def validate_guarantor5_id_type(self, value):
        return self._validate_dropdown_field(value, "guarantor5_id_type", required=False)
    def validate_guarantor1_id_number(self, value):
        return self._validate_simple_field(value, "guarantor1_id_number", required=False)
    def validate_guarantor2_id_number(self, value):
        return self._validate_simple_field(value, "guarantor2_id_number", required=False)
    def validate_guarantor3_id_number(self, value):
        return self._validate_simple_field(value, "guarantor3_id_number", required=False)
    def validate_guarantor4_id_number(self, value):
        return self._validate_simple_field(value, "guarantor4_id_number", required=False)
    def validate_guarantor5_id_number(self, value):
        return self._validate_simple_field(value, "guarantor5_id_number", required=False)
    def validate_guarantor1_id_upload_url(self, value):
        return self._validate_simple_field(value, "guarantor1_id_upload_url", required=False)
    def validate_guarantor2_id_upload_url(self, value):
        return self._validate_simple_field(value, "guarantor2_id_upload_url", required=False)
    def validate_guarantor3_id_upload_url(self, value):
        return self._validate_simple_field(value, "guarantor3_id_upload_url", required=False)
    def validate_guarantor4_id_upload_url(self, value): 
        return self._validate_simple_field(value, "guarantor4_id_upload_url", required=False)
    def validate_guarantor5_id_upload_url(self, value): 
        return self._validate_simple_field(value, "guarantor5_id_upload_url", required=False)
    def validate_guarantor1_first_name(self, value):
        return self._validate_simple_field(value, "guarantor1_first_name", required=False)
    def validate_guarantor2_first_name(self, value):
        return self._validate_simple_field(value, "guarantor2_first_name", required=False)
    def validate_guarantor3_first_name(self, value):
        return self._validate_simple_field(value, "guarantor3_first_name", required=False)
    def validate_guarantor4_first_name(self, value):
        return self._validate_simple_field(value, "guarantor4_first_name", required=False)
    def validate_guarantor5_first_name(self, value):
        return self._validate_simple_field(value, "guarantor5_first_name", required=False)
    def validate_guarantor1_middle_name(self, value):
        return self._validate_simple_field(value, "guarantor1_middle_name", required=False)
    def validate_guarantor2_middle_name(self, value):
        return self._validate_simple_field(value, "guarantor2_middle_name", required=False)
    def validate_guarantor3_middle_name(self, value):
        return self._validate_simple_field(value, "guarantor3_middle_name", required=False)
    def validate_guarantor4_middle_name(self, value):
        return self._validate_simple_field(value, "guarantor4_middle_name", required=False)
    def validate_guarantor5_middle_name(self, value):
        return self._validate_simple_field(value, "guarantor5_middle_name", required=False)
    def validate_guarantor1_last_name(self, value):
        return self._validate_simple_field(value, "guarantor1_last_name", required=False)
    def validate_guarantor2_last_name(self, value):
        return self._validate_simple_field(value, "guarantor2_last_name", required=False)
    def validate_guarantor3_last_name(self, value):
        return self._validate_simple_field(value, "guarantor3_last_name", required=False)
    def validate_guarantor4_last_name(self, value): 
        return self._validate_simple_field(value, "guarantor4_last_name", required=False)
    def validate_guarantor5_last_name(self, value): 
        return self._validate_simple_field(value, "guarantor5_last_name", required=False)
    def validate_guarantor1_gender(self, value):
        return self._validate_dropdown_field(value, "guarantor1_gender", required=False)
    def validate_guarantor2_gender(self, value):
        return self._validate_dropdown_field(value, "guarantor2_gender", required=False)
    def validate_guarantor3_gender(self, value):
        return self._validate_dropdown_field(value, "guarantor3_gender", required=False)
    def validate_guarantor4_gender(self, value):
        return self._validate_dropdown_field(value, "guarantor4_gender", required=False)
    def validate_guarantor5_gender(self, value):
        return self._validate_dropdown_field(value, "guarantor5_gender", required=False)
    def validate_guarantor1_nationality(self, value):
        return self._validate_dropdown_field(value, "guarantor1_nationality", required=False)
    def validate_guarantor2_nationality(self, value):
        return self._validate_dropdown_field(value, "guarantor2_nationality", required=False)
    def validate_guarantor3_nationality(self, value):
        return self._validate_dropdown_field(value, "guarantor3_nationality", required=False)
    def validate_guarantor4_nationality(self, value):
        return self._validate_dropdown_field(value, "guarantor4_nationality", required=False)
    def validate_guarantor5_nationality(self, value):
        return self._validate_dropdown_field(value, "guarantor5_nationality", required=False)

class CoApplicantSerializer(serializers.Serializer, ValidationMixin):
    co_applicant1_dob = serializers.DictField()
    co_applicant2_dob = serializers.DictField()
    co_applicant3_dob = serializers.DictField()
    co_applicant4_dob = serializers.DictField()
    co_applicant5_dob = serializers.DictField()
    co_applicant1_a_pc = serializers.DictField()
    co_applicant2_a_pc = serializers.DictField()
    co_applicant3_a_pc = serializers.DictField()
    co_applicant4_a_pc = serializers.DictField()
    co_applicant5_a_pc = serializers.DictField()
    co_applicant1_a_city = serializers.DictField()
    co_applicant2_a_city = serializers.DictField()
    co_applicant3_a_city = serializers.DictField()
    co_applicant4_a_city = serializers.DictField()
    co_applicant5_a_city = serializers.DictField()
    co_applicant1_a_state = serializers.DictField()
    co_applicant2_a_state = serializers.DictField()
    co_applicant3_a_state = serializers.DictField()
    co_applicant4_a_state = serializers.DictField()
    co_applicant5_a_state = serializers.DictField()
    co_applicant1_a_street = serializers.DictField()
    co_applicant2_a_street = serializers.DictField()
    co_applicant3_a_street = serializers.DictField()
    co_applicant4_a_street = serializers.DictField()
    co_applicant5_a_street = serializers.DictField()
    co_applicant1_a_country = serializers.DictField()
    co_applicant2_a_country = serializers.DictField()
    co_applicant3_a_country = serializers.DictField()
    co_applicant4_a_country = serializers.DictField()
    co_applicant5_a_country = serializers.DictField()
    co_applicant1_first_name = serializers.DictField()
    co_applicant2_first_name = serializers.DictField()
    co_applicant3_first_name = serializers.DictField()
    co_applicant4_first_name = serializers.DictField()
    co_applicant5_first_name = serializers.DictField()
    co_applicant1_middle_name = serializers.DictField()
    co_applicant2_middle_name = serializers.DictField()
    co_applicant3_middle_name = serializers.DictField()
    co_applicant4_middle_name = serializers.DictField()
    co_applicant5_middle_name = serializers.DictField()
    co_applicant1_last_name = serializers.DictField()
    co_applicant2_last_name = serializers.DictField()
    co_applicant3_last_name = serializers.DictField()
    co_applicant4_last_name = serializers.DictField()
    co_applicant5_last_name = serializers.DictField()
    co_applicant1_gender = serializers.DictField()
    co_applicant2_gender = serializers.DictField()
    co_applicant3_gender = serializers.DictField()
    co_applicant4_gender = serializers.DictField()
    co_applicant5_gender = serializers.DictField()
    co_applicant1_nationality = serializers.DictField()
    co_applicant2_nationality = serializers.DictField()
    co_applicant3_nationality = serializers.DictField()
    co_applicant4_nationality = serializers.DictField()
    co_applicant5_nationality = serializers.DictField()
    co_applicant1_id_type = serializers.DictField()
    co_applicant2_id_type = serializers.DictField()
    co_applicant3_id_type = serializers.DictField()
    co_applicant4_id_type = serializers.DictField()
    co_applicant5_id_type = serializers.DictField()
    co_applicant1_id_number = serializers.DictField()
    co_applicant2_id_number = serializers.DictField()
    co_applicant3_id_number = serializers.DictField()
    co_applicant4_id_number = serializers.DictField()
    co_applicant5_id_number = serializers.DictField()
    co_applicant1_id_upload_url = serializers.DictField()
    co_applicant2_id_upload_url = serializers.DictField()
    co_applicant3_id_upload_url = serializers.DictField()
    co_applicant4_id_upload_url = serializers.DictField()
    co_applicant5_id_upload_url = serializers.DictField()
    
    def validate_co_applicant1_dob(self, value):
        return self._validate_simple_field(value, "co_applicant1_dob", required=False)
    def validate_co_applicant2_dob(self, value):
        return self._validate_simple_field(value, "co_applicant2_dob", required=False)
    def validate_co_applicant3_dob(self, value):
        return self._validate_simple_field(value, "co_applicant3_dob", required=False)
    def validate_co_applicant4_dob(self, value):
        return self._validate_simple_field(value, "co_applicant4_dob", required=False)
    def validate_co_applicant5_dob(self, value):
        return self._validate_simple_field(value, "co_applicant5_dob", required=False)
    def validate_co_applicant1_a_pc(self, value):
        return self._validate_simple_field(value, "co_applicant1_a_pc", required=False)
    def validate_co_applicant2_a_pc(self, value):
        return self._validate_simple_field(value, "co_applicant2_a_pc", required=False)
    def validate_co_applicant3_a_pc(self, value):
        return self._validate_simple_field(value, "co_applicant3_a_pc", required=False)
    def validate_co_applicant4_a_pc(self, value):
        return self._validate_simple_field(value, "co_applicant4_a_pc", required=False)
    def validate_co_applicant5_a_pc(self, value):
        return self._validate_simple_field(value, "co_applicant5_a_pc", required=False)
    def validate_co_applicant1_a_city(self, value):
        return self._validate_simple_field(value, "co_applicant1_a_city", required=False)
    def validate_co_applicant2_a_city(self, value):
        return self._validate_simple_field(value, "co_applicant2_a_city", required=False)
    def validate_co_applicant3_a_city(self, value):
        return self._validate_simple_field(value, "co_applicant3_a_city", required=False)
    def validate_co_applicant4_a_city(self, value):
        return self._validate_simple_field(value, "co_applicant4_a_city", required=False)
    def validate_co_applicant5_a_city(self, value):
        return self._validate_simple_field(value, "co_applicant5_a_city", required=False)
    def validate_co_applicant1_a_state(self, value):
        return self._validate_simple_field(value, "co_applicant1_a_state", required=False)
    def validate_co_applicant2_a_state(self, value):
        return self._validate_simple_field(value, "co_applicant2_a_state", required=False)
    def validate_co_applicant3_a_state(self, value):
        return self._validate_simple_field(value, "co_applicant3_a_state", required=False)
    def validate_co_applicant4_a_state(self, value):
        return self._validate_simple_field(value, "co_applicant4_a_state", required=False)
    def validate_co_applicant5_a_state(self, value):
        return self._validate_simple_field(value, "co_applicant5_a_state", required=False)
    def validate_co_applicant1_a_street(self, value):
        return self._validate_simple_field(value, "co_applicant1_a_street", required=False)
    def validate_co_applicant2_a_street(self, value):
        return self._validate_simple_field(value, "co_applicant2_a_street", required=False)
    def validate_co_applicant3_a_street(self, value):
        return self._validate_simple_field(value, "co_applicant3_a_street", required=False)
    def validate_co_applicant4_a_street(self, value):
        return self._validate_simple_field(value, "co_applicant4_a_street", required=False)
    def validate_co_applicant5_a_street(self, value):
        return self._validate_simple_field(value, "co_applicant5_a_street", required=False)
    def validate_co_applicant1_a_country(self, value):
        return self._validate_simple_field(value, "co_applicant1_a_country", required=False)
    def validate_co_applicant2_a_country(self, value):
        return self._validate_simple_field(value, "co_applicant2_a_country", required=False)
    def validate_co_applicant3_a_country(self, value):
        return self._validate_simple_field(value, "co_applicant3_a_country", required=False)
    def validate_co_applicant4_a_country(self, value):
        return self._validate_simple_field(value, "co_applicant4_a_country", required=False)
    def validate_co_applicant5_a_country(self, value):
        return self._validate_simple_field(value, "co_applicant5_a_country", required=False)
    def validate_co_applicant1_first_name(self, value):
        return self._validate_simple_field(value, "co_applicant1_first_name", required=False)
    def validate_co_applicant2_first_name(self, value):
        return self._validate_simple_field(value, "co_applicant2_first_name", required=False)
    def validate_co_applicant3_first_name(self, value):
        return self._validate_simple_field(value, "co_applicant3_first_name", required=False)
    def validate_co_applicant4_first_name(self, value):
        return self._validate_simple_field(value, "co_applicant4_first_name", required=False)
    def validate_co_applicant5_first_name(self, value):
        return self._validate_simple_field(value, "co_applicant5_first_name", required=False)
    def validate_co_applicant1_middle_name(self, value):
        return self._validate_simple_field(value, "co_applicant1_middle_name", required=False)
    def validate_co_applicant2_middle_name(self, value):
        return self._validate_simple_field(value, "co_applicant2_middle_name", required=False)
    def validate_co_applicant3_middle_name(self, value):
        return self._validate_simple_field(value, "co_applicant3_middle_name", required=False)
    def validate_co_applicant4_middle_name(self, value):
        return self._validate_simple_field(value, "co_applicant4_middle_name", required=False)
    def validate_co_applicant5_middle_name(self, value):
        return self._validate_simple_field(value, "co_applicant5_middle_name", required=False)
    def validate_co_applicant1_last_name(self, value):
        return self._validate_simple_field(value, "co_applicant1_last_name", required=False)
    def validate_co_applicant2_last_name(self, value):
        return self._validate_simple_field(value, "co_applicant2_last_name", required=False)
    def validate_co_applicant3_last_name(self, value):
        return self._validate_simple_field(value, "co_applicant3_last_name", required=False)
    def validate_co_applicant4_last_name(self, value): 
        return self._validate_simple_field(value, "co_applicant4_last_name", required=False)
    def validate_co_applicant5_last_name(self, value): 
        return self._validate_simple_field(value, "co_applicant5_last_name", required=False)
    def validate_co_applicant1_gender(self, value):
        return self._validate_dropdown_field(value, "co_applicant1_gender", required=False)
    def validate_co_applicant2_gender(self, value):
        return self._validate_dropdown_field(value, "co_applicant2_gender", required=False)
    def validate_co_applicant3_gender(self, value):
        return self._validate_dropdown_field(value, "co_applicant3_gender", required=False)
    def validate_co_applicant4_gender(self, value):
        return self._validate_dropdown_field(value, "co_applicant4_gender", required=False)
    def validate_co_applicant5_gender(self, value):
        return self._validate_dropdown_field(value, "co_applicant5_gender", required=False)
    def validate_co_applicant1_nationality(self, value):
        return self._validate_dropdown_field(value, "co_applicant1_nationality", required=False)
    def validate_co_applicant2_nationality(self, value):
        return self._validate_dropdown_field(value, "co_applicant2_nationality", required=False)
    def validate_co_applicant3_nationality(self, value):
        return self._validate_dropdown_field(value, "co_applicant3_nationality", required=False)
    def validate_co_applicant4_nationality(self, value):
        return self._validate_dropdown_field(value, "co_applicant4_nationality", required=False)
    def validate_co_applicant5_nationality(self, value):
        return self._validate_dropdown_field(value, "co_applicant5_nationality", required=False)
    def validate_co_applicant1_id_type(self, value):
        return self._validate_dropdown_field(value, "co_applicant1_id_type", required=False)
    def validate_co_applicant2_id_type(self, value):
        return self._validate_dropdown_field(value, "co_applicant2_id_type", required=False)
    def validate_co_applicant3_id_type(self, value):
        return self._validate_dropdown_field(value, "co_applicant3_id_type", required=False)
    def validate_co_applicant4_id_type(self, value):
        return self._validate_dropdown_field(value, "co_applicant4_id_type", required=False)
    def validate_co_applicant5_id_type(self, value):
        return self._validate_dropdown_field(value, "co_applicant5_id_type", required=False)
    def validate_co_applicant1_id_number(self, value):
        return self._validate_simple_field(value, "co_applicant1_id_number", required=False)
    def validate_co_applicant2_id_number(self, value):
        return self._validate_simple_field(value, "co_applicant2_id_number", required=False)
    def validate_co_applicant3_id_number(self, value):
        return self._validate_simple_field(value, "co_applicant3_id_number", required=False)
    def validate_co_applicant4_id_number(self, value):
        return self._validate_simple_field(value, "co_applicant4_id_number", required=False)
    def validate_co_applicant5_id_number(self, value):
        return self._validate_simple_field(value, "co_applicant5_id_number", required=False)
    def validate_co_applicant1_id_upload_url(self, value):
        return self._validate_simple_field(value, "co_applicant1_id_upload_url", required=False)
    def validate_co_applicant2_id_upload_url(self, value):
        return self._validate_simple_field(value, "co_applicant2_id_upload_url", required=False)
    def validate_co_applicant3_id_upload_url(self, value):
        return self._validate_simple_field(value, "co_applicant3_id_upload_url", required=False)
    def validate_co_applicant4_id_upload_url(self, value): 
        return self._validate_simple_field(value, "co_applicant4_id_upload_url", required=False)
    def validate_co_applicant5_id_upload_url(self, value): 
        return self._validate_simple_field(value, "co_applicant5_id_upload_url", required=False)        

class EmploymentSerializer(serializers.Serializer, ValidationMixin):
    employee_id = serializers.DictField()
    gross_income = serializers.DictField()
    employee_name = serializers.DictField()
    source_income = serializers.DictField()
    date_of_joining = serializers.DictField()
    employment_type = serializers.DictField()
    employer_address = serializers.DictField()
    income_frequency = serializers.DictField()
    nature_of_income = serializers.DictField()
    occupation_legal = serializers.DictField()
    employment_period = serializers.DictField()
    fatca_form_upload = serializers.DictField()
    foreign_acc_tax_reporting = serializers.DictField()
    foreign_tax_reporting_status = serializers.DictField()
    foreign_tax_reporting_country = serializers.DictField()
    
    def validate_employee_id(self, value):
        return self._validate_simple_field(value, "employee_id", required=False)
    def validate_gross_income(self, value):
        return self._validate_simple_field(value, "gross_income", required=True)
    def validate_employee_name(self, value):
        return self._validate_simple_field(value, "employee_name", required=True)
    def validate_source_income(self, value):
        return self._validate_dropdown_field(value, "source_income", required=True)
    def validate_date_of_joining(self, value):
        return self._validate_simple_field(value, "date_of_joining", required=True)
    def validate_employment_type(self, value):  
        return self._validate_dropdown_field(value, "employment_type", required=True)
    def validate_employer_address(self, value):  
        return self._validate_simple_field(value, "employer_address", required=False)
    def validate_income_frequency(self, value):  
        return self._validate_dropdown_field(value, "income_frequency", required=False)
    def validate_nature_of_income(self, value):  
        return self._validate_dropdown_field(value, "nature_of_income", required=False)
    def validate_occupation_legal(self, value):  
        return self._validate_dropdown_field(value, "occupation_legal", required=True)
    def validate_employment_period(self, value):  
        return self._validate_simple_field(value, "employment_period", required=False)
    def validate_fatca_form_upload(self, value):  
        return self._validate_simple_field(value, "fatca_form_upload", required=False)
    def validate_foreign_acc_tax_reporting(self, value):  
        return self._validate_dropdown_field(value, "foreign_acc_tax_reporting", required=True)
    def validate_foreign_tax_reporting_status(self, value):  
        return self._validate_dropdown_field(value, "foreign_tax_reporting_status", required=False)
    def validate_foreign_tax_reporting_country(self, value):  
        return self._validate_dropdown_field(value, "foreign_tax_reporting_country", required=False)

class ClearanceOwnershipSerializer(serializers.Serializer, ValidationMixin):
    property_type = serializers.DictField()
    submission_date = serializers.DictField()
    property_address = serializers.DictField()
    property_owner_name = serializers.DictField()
    legal_clearance_upload_url = serializers.DictField()
    proof_of_ownership_upload_url = serializers.DictField()
    
    def validate_property_type(self, value):
        return self._validate_dropdown_field(value, "property_type", required=True)
    def validate_submission_date(self, value):
        return self._validate_simple_field(value, "submission_date", required=True)
    def validate_property_address(self, value):
        return self._validate_simple_field(value, "property_address", required=True)
    def validate_property_owner_name(self, value):
        return self._validate_simple_field(value, "property_owner_name", required=True)
    def validate_legal_clearance_upload_url(self, value):
        return self._validate_simple_field(value, "legal_clearance_upload_url", required=True)
    def validate_proof_of_ownership_upload_url(self, value):
        return self._validate_simple_field(value, "proof_of_ownership_upload_url", required=True)

class  LoanDataSerializer(serializers.Serializer):
    loan_terms = LoanTermsSerializer()
    loan_purpose = LoanPurposeSerializer()
    personal_info = PersonalInfoSerializer()
    document_upload = DocumentUploadSerializer()
    address_information = AddressSerializer()
    contact_information = ContactInfoSerializer()
    home_loan_declaration = HomeLoanDeclarationSerializer()
    master_collateral_screen = CollateralDetailsSerializer()
    master_loan_affordability = LoanAffordabilitySerializer()
    home_loan_guarantor_detail = GuarantorSerializer()
    home_loan_co_applicant_detail = CoApplicantSerializer()
    income_and_employment_details = EmploymentSerializer()
    master_legal_clearance_ownership = ClearanceOwnershipSerializer()

class LoanApplicationRetailSerializer(serializers.Serializer):
    tenant = serializers.CharField()
    internal_reference = serializers.CharField()
    version_no = serializers.IntegerField()
    product_key = serializers.CharField()
    product_name = serializers.CharField()
    last_action = serializers.CharField()
    # data = LoanDataSerializer()
    # additional_keys = AdditionalDataSerializer()
    # additional_data = AdditionalDataSerializer()
    # common_data = CommonDataSerializer()
    last_action_performed_by = serializers.CharField()
    last_action_performed_by_uuid = serializers.CharField(allow_null=True)
    last_action_by_provider = serializers.CharField()
    last_action_perform_timestamp = serializers.DateTimeField()


def publish_application_event(payload: dict, event_type: str, tenant: str = "bbmaster") -> bool:
    try:
        if event_type not in ["APPROVE", "REJECT", "STAFFSUBMIT"]:
            logger.error(f"Cannot publish the event, Invalid event type: {event_type}")
            return False

        payload["event_type"] = event_type

        if "data" in payload:
            data = payload["data"]
            if "loan_terms" in data:
                s = LoanTermsSerializer(data=data["loan_terms"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid loan terms",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["loan_terms"] = s.validated_data
                
            if "loan_purpose" in data:
                s = LoanPurposeSerializer(data=data["loan_purpose"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid loan purpose",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["loan_purpose"] = s.validated_data

            if "personal_info" in data:
                s = PersonalInfoSerializer(data=data["personal_info"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid personal info",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["personal_info"] = s.validated_data
            
            if "document_upload" in data:
                s = DocumentUploadSerializer(data=data["document_upload"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid document upload",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["document_upload"] = s.validated_data
            
            if "address_information" in data:
                s = AddressSerializer(data=data["address_information"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid address information",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["address_information"] = s.validated_data
            
            if "contact_information" in data:
                s = ContactInfoSerializer(data=data["contact_information"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid contact information",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["contact_information"] = s.validated_data
            
            if "home_loan_declaration" in data:
                s = HomeLoanDeclarationSerializer(data=data["home_loan_declaration"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid home loan declaration",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["home_loan_declaration"] = s.validated_data
            
            if "master_collateral_screen" in data:
                s = CollateralDetailsSerializer(data=data["master_collateral_screen"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid collateral details",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["master_collateral_screen"] = s.validated_data
            
            if "master_loan_affordability" in data:
                s = LoanAffordabilitySerializer(data=data["master_loan_affordability"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid loan affordability",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["master_loan_affordability"] = s.validated_data
            
            if "home_loan_guarantor_detail" in data:
                s = GuarantorSerializer(data=data["home_loan_guarantor_detail"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid guarantor details",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["home_loan_guarantor_detail"] = s.validated_data
            
            if "home_loan_co_applicant_detail" in data:
                s = CoApplicantSerializer(data=data["home_loan_co_applicant_detail"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid co-applicant details",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["home_loan_co_applicant_detail"] = s.validated_data
            
            if "income_and_employment_details" in data:
                s = EmploymentSerializer(data=data["income_and_employment_details"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid employment details",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["income_and_employment_details"] = s.validated_data
            
            if "master_legal_clearance_ownership" in data:
                s = ClearanceOwnershipSerializer(data=data["master_legal_clearance_ownership"])
                if not s.is_valid(raise_exception=False):
                    raise StandardException(
                        detail="Invalid clearance ownership details",
                        status_code=status.HTTP_400_BAD_REQUEST
                    )
                data["master_legal_clearance_ownership"] = s.validated_data
            
        if "additional_data" in payload:
            s = AdditionalDataSerializer(data=payload["additional_data"])
            if not s.is_valid(raise_exception=False):
                raise StandardException(
                    detail="Invalid additional data",
                    status_code=status.HTTP_400_BAD_REQUEST
                )
            payload["additional_data"] = s.validated_data
        
        if "additional_keys" in payload:
            s = AdditionalKeysSerializer(data=payload["additional_keys"])
            if not s.is_valid(raise_exception=False):
                raise StandardException(
                    detail="Invalid additional keys",
                    status_code=status.HTTP_400_BAD_REQUEST
                )
            payload["additional_keys"] = s.validated_data
        
        if "common_data" in payload:
            s = CommonDataSerializer(data=payload["common_data"])
            if not s.is_valid(raise_exception=False):
                raise StandardException(
                    detail="Invalid common data",
                    status_code=status.HTTP_400_BAD_REQUEST
                )
            payload["common_data"] = s.validated_data

        serializer = LoanApplicationRetailSerializer(data=payload)
        if not serializer.is_valid():
            raise StandardException(
                detail="Invalid application event payload",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        validated_payload = serializer.validated_data
        validated_payload["method"] = "onboarding_application"
        publish_onboard_event_amqp(validated_payload, tenant)
        return True

    except Exception as e:
        logger.exception("Error while publishing application event")
        raise StandardException(
            detail="Unexpected error occurred while publishing application event",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
