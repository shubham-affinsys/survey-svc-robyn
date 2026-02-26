import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


import requests

def callback(request, **kwargs):
    logger.debug("Inside callback Analytics...")
    anaytics_url= "http://bud-core-analytics-svc-svc:8505/analytics-new/reports/lead_management_dashboard/leads_lead_owner_category_details/"
    def generate_ticket_divs(data: dict):
        total_tickets = sum(data.values())
        colors = ["#3b82f6", "#22c55e", "#9333ea", "#f59e0b", "#6366f1", "#ec4899", "#ef4444", "#14b8a6"]

        progress_bar_html = ""

        for i, (category, count) in enumerate(data.items()):
            percentage = round((count / total_tickets) * 100, 2) if total_tickets > 0 else 0
            color = colors[i % len(colors)]
            progress_bar_html += f"""<div style="margin-bottom: 1rem; width: 100%;"><div style="display: flex; justify-content: space-between; font-size: 14px; margin-bottom: 4px; flex-wrap: wrap;"><span>{category}</span><span style="font-weight: bold; color: {color};">{percentage}%</span></div><div style="background-color: #e2e8f0; border-radius: 0.375rem; height: 0.75rem; width: 100%; margin-top: 0.25rem;"><div style="width: {percentage}%; background-color: {color}; height: 100%; border-radius: 0.375rem;"></div></div></div>"""

        container = f"""<div style="width: 100%; background: white; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); padding: 20px;">{progress_bar_html}</div>"""

        return container.strip()

    try:
        data = request.data

        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]

        cookie_tenant = request.COOKIES.get('tenant')

        if tenant!=cookie_tenant:
            tenant = cookie_tenant
        
        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json'
        }
        logger.info(f"Tenant == {tenant},url {referrer_url}")

        logger.debug(f"Request Data: {data}")
        response = requests.post(anaytics_url ,headers=headers,json=data,timeout=30)
        data=response.json()
        logger.debug(f"Response Data: {data}")

        result = {
        }

        for d in data:
            cat_count = result.get(d.get("category_name"))
            result[d.get("category_name")] = result.get(d.get("category_name"),0)+d.get("ticket_count") 

        logger.info(f"Result: {result}")
        result.update(
            {
                "html_data":generate_ticket_divs(result)
            }
        )
        return Response(data=result,status=response.status_code)

    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error: {e}"}, status=500)