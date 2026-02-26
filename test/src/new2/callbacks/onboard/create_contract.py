import logging
from ...utils.onboarding.v1_create_subapplication import create_subapplication
from rest_framework import status
from rest_framework.response import Response
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from onboarding.selectors.get_identity import get_identity


logger = logging.getLogger(__name__)

def create_subapplication_helper(headers: dict, body: dict, identity: dict, query_params: dict):
    product_key = body.get("product_key", "")
    tenant = identity['tenant']
    logger.info(f"queue code is {body.get('queue_code','')}")
    product = retrieve_product_helper(product_key=product_key, tenant=tenant)
    common_data = body.get("common_data", {})
    common_data = common_data | {
        "loan_currency": product.get("product_metadata", {}).get("account_currency", "USD"),
    }
    logger.info(f"COMMON DATA CONSTRUCTED {common_data}")
    subapp_body = {
        "parent_reference": body.get("internal_reference"),
        "application_type": "loan_contract",
        "target": body.get('target', 'ntb'),
        "product_key": product_key,
        "additional_keys": body.get("additional_keys", {}),
        "additional_data": body.get("additional_data", {}),
        "product_name": body.get("product_name", ""),
        "common_data": common_data,
        "onboarding_channel": body.get("onboarding_channel", "Staff"),
        "queue_code": body.get("queue_code", "LCDRAFTED"),
        "customer_type": body.get("customer_type", "ntb"),
        "queue_name": "Drafted",
        "tenant": tenant
    }

    try:
        subapp = create_subapplication(body=subapp_body, headers=headers, identity=identity, query_params=query_params)
        return [subapp]
    except Exception as e:
        logger.error(f"Error creating subapplication for product {product_key}: {e}")
        return Response({
            "product_key": product_key,
            "status": "failed",
            "error": str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

def callback(request, **kwargs):
    # headers = request.headers
    body = request.data
    headers = body.get("headers", {})
    logger.warning(f"the headers are {headers}")
    logger.warning(f"the body is {body}")
    logger.warning(f"COOOKIES are {request.COOKIES}")

    access = headers.get("secret_access_key", "")
    if access != "bbmastersecret":
        return Response({"error": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
    

    tenant = body.get("tenant", "bbmaster")
    common_data = body.get("common_data", {})
    query_params = kwargs.get("query_params", {})
    identity = get_identity(headers, request.COOKIES)

    subapps = create_subapplication_helper(
        headers=headers,
        body=body,
        identity=identity,
        query_params=query_params
    )

    logger.info(f"Subapplications created: {subapps}")
    return Response({
        "status": "success",
        "subapplications": subapps
    }, status=status.HTTP_201_CREATED)

