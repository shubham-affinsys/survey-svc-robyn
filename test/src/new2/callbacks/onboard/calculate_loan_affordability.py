import logging
from rest_framework import status
from rest_framework.response import Response
import math

def serialize_int(data):
    try:
        i = int(data)
        return i
    except ValueError as verr:
        return None  # do job to handle: s does not contain anything convertible to int
    except Exception as ex:
        return None
    
logger = logging.getLogger(__name__)
tenant = "bbmaster"



def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")

    data = request.data

    try:
        annual_income = serialize_int(data.get("annual_income"))
        any_other_assets = data.get("any_other_assets")
        have_loan = data.get("have_loan")
        income_frequency = data.get("income_frequency")
        monthly_expenses = serialize_int(data.get("monthly_expenses"))
        no_of_dependents = serialize_int(data.get("no_of_dependents"))
        no_of_school_going_children = serialize_int(data.get("no_of_school_going_children"))
        property_rent = serialize_int(data.get("property_rent"))
        property_type = data.get("property_type")
        property_value = serialize_int(data.get("property_value"))
        total_asset_value = serialize_int(data.get("total_asset_value"))
        total_existing_emi_amount = serialize_int(data.get("total_existing_emi_amount"))
        total_existing_loan_amount = serialize_int(data.get("total_existing_loan_amount"))
        type_of_accommodation = data.get("type_of_accommodation")
        value_of_vehicles = serialize_int(data.get("value_of_vehicles"))
        vehicle = data.get("vehicle")
        vehicles_owned = serialize_int(data.get("vehicles_owned"))
        base_score = 200
        if annual_income and annual_income < 10000:
            base_score = base_score - 20
        elif annual_income and 10000 < annual_income < 100000:
            base_score = base_score + 50
        elif annual_income and annual_income > 100000:
            base_score = base_score + 80
        else:
            base_score = base_score
    
        if have_loan and have_loan == 'N':
            base_score = base_score + 50
    
        if have_loan and have_loan == 'Y':
            if total_existing_emi_amount and total_existing_loan_amount > 5000:
                base_score = base_score - 50
            elif total_existing_emi_amount and total_existing_loan_amount < 5000:
                base_score = base_score - 20
            else:
                base_score = base_score - 50
    
            if total_existing_loan_amount and total_existing_loan_amount > 100000:
                base_score = base_score - 50
            elif total_existing_loan_amount and total_existing_loan_amount < 100000:
                base_score = base_score - 50
            else:
                pass
            
        if vehicle and vehicle == 'N':
            base_score = base_score - 20
        if vehicle and vehicle == 'Y':
            if vehicles_owned and 0 < vehicles_owned <= 1:
                base_score = base_score + 50
            if vehicles_owned and vehicles_owned >= 2:
                base_score = base_score + 200
            if value_of_vehicles and 0 < value_of_vehicles < 100000:
                base_score = base_score + 10
            if value_of_vehicles and value_of_vehicles > 100000:
                base_score = base_score + 50
    
        if property_type == 'apartment':
            base_score = base_score + 100
        elif property_type == 'villa':
            base_score = base_score + 200
        elif property_type == 'rent':
            base_score = base_score - 50
        else:
            base_score = base_score + 50
    
        if property_value and property_value > 100000:
            base_score = base_score + 150
        if total_asset_value and 0 < total_asset_value < 150000:
            base_score = base_score + 50
        if total_asset_value and total_asset_value > 150000:
            base_score = base_score + 100
    
        if type_of_accommodation and type_of_accommodation == 'own':
            base_score = base_score + 100
        else:
            base_score = base_score - 70
    
        if property_rent and 0 < property_rent < 10000:
            base_score = base_score - 25
        if property_rent and property_rent > 10000:
            base_score = base_score - 50
    
        if monthly_expenses and 0 < monthly_expenses < 10000:
            base_score = base_score - 30
        if monthly_expenses and 10000 < monthly_expenses > 100000:
            base_score = base_score - 70
        if monthly_expenses and 100000 < monthly_expenses < 500000:
            base_score = 151
        if monthly_expenses and 500000 < monthly_expenses < 10000000:
            base_score = 50
        if no_of_school_going_children and no_of_school_going_children > 1:
            base_score = base_score - 100
        if no_of_dependents and no_of_dependents > 3:
            base_score = base_score - 100
    
        if base_score > 150:
            base_score = base_score
        else:
            base_score = 150
    
        eligible_amount = 15000
    
        if 0 < base_score < 150:
            eligible_amount = 15000
        elif 150 < base_score < 300:
            eligible_amount = 100000
        elif 300 < base_score < 400:
            eligible_amount = 500000
        elif 400 < base_score < 600:
            eligible_amount = 1000000
        elif base_score > 600:
            eligible_amount = 1500000
        else:
            eligible_amount = 15000
    
        resp = {
            "affordability_score": base_score,
            "eligible_amount": eligible_amount
        }

        return Response(resp)
    except Exception as e:
        logger.error("Error in calculating EMI")
        return Response({"status": "Failed", "message": "Error in calculating Affordability score"}, status=status.HTTP_400_BAD_REQUEST)
