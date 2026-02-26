from onboarding.helpers.v1.application_utils import get_latest_version_application


def discard_application(body: dict, headers: dict, identity: dict, query_params: dict) -> dict:
    internal_reference = body.get("internal_reference")
    a = get_latest_version_application(internal_reference=internal_reference, tenant=identity['tenant'])
    print('===============', type(a))
    return {"status": "success", "message": "Application Discarded"}
