#get_agent_subcategories
import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
import requests
from datetime import datetime
from dateutil.relativedelta import relativedelta

def callback(request, **kwargs):
    risk_engine_url="http://bud-core-riskengine-svc-svc:8514/risk-engine/goals/"
    def get_forward_period_range(time_period: str) -> tuple[datetime, datetime]:
        start = datetime.now().date()

        if time_period == "monthly":
            end = start + relativedelta(months=1)
        elif time_period == "quarterly":
            end = start + relativedelta(months=3)
        elif time_period == "yearly":
            end = start + relativedelta(years=1)
        else:
            raise ValueError("Invalid time period. Use 'month', 'quarter', or 'year'.")

        return  start.isoformat(), end.isoformat()
        

    try:
        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]
        cookie_tenant = request.COOKIES.get('tenant')

        # set tennat from cookies if called from navbar mount screen
        if cookie_tenant!=tenant:
            tenant=cookie_tenant

        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json'
        }
        data = request.data

        payload={
            "agent_pid":data.get("agent_pid"),
            "product_category":data.get("product_category"),
            "product_subcategory":data.get("product_subcategory"),
            "agent_name":data.get("agent_name"),
            "goal_type":data.get("goal_type"),
            "goal_stage":data.get("goal_status"),
            "target_value":data.get("target_value"),
            "time_period":data.get("time_period"),
            "is_active":data.get("is_active")
        }

        period_start=data.get("period_start")
        if period_start:
            period_start=datetime.fromisoformat(period_start)
            period_start=period_start.date().isoformat()

        period_end=data.get("period_end")
        if period_end:
            period_end=datetime.fromisoformat(period_end)
            period_end=period_end.date().isoformat()

        time_period=data.get("time_period")

        if time_period!="custom":
            period_start,period_end=get_forward_period_range(time_period)
        
        payload.update(
            {
                "period_start":period_start,
                "period_end":period_end
            }
        )
        response = requests.post(risk_engine_url,json=payload, headers=headers,timeout=30)
        logger.debug(f"request data : {response.text}")

        data = response.json()
        return Response(data=data, status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {str(e)}"}, status=500)