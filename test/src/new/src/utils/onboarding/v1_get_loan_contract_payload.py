import logging
from datetime import datetime
logger = logging.getLogger(__name__)

def get_publish_contract_payload(subapp_dict, product_details, identity):
    
    repayment_schedule = subapp_dict.get("common_data", {}).get("table_data_before", {}).get("value", [])
    repayment_schedule = format_schedule(repayment_schedule)
    charges = subapp_dict.get("common_data", {}).get("loan_charges", {}).get("value", {}).get("charges", [])
    charges = format_charges(charges)

    logger.info(f"repayment schedule is {repayment_schedule}")
    logger.info(f"Common Data is {subapp_dict.get('common_data', {})}")
    logger.info(f"Charges is {charges}")
    logger.info(f"Product details is {product_details}")
    return {
      "tenant": "bbmaster",
      "loan_product": {
        "loan_type": product_details.get("product_metadata").get("loan_type", "PERSONAL"),
        "loan_code": subapp_dict.get("product_key", "default_product_key"),
        "accrual_frequency": product_details.get("product_metadata", {}).get("processing_rules", {}).get("accrual_frequency", "D"),
        "reminder_days_before_due": product_details.get("product_metadata", {}).get("processing_rules", {}).get("reminder_days_before_due", 3),
        "days_after_overdue_for_reminder": product_details.get("product_metadata", {}).get("processing_rules", {}).get("days_after_overdue_for_reminder", 5),
        "overdue_reminder_frequency": product_details.get("product_metadata", {}).get("processing_rules", {}).get("overdue_reminder_frequency", "W"),
        "reminder_time": product_details.get("product_metadata", {}).get("processing_rules", {}).get("reminder_time", "09:00:00"),
        "weekend_processing_indicator": product_details.get("product_metadata", {}).get("processing_rules", {}).get("holiday_processing", "B"),
        "auto_closure_after_repayments": product_details.get("product_metadata", {}).get("processing_rules", {}).get("auto_closure_after_repayments", False),
        "rounding_method": product_details.get("product_metadata", {}).get("processing_rules", {}).get("rounding_method", "ROUND_NEAREST"),
      },
      "accounting_entry_definitions": product_details.get("product_metadata", {}).get("accounting_entry_definitions_db", []),
  "status_definitions":product_details.get("product_metadata", {}).get("status_definitions", []),
  "loan_contract": {
        "loan_reference_number": subapp_dict.get("internal_reference", "default_loan_ref"),
        "loan_application_id": subapp_dict.get("parent_reference", ""),
        "user_id": subapp_dict.get("additional_data", {}).get("profile_id", "12345"),
        "is_emi": subapp_dict.get("common_data", {}).get("is_emi", {}).get("value", False),
        "emi_amount": subapp_dict.get("common_data", {}).get("emi_amount", {}).get("value", 0),
        "username": subapp_dict.get("additional_keys", {}).get("customer_name", ""),
        "mobile_number": subapp_dict.get("additional_keys", {}).get("phone_number", "+919852574126"),
        "provider": subapp_dict.get("create_by_provider", "internal-users") or "internal-users",
        "loan_sanctioned_amount": subapp_dict.get("common_data", {}).get("loan_amount"),
        "interest_rate": subapp_dict.get("common_data", {}).get("interest_rate"),
        "penalty_interest_rate": subapp_dict.get("common_data", {}).get("penalty_interest_rate"),
        # "profile_id": subapp_dict.get("additional_keys", {}).get("profile_id"),
        "penalty_principal_rate": subapp_dict.get("common_data", {}).get("penalty_interest_rate"),
        "drawdown_account_type": subapp_dict.get("common_data", {}).get("drawdown_account_type", "A"),
        "drawdown_account": subapp_dict.get("common_data", {}).get("drawdown_acc_num", ""),
        "interest_repayment_account_type": subapp_dict.get("common_data", {}).get("interest_repayment_account_type", "A"),
        "interest_repayment_account": subapp_dict.get("common_data", {}).get("interest_repayment_account", ""),
        "principal_repayment_account_type": subapp_dict.get("common_data", {}).get("principal_repayment_account_type", "A"),
        "principal_repayment_account": subapp_dict.get("common_data", {}).get("principal_repayment_account", ""),
        "penalty_interest_repayment_account_type": subapp_dict.get("common_data", {}).get("penalty_interest_repayment_account_type", "A"),
        "penalty_interest_repayment_account": subapp_dict.get("common_data", {}).get("penalty_interest_repayment_account", ""),
        "penalty_principal_repayment_account_type": subapp_dict.get("common_data", {}).get("penalty_principal_repayment_account_type", "A"),
        "penalty_principal_repayment_account": subapp_dict.get("common_data", {}).get("penalty_principal_repayment_account", ""),
        "loan_fees_payment_account_type": subapp_dict.get("common_data", {}).get("loan_fees_payment_account_type", "A"),
        "loan_fees_payment_account": subapp_dict.get("common_data", {}).get("loan_fees_payment_account", "DQ9QH4FAJTNU"),
        "is_autorepayments_enabled": subapp_dict.get("common_data", {}).get("is_autorepayments_enabled", False),
        "is_partial_penalty_interest_repayment_allowed": subapp_dict.get("common_data", {}).get("is_partial_penalty_interest_repayment_allowed", False),
        "is_partial_penalty_principal_repayment_allowed": subapp_dict.get("common_data", {}).get("is_partial_penalty_principal_repayment_allowed", False),
        "is_partial_interest_repayment_allowed": subapp_dict.get("common_data", {}).get("is_partial_interest_repayment_allowed", False),
        "is_partial_principal_repayment_allowed": subapp_dict.get("common_data", {}).get("is_partial_principal_repayment_allowed", False),
        "is_partial_disbursal_allowed": subapp_dict.get("common_data", {}).get("is_partial_disbursal_allowed", False),
        "value_date": subapp_dict.get("common_data", {}).get("value_date", "") or "2025-07-11",
        "maturity_date": subapp_dict.get("common_data", {}).get("maturity_date", "") or "2025-12-11",
        "currency": subapp_dict.get("common_data", {}).get("loan_currency"),
        "day_count_convention": subapp_dict.get("common_data", {}).get("day_count_convention", "ACT/365"),
      },
      "initial_disbursal_details": {
    "disbursal_amount": float(subapp_dict.get("common_data", {}).get("disbursal_amount", {}).get("value", 0)),
    "charge_details": charges,
    "initiated_by_user_id": subapp_dict.get("create_by_uuid", "user123"),
    "initiated_by_provider": subapp_dict.get("create_by_provider", "internal-users"),
    "initiated_by_username": subapp_dict.get("create_by", "ayush-affinsys"),
    "approved_by_user_id": identity['request_by_uuid'],
    "approved_by_provider": identity['provider'],
    "approved_by_username": identity['request_by_username'],
  },
      "repayment_dues": repayment_schedule
    }


def format_charges(charges: list) -> list:
    if not charges:
        return {}
    new_charges = {
        charge['charge']: {
            "charge_amount": float(charge["charge_amount"])
        }
        for charge in charges
    }
    return new_charges


def format_schedule(schedule: list) -> list:
    if not schedule:
        return []
    new_schedule = []

    for i in schedule:
        date_str = i["installment_date"]
        try:
            due_date = datetime.strptime(date_str, "%d/%m/%Y").strftime("%Y-%m-%d")
        except (ValueError, TypeError):
            due_date = ""

        new_schedule.append({
            "component": 'PRINCIPAL',
            "scheduled_amount": i['principal_amount'],
            "due_date": due_date
        })
        new_schedule.append({
            "component": 'INTEREST',
            "scheduled_amount": i['interest_amount'],
            "due_date": due_date
        })

    return new_schedule