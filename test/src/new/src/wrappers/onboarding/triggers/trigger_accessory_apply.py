# import json
# import logging

# import requests
# from rest_framework import status
# from lib.exception_handling import StandardException
# from ...config.core_config import SUCCESS, FAILED
# from ...config.journey_config import ACCESSORY_HOST, ACCESSORY_PORT, ACCESSORY_API_TIMEOUT

# logger = logging.getLogger(__name__)

# APPLY_ACCESSORY_URL = f'http://{ACCESSORY_HOST}:{ACCESSORY_PORT}/accessory/internal/apply/apply-accessory/'


# def apply_for_new_card_from_flow(accessory_payload, accessory_headers):
#     try:
#         accessory_response = requests.post(APPLY_ACCESSORY_URL, data=json.dumps(accessory_payload),
#                                            headers=accessory_headers, timeout=ACCESSORY_API_TIMEOUT)
#         logger.info(f"accessory_response-->{accessory_response}")
#         if accessory_response.status_code == 200:
#             accessory_response = accessory_response.json()
#             logger.info(f"accessory_response-->{accessory_response}")
#             if accessory_response['status'] == SUCCESS:
#                 return {"status": SUCCESS, "message": "Accessory Applied successfully", "res": accessory_response}
#             else:
#                 return {"status": FAILED, "message": "Failed to apply Accessories", "res": accessory_response}
#         else:
#             return {"status": FAILED, "message": "Failed to apply Accessories", "res": accessory_response}
#     except Exception as e:
#         logger.exception(f"Exception occurred (apply_for_new_card_from_flow) : UnHandled Exception : {e}")
#         raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)


# def apply_for_cheque_book_from_flow(accessory_payload, accessory_headers):
#     try:
#         logger.info("Apply cheque book API call started")
#         accessory_response = requests.post(APPLY_ACCESSORY_URL, data=json.dumps(accessory_payload),
#                                            headers=accessory_headers, timeout=60)
#         logger.info(f"accessory_response-->{accessory_response}")
#         if accessory_response.status_code == 200:
#             accessory_response = accessory_response.json()
#             logger.info(f"accessory_response-->{accessory_response}")
#             if accessory_response['status'] == SUCCESS:
#                 return {"status": SUCCESS, "message": "Accessory Applied successfully", "res": accessory_response}
#             else:
#                 return {"status": FAILED, "message": "Failed to apply Accessories", "res": accessory_response}
#         else:
#             return {"status": FAILED, "message": "Failed to apply Accessories", "res": accessory_response}
#     except Exception as e:
#         logger.exception(f"Exception occurred (apply_for_new_card_from_flow) : UnHandled Exception : {e}")
#         raise StandardException(code='E-9999', status_code=status.HTTP_400_BAD_REQUEST)
