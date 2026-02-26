import re
import os
import logging

logger = logging.getLogger(__name__)

JSON_APIS = "Get Questions API,Create Response API,Generic Data Store,Generic Data View,Picsum Account balance API,Picsum card balance,Picsum Account Statement API 1,Picsum Card statement API,Remaining Instalments Picsum Call,Show Max Salary Advance Picsum call,Picsum salary credit,Image Creation For Card Payment,Loan Due Date Picsum Image,Cards Offer Image New,Picsum national investor num,Picsum IPO subscription details,Picsum Account List API,Picsum Sms due,Picsum Transaction Summary,Picsum offers card,Picsum Confirmation COC,Picsum Confirmation EPP,Card Block Success Picsum Image,".split(
    ","
)

MASKING_FIELDS = os.getenv("PII_MASKING_FIELDS").split(",")


class LookupPatterns:
    XML_MASK_LOOKUP_PATTERN = ":{field}.*?<"
    XML_MASK_RESULT_PATTERN = ":{field}>XXXXXXX<"
    JSON_MASK_LOOKUP_PATTERN = '"{field}": ".*?"'
    JSON_MASK_RESULT_PATTERN = '"{field}": "XXXXXXXX"'


lookup = LookupPatterns()


def mask_pii(data, data_type):
    if data:
        logger.debug(f"masking pii in {data}")
        for field in MASKING_FIELDS:
            mask_lookup = getattr(
                lookup, f"{data_type.upper()}_MASK_LOOKUP_PATTERN"
            ).format(field=field)
            mask_result = getattr(
                lookup, f"{data_type.upper()}_MASK_RESULT_PATTERN"
            ).format(field=field)
            data = re.sub(mask_lookup, mask_result, data)
    return data


from echelon.models import *

apilog = APIlog.objects.all()


def run():
    for i, api in enumerate(apilog):
        print(f"{i}. masking api data")
        APIlog.objects.filter(id=api.id).update(
            data=mask_pii(api.data, "json")
            if api.api in JSON_APIS
            else mask_pii(api.data, "xml")
        )
