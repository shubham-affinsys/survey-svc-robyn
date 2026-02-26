from rest_framework import status
from rest_framework.response import Response
import logging
from ...external_api.call_llm import call_llm
from onboarding.selectors.get_identity import get_identity
from ...external_api.config.constants import SUCCESS
from s3client.s3lib import S3Client
from ...utils.onboarding.file_utils import get_obj_path_and_other_from_url
from django.conf import settings
client = S3Client()

logger = logging.getLogger(__name__)


def callback(request, **kwargs):
    try:
        internal_reference = request.data.get("internal_reference")
        category = request.data.get("category")
        tenant = request.data.get("tenant")
        base64_pdf = request.data.get("base64_pdf")
        template = request.data.get("template")
        identity = get_identity(data=request.headers, cookies=request.COOKIES)

        if internal_reference and tenant and base64_pdf:
            object_path, content_type = get_obj_path_and_other_from_url(url=base64_pdf)
            logger.warning(f"URL received : {object_path}")
            logger.warning(f"Object Path received : {object_path}")
            content_type, base64_data = client.get_base64_with_content_type_from_object_path(bucket_name="images",
                                                                                             object_path=object_path)
            updated_base64_data = f"data:{content_type};base64,{base64_data}"

            # Call LLM
            payload = {
                "category": category,
                "tenant": tenant,
                "base64_pdf": updated_base64_data,
                "template": template
            }
            response = call_llm(identity=identity,
                                internal_reference=internal_reference,
                                external_reference=internal_reference,
                                session_id=None,
                                data=payload,
                                tenant="bbmaster"
                                )
            if response['status'] == SUCCESS:
                return Response(response['details'], status=status.HTTP_200_OK)
            else:
                logger.exception(f"Invalid response from LLM")
                return Response({"status": "Failed",
                                 "message": "101 - Failed to fetch data"},
                                status=status.HTTP_400_BAD_REQUEST)

        else:
            logger.exception(f"Invalid Input : {request.data}")
            return Response({"status": "Failed",
                             "message": "102 - Failed to fetch data"},
                            status=status.HTTP_400_BAD_REQUEST)

    except Exception as e:
        logger.exception(f"Failed to extract LLM Data : {e}")
        return Response({"status": "Failed",
                         "message": "103 - Failed to fetch data"},
                        status=status.HTTP_400_BAD_REQUEST)
