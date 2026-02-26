import string
import time
import uuid
from uuid import uuid4 as get_session
from collections import defaultdict
from base64 import b64decode, b64encode
import re
from datetime import datetime, date, timedelta
from dateutil.relativedelta import relativedelta
import os


from cache import cache
from django.core.exceptions import ImproperlyConfigured
import requests

from .encryption import rsa_cipher

from ..misc.db import get_engine
import json
import re
import xmltodict
from metadata.client import get_journey_conf


TENANT = os.getenv("TENANT", "dib")


import logging

logger = logging.getLogger(__name__)


def clear_slots(channel_id):
    cache.set(f"{channel_id}_slots", {})


def xml_preprocess(txt):
    try:
        from pathlib import Path

        # privkey=get_from_url("https://dev.dib.bankbuddy.me/files/java_assets/DPA_UAT_PRIVATE.KEY",".KEY")
        # txt = Path('data.txt').read_text()
        txt = txt.replace('"', '"')
        txt = txt.replace("\n", " ")
        txt = txt.replace(" ", "")
        txt = txt.replace("xmlns", " xmlns")
        txt = txt.replace("/ xmlns", "/xmlns")
        return txt
    except Exception as err:
        print(f"Exception: {err}")


def get_value_of(request, label):
    # result and path should be outside of the scope of find_path to persist values during recursive calls to the function
    result = []
    path = []
    from copy import copy

    # i is the index of the list that dict_obj is part of
    def find_path(dict_obj, key, i=None):
        for k, v in dict_obj.items():
            # add key to path
            path.append(k)
            if isinstance(v, dict):
                # continue searching
                find_path(v, key, i)
            if isinstance(v, list):
                # search through list of dictionaries
                for i, item in enumerate(v):
                    # add the index of list that item dict is part of, to path
                    path.append(i)
                    if isinstance(item, dict):
                        # continue searching in item dict
                        find_path(item, key, i)
                    # if reached here, the last added index was incorrect, so removed
                    path.pop()
            if k == key:
                # add path to our result
                result.append(copy(path))
            # remove the key added in the first line
            if path != []:
                path.pop()

    # default starting index is set to None
    find_path(request, label)

    value = dict(request)
    for i in result:
        for j in i:
            value = value.get(j)
    return value


def remove_namespace(input_xml):
    from lxml import etree
    import xmltodict

    root = etree.fromstring(input_xml.encode())
    # Iterate through all XML elements
    for elem in root.getiterator():
        # Skip comments and processing instructions,
        # because they do not have names
        if not (
            isinstance(elem, etree._Comment)
            or isinstance(elem, etree._ProcessingInstruction)
        ):
            # Remove a namespace URI in the element's name
            elem.tag = etree.QName(elem).localname
    # Remove unused namespace declarations
    etree.cleanup_namespaces(root)
    temp_res = etree.tostring(root).decode()
    return xmltodict.parse(temp_res)


def get_element_from_dict(obj, key):
    """
    This function takes a dictionary and a key as inputs. Will return the value of the key if found
    else None will be returned (iterative search for a given key)
    """
    if key in obj:
        return obj[key]
    for k, v in obj.items():
        if isinstance(v, dict):
            item = get_element_from_dict(v, key)
            if item is not None:
                return item


# def extract_request_id(xml_input):
#    processed_xml = remove_namespace(xml_input)
#   return get_element_from_dict(processed_xml, "RequestID")


def extract_request_id(api_payload, api_kwargs={}):
    try:
        print(api_payload)
        req_id_from_header = api_kwargs.get("headers", {}).get("requestUniqueRefNo")
        if not api_payload:
            return req_id_from_header
        json.loads(api_payload)
        return req_id_from_header

    except json.decoder.JSONDecodeError:
        processed_xml = remove_namespace(api_payload)
        return get_element_from_dict(processed_xml, "RequestID")


def xml_to_dict(xml_string):
    xml_string = re.sub(r"<\w*?:", "<", xml_string)
    xml_string = re.sub(r"</\w*?:", "</", xml_string)
    return xmltodict.parse(xml_string)


def get_from_url_external(url, ext):
    file_name = f"{uuid.uuid4()}.{ext}"
    data = requests.get(url)
    with open(file_name, "wb") as f:
        f.write(data.content)
    return file_name


def get_from_url(url, ext):

    if "java_assets" in url:
        from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
        print(f"TENANT ----> {TENANT}")
        path = f'client_metadata/{TENANT}/files/java_assets/{url.split("java_assets/")[-1]}'
        print(f"path ------{path}")
        if os.path.exists(path):
            return path
    else:
        return get_from_url_external(url, ext)


def get_env_or_default(env_name, default_val=""):
    if get_journey_conf(TENANT, env_name) is None:
        return default_val
    else:
        try:
            return eval(get_journey_conf(TENANT, env_name))
        except:
            return get_journey_conf(TENANT, env_name)


def get_env_value(env_name):
    return get_journey_conf(TENANT, env_name)


# yourls = YOURLSClient(
#     'https://' + get_env_or_default('YOURLS_HOST', 'fcb.bankbuddy.me') + '/yourls-api.php',
#     username=get_env_or_default('YOURS_USERNAME', 'buddy'),
#     password=get_env_or_default('YOURS_PASSWORD', 'buddybuddy')
# )


# def get_shorterned_url(link, context):
#     # logger.info('shorting link: %s', link)
#     # suffix = context + ''.join(random.choices(string.ascii_uppercase.lower() + string.digits, k=get_env_or_default('YOURLS_HASH_LENGTH', 8)))
#     # logger.info('URL suffix: %s', suffix)
#     # return yourls.shorten(
#     #     link,
#     #     suffix
#     # ).shorturl
#     return link


def get_volatile_id(
    channel_id,
    name=None,
    cif=None,
    rmn=None,
    kyc_level=0,
    country_code=None,
    currency_code=None,
    channel_group_name=None,
):
    # enc = {}
    # enc['channel_id'] = channel_id
    # enc['name'] = name
    # enc['cif'] = cif
    # enc['rmn'] = rmn
    # enc['time'] = str(time.time())
    # enc = json.dumps(enc)
    if None in [name, cif]:
        if rmn:
            enc = (
                channel_id
                + "~~"
                + str(time.time())
                + "~~"
                + str(kyc_level)
                + "~~"
                + country_code
                + "~~"
                + currency_code
                + "~~ ~~ ~~"
                + rmn
            )
        else:
            enc = (
                channel_id
                + "~~"
                + str(time.time())
                + "~~"
                + str(kyc_level)
                + "~~"
                + country_code
                + "~~"
                + currency_code
            )
    else:
        if rmn:
            enc = (
                channel_id
                + "~~"
                + str(time.time())
                + "~~"
                + str(kyc_level)
                + "~~"
                + country_code
                + "~~"
                + currency_code
                + "~~"
                + name
                + "~~"
                + cif
                + "~~"
                + rmn
            )
        else:
            enc = (
                channel_id
                + "~~"
                + str(time.time())
                + "~~"
                + str(kyc_level)
                + "~~"
                + country_code
                + "~~"
                + currency_code
                + "~~"
                + name
                + "~~"
                + cif
                + "~~"
                + ""
            )
    return rsa_cipher.encrypt(enc)
    # return b64encode(enc.encode('utf-8')).decode('utf-8')


# this method will extract a date(dd/mm/yyyy) from a string and checks if it is valid date or not
def get_date(value):
    # all = re.findall(r"[\d]{1,2}/[\d]{1,2}/[\d]{4}", value)
    all = re.findall(r"[\d]{2}/[\d]{2}/[\d]{4}", value)
    if len(all) == 1:
        day, month, year = all[0].split("/")
        try:
            datetime(int(year), int(month), int(day))
            return all[0]
        except ValueError:
            return "invalid"
    return "invalid"


# method to check if entered input is integer or not
def is_int(string):
    """Check if a string is an integer"""
    try:
        int(string)
        return True
    except ValueError:
        return False


# method to check if entered input is a valid float or not
def is_float(string):
    """Check if a string is a float"""
    try:
        float(string)
        return True
    except ValueError:
        return False


## converts amount with commas 103,456.00
def customize_amount(amount):
    return re.sub("(\d)(?=(\d{3})+(?!\d))", r"\1,", "%.2f" % float(amount))


def customize_mmm_to_mm_date(dib_date):
    """convert dd-mmm-yyyy to dd/mm/yyyy"""
    return datetime.strptime(dib_date, "%d-%b-%Y").strftime("%d/%m/%Y")


## method to extract number from a string : using in convert ccy and open fd methods
def get_amount(value, type="int"):
    value = re.sub(",", "", re.sub(" ", "", value))
    result = ""
    temp = re.findall("^-?[\d]+[.,\d]+|[\d]*[.][\d]+|[\d]+", value)
    if temp:
        if type != "int":
            result = round(
                float(
                    re.findall("^-?[\d]+[.,\d]+|[\d]*[.][\d]+|[\d]+", value)[0].replace(
                        ",", ""
                    )
                ),
                2,
            )
            if result:
                result = str(result)
            else:
                result = "not valid"
        else:
            temp[0] = temp[0].replace(",", "")
            if is_float(temp[0]):
                result = temp[0]
            else:
                result = "not valid"
    else:
        result = "not valid"
    return result


def get_latest_entities(tracker):
    # logger.info("getting list of entities")
    latest_entities = tracker.original_message.get("entities", [])
    elist = []
    for e in latest_entities:
        if e["entity"] is not None:
            ety = e["entity"]
            elist.append(ety)
    return elist


MASKING_DIGITS = get_env_or_default("MASKING_DIGITS", 4)


def mask_account_numbers(acc_num):
    return "X" * (len(acc_num) - MASKING_DIGITS) + acc_num[-MASKING_DIGITS:]


def mask_card_numbers(card_num):
    return card_num[:4] + "-XXXX-XXXX-" + card_num[-4:]

def mask_email_sr(slot_email):
    mask = "xxxxx"
    at = slot_email.index('@')
    if(at>2):
        masklen = int(min(max(at//2,2),4))
        start = int((at-masklen)/2)
        if start==0:
            start=1
        return slot_email[0:start]+mask[0:masklen]+slot_email[start+masklen:]
    return slot_email

# def get_last_three_moths():
#     current_month_first_day             = date.today().replace(day=1)
#     prev_month_first_day                = (current_month_first_day - timedelta(days=1)).replace(day=1)
#     prev_month_minus_one_first_day      = prev_month_first_day - timedelta(days=1)

#     dates_str = ""
#     dates_str += "1. Current Month - " + current_month_first_day.strftime('%B') + " " + str(current_month_first_day.year) + "  \n"
#     dates_str += "2. Previous 1st Month - " + prev_month_first_day.strftime('%B') + " " + str(prev_month_first_day.year) + "  \n"
#     dates_str += "3. Previous 2nd Month - " + prev_month_minus_one_first_day.strftime('%B') + " " + str(prev_month_minus_one_first_day.year)

#     months_list = [
#         {
#             "title": "1. Current Month - " + current_month_first_day.strftime('%B') + " " + str(current_month_first_day.year),
#             "payload": current_month_first_day.strftime('%b').upper() + str(current_month_first_day.year)
#         },
#         {
#             "title": "2. Previous 1st Month - " + prev_month_first_day.strftime('%B') + " " + str(prev_month_first_day.year),
#             "payload": prev_month_first_day.strftime('%b').upper() + str(prev_month_first_day.year) + "," + prev_month_first_day.strftime('%B')
#         },
#         {
#             "title": "3. Previous 2nd Month - " + prev_month_minus_one_first_day.strftime('%B') + " " + str(prev_month_minus_one_first_day.year),
#             "payload": prev_month_minus_one_first_day.strftime('%b').upper() + str(prev_month_minus_one_first_day.year)
#         }
#     ]

#     return months_list


def get_wallet_stmt_moths():
    current_month_first_day = date.today().replace(day=1)
    prev_month_first_day = (current_month_first_day - timedelta(days=1)).replace(day=1)
    prev_month_minus_one_first_day = prev_month_first_day - timedelta(days=1)

    dates_str = ""
    dates_str += (
        "1. Current Month - "
        + current_month_first_day.strftime("%B")
        + " "
        + str(current_month_first_day.year)
        + "  \n"
    )
    dates_str += (
        "2. Previous 1st Month - "
        + prev_month_first_day.strftime("%B")
        + " "
        + str(prev_month_first_day.year)
        + "  \n"
    )
    dates_str += (
        "3. Previous 2nd Month - "
        + prev_month_minus_one_first_day.strftime("%B")
        + " "
        + str(prev_month_minus_one_first_day.year)
    )

    current_month_dates = str(current_month_first_day) + "," + str(date.today())
    previous_1stmonth_dates = (
        str(prev_month_first_day)
        + ","
        + str(current_month_first_day - timedelta(days=1))
    )
    previous_2ndmonth_dates = (
        str(prev_month_minus_one_first_day.replace(day=1))
        + ","
        + str(prev_month_minus_one_first_day)
    )

    dates_dict = [
        {
            "title": current_month_first_day.strftime("%B")
            + " "
            + str(current_month_first_day.year),
            "payload": current_month_dates.replace("-", ""),
            "type": "payload",
        },
        {
            "title": prev_month_first_day.strftime("%B")
            + " "
            + str(prev_month_first_day.year),
            "payload": previous_1stmonth_dates.replace("-", ""),
            "type": "payload",
        },
        {
            "title": prev_month_minus_one_first_day.strftime("%B")
            + " "
            + str(prev_month_minus_one_first_day.year),
            "payload": previous_2ndmonth_dates.replace("-", ""),
            "type": "payload",
        },
        {"title": "Cancel", "payload": "cancel", "type": "payload"},
    ]

    return dates_dict


def replace_nulls(data_element):
    if isinstance(data_element, list):
        return [replace_nulls(elem) for elem in data_element]
    elif isinstance(data_element, dict):
        return {key: replace_nulls(value) for key, value in data_element.items()}
    else:
        return "" if data_element is None else data_element


def remove_blacklisted_offer(offers, intent):
    intent = intent.lower()
    slot_allowed_offer_types = [
        offer.strip()
        for offer in get_env_or_default(
            "ALLOWED_OFFER_TYPES", "CARDS,PF,CARDSTL,PF-STL,PF-TOPUP,PF-TOPUPSTL"
        ).split(",")
        if offer.strip()
    ]
    tmp = []
    user_final_offers = []
    user_offers_from_soa = []
    for offer in offers:
        offer_name = offer.get("OfferType", "").upper()
        user_offers_from_soa.append(offer_name)
        if offer_name in slot_allowed_offer_types:

            if intent == "offer":
                user_final_offers.append(offer_name)
                tmp.append(offer)
            elif intent in ["creditcard", "creditcardstl"] and offer_name in [
                "CARDS",
                "CARDSTL",
            ]:
                user_final_offers.append(offer_name)
                tmp.append(offer)
            elif intent in ["financepersonal", "financepersonalstl"] and offer_name in [
                "PF",
                "PF-STL",
            ]:
                user_final_offers.append(offer_name)
                tmp.append(offer)
            elif intent in [
                "financepersonaltopup",
                "financepersonaltopupstl",
            ] and offer_name in ["PF-TOPUP", "PF-TOPUPSTL"]:
                user_final_offers.append(offer_name)
                tmp.append(offer)

    print("user_offers_from_soa --> ", user_offers_from_soa)
    print(f"slot_allowed_offer_types -- {slot_allowed_offer_types}")
    print("user_final_offers --> ", user_final_offers)

    if len(tmp) == 1:
        return tmp
    else:
        if "CARDS" in user_final_offers and "CARDSTL" in user_final_offers:
            ind = user_final_offers.index("CARDSTL")
            del tmp[ind]
            del user_final_offers[ind]

        if "PF" in user_final_offers and "PF-STL" in user_final_offers:
            ind = user_final_offers.index("PF-STL")
            del tmp[ind]
            del user_final_offers[ind]

        if "PF-TOPUP" in user_final_offers and "PF-TOPUPSTL" in user_final_offers:
            ind = user_final_offers.index("PF-TOPUPSTL")
            del tmp[ind]
            del user_final_offers[ind]

    tmp.sort(key=lambda offer: offer["OfferType"].upper(), reverse=True)
    
    sia_index = None
    for index, offer in enumerate(tmp):
      if offer["OfferType"] == "SIA":
        sia_index = index
    
    if sia_index is not None:
      tmp.append(tmp.pop(sia_index))

    return tmp


def order_offers(offers):
    weights = {
        "SIA": 7,
        "CARDSTL": 6,
        "CARDS": 5,
        "PF-STL": 4,
        "PF": 3,
        "PF-TOPUPSTL": 2,
        "PF-TOPUP": 1,
    }
    return sorted(
        offers, key=lambda offer: weights.get(offer["OfferType"].upper(), 100)
    )



######## SR Read Charges
from sqlalchemy import create_engine, Table, MetaData, select, update, insert
from sqlalchemy.orm import sessionmaker
from functools import lru_cache


def get_charges_by_schemeid(scheme_id):
    engine = get_engine()
    session = sessionmaker(bind=engine)()

    table_name = get_env_or_default("SR_CHARGE_TABLE_NAME", "dpa_los_fee_master")

    metadata = MetaData()
    fee_master_table = Table(table_name, metadata, autoload_with=engine)

    try:
        query = select(fee_master_table.c.fee_amt).where(
            fee_master_table.c.schemeid.in_(scheme_id)
        )
        results = session.execute(query).fetchall()
        fee_amounts = [row[0] for row in results]

        return fee_amounts
    finally:
        session.close()
        engine.dispose()


def get_session_table(table_name):
    engine = get_engine()
    session = sessionmaker(bind=engine)()
    metadata = MetaData()
    table = Table(table_name, metadata, autoload_with=engine)
    return session, table


def fetch_sr_cases(user_rmn, request_type):
    table_name = get_env_or_default("SR_DEDUP_TABLE_NAME", "service_request_case")
    session, table = get_session_table(table_name)

    try:
        query = select(table).where(
            table.c.user_rmn == user_rmn,
            table.c.request_type == request_type,
            table.c.status == "open",
            table.c.expiry_date > datetime.now(),
        )
        ret = list()
        for entry in session.execute(query).mappings():
            ret.append(
                {"case_id": entry.get("case_id"), "attributes": entry.get("attributes")}
            )
        return ret

    finally:
        session.close()


def save_sr_case(
    user_rmn,
    request_type,
    transaction_code,
    case_id,
    status,
    expiry_date=None,
    attributes={},
):
    if expiry_date is None:
        expiry_date = datetime.now() + timedelta(
            days=int(get_env_or_default("SR_DEDUPE_EXPIRY", "30"))
        )

    table_name = get_env_or_default("SR_DEDUP_TABLE_NAME", "service_request_case")
    session, table = get_session_table(table_name)

    try:
        query = insert(table).values(
            user_rmn=user_rmn,
            request_type=request_type,
            transaction_code=transaction_code,
            case_id=case_id,
            status=status,
            expiry_date=expiry_date,
            attributes=attributes,
        )
        session.execute(query)
        session.commit()

    finally:
        session.close()


def update_sr_case(case_id, status):
    table_name = get_env_or_default("SR_DEDUP_TABLE_NAME", "service_request_case")
    session, table = get_session_table(table_name)
    try:
        query = (
            update(table).where(table.c.case_id == case_id).values(**{"status": status})
        )
        session.execute(query)
        session.commit()

    finally:
        session.close()

## Pubsub for adding customer type for sesssino table
def publish_user_type(user_type, channel_id, channel_name="whatsapprcm"):
    from channels_interface import pubsub_client
    import redis
    from cache import cache

    tenant = get_env_or_default("TENANT", "dib")

    session_id = cache.get(f"session_{tenant}_{channel_name}_{channel_id}")
    print("user_session_id_logs ----------------------------> ", session_id)
    message = {
        "tenant": tenant,
        "method": "user_sessions",
        "customer": channel_id,
        "channel": channel_name,
        "timestamp": time.time(),
        "customer_type": user_type.lower(),
        "user_session_id": session_id,
    }
    pubsub_client.produce(
        stream="logging",
        subject=f"logging.{tenant}.bot.session",
        body=json.dumps(message),
        lazy=False,
    )

async def execute_in_start(channel):
    channel_id = channel.channel_id
    logger.debug("Executing in start for channel %s", channel_id)

    pass


def validate_amount(amount):
    pattern = r"^\d+(\.\d{1,2})?$"
    return bool(re.match(pattern, amount.strip()))


def validate_only_integers(amount):
    pattern = r"^\d+$"
    return bool(re.match(pattern, amount.strip()))


ALL_FINANCE_PRODUCT_IDENTIFIER_MAPPING = {
    "HF41": "Home Finance",
    "HF42": "Home Finance",
    "HF43": "Home Finance",
    "HF44": "Home Finance",
    "HF45": "Home Finance",
    "HF46": "Home Finance",
    "HF47": "Home Finance",
    "HF49": "Home Finance",
    "NB21": "Home Finance",
    "NB22": "Home Finance",
    "NB23": "Home Finance",
    "NB24": "Home Finance",
    "NB25": "Home Finance",
    "NB26": "Home Finance",
    "NB27": "Home Finance",
    "HF52": "Home Finance",
    "MO51": "Home Finance",
    "MO52": "Home Finance",
    "MO53": "Home Finance",
    "MO54": "Home Finance",
    "MO81": "Personal Finance",
    "MO82": "Personal Finance",
    "MO44": "Personal Finance",
    "MO56": "Personal Finance",
    "MO59": "Personal Finance",
    "MO60": "Personal Finance",
    "MO62": "Personal Finance",
    "MO66": "Personal Finance",
    "MO67": "Personal Finance",
    "MO76": "Personal Finance",
    "MO68": "Personal Finance",
    "MO73": "Personal Finance",
    "MO76": "Personal Finance",
    "MO55": "Personal Finance",
    "MO56": "Personal Finance",
    "MO57": "Personal Finance",
    "MO58": "Personal Finance",
    "MO41": "Auto Finance",
    "MO42": "Auto Finance",
    "MO43": "Auto Finance",
    "MO55": "Auto Finance",
}
HOME_FINANCE_PRODUCT_IDENTIFIER_MAPPING = {
    "HF41": "Home Finance",
    "HF42": "Home Finance",
    "HF43": "Home Finance",
    "HF44": "Home Finance",
    "HF45": "Home Finance",
    "HF46": "Home Finance",
    "HF47": "Home Finance",
    "HF49": "Home Finance",
    "NB21": "Home Finance",
    "NB22": "Home Finance",
    "NB23": "Home Finance",
    "NB24": "Home Finance",
    "NB25": "Home Finance",
    "NB26": "Home Finance",
    "NB27": "Home Finance",
    "HF52": "Home Finance",
    "MO51": "Home Finance",
    "MO52": "Home Finance",
    "MO53": "Home Finance",
    "MO54": "Home Finance",
}
AUTO_FINANCE_PRODUCT_IDENTIFIER_MAPPING = {
    "MO41": "Auto Finance",
    "MO42": "Auto Finance",
    "MO43": "Auto Finance",
    "MO55": "Auto Finance",
    "MO84": "Auto Finance",
}
PERSONAL_FINANCE_PRODUCT_IDENTIFIER_MAPPING = {
    "MO81": "Personal Finance",
    "MO82": "Personal Finance",
    "MO44": "Personal Finance",
    "MO56": "Personal Finance",
    "MO59": "Personal Finance",
    "MO60": "Personal Finance",
    "MO62": "Personal Finance",
    "MO66": "Personal Finance",
    "MO67": "Personal Finance",
    "MO76": "Personal Finance",
    "MO68": "Personal Finance",
    "MO73": "Personal Finance",
    "MO76": "Personal Finance",
    "MO55": "Personal Finance",
    "MO56": "Personal Finance",
    "MO57": "Personal Finance",
    "MO58": "Personal Finance",
}


def trunc_interactive_list_title(title: str):
    if len(title) <= 24:
        return title
    else:
        return title[:21] + "..."


def il_row(title: str, payload: str = None, description: str = ""):
    if not payload:
        payload = title.lower()

    return {
        "title": title,
        "type": "payload",
        "payload": payload,
        "description": description,
    }


def btn_row(title: str, payload: str = None):
    if not payload:
        payload = title.lower()

    return {
        "title": title,
        "type": "payload",
        "payload": payload,
    }


# Mapping for ENR Flow
TRANSACTION_TYPE_MAPPING = {
    "35": "Cash On Card",
    "01": "Easy Payment Plan",
    "FB": "Full Balance Conversion",
    "95": "Balance Transfer",
}


# Meta forms related Utils


def extract_flow_token(flow_token_from_api: str):
    return flow_token_from_api.split("$")[0]


# Image to base 64 utils


def reduce_file_size(input_image_path, output_image_path, target_size_kb=300):
    import os
    import shutil
    from ..lib.PIL import Image
    try:
        # Check if the input image size is already less than the target size
        input_file_size_kb = os.path.getsize(input_image_path) / 1024
        if input_file_size_kb <= target_size_kb:
            # If the input image size is already below the target, just copy the original image
            logger.info("input image size is already below the target")
            shutil.copyfile(input_image_path, output_image_path)
            return

        # Open the image
        with Image.open(input_image_path) as img:
            # Start with a high quality
            quality = 95
            # Iterate until the file size is below the target
            while True:
                logger.info(
                    f"started file size reducing process with quality : {quality}"
                )
                # Compress the image with the current quality setting
                img.save(
                    output_image_path, optimize=True, quality=quality, progressive=False
                )
                # Check the file size
                file_size_kb = os.path.getsize(output_image_path) / 1024
                if file_size_kb < target_size_kb:
                    break
                # Decrease the quality and try again
                quality -= 5
                if quality <= 0:
                    break
            logger.info(f"Finally file size reduced with quality : {quality}")
        return True
    except Exception as e:
        logger.exception(f"Exception (reduce_file_size) : {e}")
        return False



def image_b64_convert(image_url):
    from channels_interface import s3client, BUCKET_NAME, USE_FLOW_DRAFT_MODE

    tenant = TENANT

    fn = ""
    minio_path = {}
    if "bot_assets" in image_url:
        logger.debug("using bot assets...")
        img_path = image_url.split("bot_assets/")[-1]
        fn = f"client_metadata/{tenant}/files/bot_assets/{img_path}"
    if not os.path.exists(fn):
        logger.debug("copying from minio")
        object_path = image_url.split(f"{BUCKET_NAME}/")[-1]
        fn = object_path.split("/")[-1].split("?")[0]
        minio_path = {
            "file_name": fn,
            "bucket_name": BUCKET_NAME,
            "object_path": fn,
        }
        s3client.download_file(BUCKET_NAME, fn, fn)
        reduce_file_size(fn, fn, 250)
    with open(fn, "rb") as f:
        import base64

        return base64.b64encode(f.read()).decode("utf-8")


def get_form_dropdown_value(dropdown_values, selected_id):
    for item in dropdown_values:
        if item["id"] == selected_id:
            return item


def fetch_vehcile_master():
    VEHICLES_MASTER = {
        "BMW": {
            "Z3 coupe": ["2011", "2001", "2004"],
            "5 SERIES - 540": ["2017", "2018"],
            "6 SERIES - 640": ["2000", "2002"],
        },
        "CHEVROLET": {
            "AVALANCHE": ["1980", "1981", "1985"],
            "LUMINA SEDAN": ["2002", "2003", "2005"],
            "CAMARRO": ["2001", "2002", "2003"],
        },
        "TOYOTA": {
            "COROLLA": ["2000", "2005", "2010"],
            "LAND CRUISER STATION": ["2002", "2004", "2006"],
            "AVANZA": ["1985", "1986", "1989"],
        },
    }

    return VEHICLES_MASTER


def old_fetch_vehcile_master():
    VEHICLES_MASTER = {
        "BMW": {
            "Z3 coupe": ["2011", "2001", "2004"],
            "5 SERIES - 540": ["2017", "2018"],
            "6 SERIES - 640": ["2000", "2002"],
        },
        "CHEVROLET": {
            "AVALANCHE": ["1980", "1981", "1985"],
            "LUMINA SEDAN": ["2002", "2003", "2005"],
            "CAMARRO": ["2001", "2002", "2003"],
        },
        "TOYOTA": {
            "COROLLA": ["2000", "2005", "2010"],
            "LAND CRUISER STATION": ["2002", "2004", "2006"],
            "AVANZA": ["1985", "1986", "1989"],
        },
    }

    return VEHICLES_MASTER


def fetch_vehcile_master():
    VEHICLES_MASTER = {
        "ALFA ROMEO": {
            "GIULIA",
            "ALFA GTV",
            "MITO",
            "4C",
            "TONALE VELOCE",
            "ALFA 156",
            "145",
            "STELVIO - QV",
            "ALFA 166",
            "STELVIO",
            "GIULIETTA - QV",
            "146",
            "ALFA Berrera",
            "GUILIETTA",
            "ALFA Spider",
            "ALFA GT",
            "ALFA 159",
            "GTVSPIDER",
            "ALFA 147",
        },
        "APRILIA": {
            "RS 125",
            "TUONO",
            "TUONO 660",
            "TUONO V4",
            "RS 660",
            "RSV4",
            "TUAREG 660",
            "SXR",
        },
        "ASTON MARTIN": {
            "DBS",
            "VIRAGO",
            "RAPIDE",
            "DBX 707",
            "VANQUISH S",
            "ONE-77",
            "VANQUISH S - VOLANTE",
            "VANTAGE V8",
            "N430 - ROADSTER",
            "DB11 - V12",
            "DB7",
            "DB9",
            "ZAGATO",
            "VANTAGE",
            "CYGNET",
        },
        "AUDI": {
            "S5",
            "S7",
            "Q4 E TRON",
            "RS5",
            "Q5",
            "Q7",
            "S Q5",
            "A4",
            "SQ8",
            "RS3",
            "SQ7",
            "S4",
            "A7",
            "Q3",
            "E TRON",
            "S8",
            "RS Q8",
            "R8",
            "Q8 E-TRON",
            "RS E-tron",
            "A3",
            "Q2 - 30 TFSI",
            "RS4",
            "RS6",
            "RS Q3",
            "RS7",
            "Q2 - 35 TFSI",
            "S6",
            "A5",
            "Q5 HYBRID",
            "A7 HYBRID",
            "Q8",
            "TT",
            "A8",
            "RS8",
            "A6",
            "S3",
            "A1",
        },
        "AVATAR": {"AVATAR 11", "AVATAR", "AVATAR 12"},
        "Baic": {
            "BJ60",
            "X7",
            "BJ80",
            "A5 - 2.0 ELITE",
            "U5 PLUS",
            "BAIC-X7",
            "X55",
            "A1 - SEDAN (COMFORT)",
            "A1 - HATCHBACK (COMFORT)",
            "BJ40",
            "X35",
        },
        "BENTLEY": {
            "BROOKLANDS",
            "FLYING SPUR - V8",
            "FLYING SPUR",
            "MULSANNE",
            "BENTAYGA",
            "ARNAGE",
            "CONTINENTAL R",
            "AZURE",
            "FLYING SPUR - W12",
        },
        "BESTUNE": {"T99", "T77 PRO", "B70", "T33", "T55", "S77"},
        "BMW": {
            "X7",
            "R1300GS",
            "M850I GRAN COUPE",
            "XM",
            "G310R",
            "F850GS",
            "M COUPE",
            "125",
            "325",
            "6 SERIES - 640I COUPE",
            "I X",
            "630",
            "X3 - M40I",
            "1 SERIES",
            "R1250RS",
            "318",
            "6 SERIES - 650I COUPE",
            "ALPINA",
            "4 SERIES",
            "8 SERIES",
            "240I",
            "330",
            "640",
            "760",
            "523",
            "840I",
            "F900XR",
            "740",
            "328",
            "X6",
            "330 ci",
            "325 ci",
            "540",
            "6 SERIES - 650",
            "535i",
            "C400GT",
            "6 SERIES - 650I GRAN COUPE",
            "CE 04",
            "GT",
            "M SERIES/Z-3-5-6",
            "X5",
            "2 SERIES - 220I",
            "2 SERIES",
            "R1250RT",
            "S1000XR",
            "7 SERIES",
            "3 SERIES",
            "320 ci",
            "X5 - XDRIVE50I",
            "430I COUPE",
            "328 ci",
            "M7",
            "R18",
            "Z4",
            "545",
            "728",
            "130",
            "M 1000 RR",
            "750",
            "BMW IX XDRIVE40",
            "M1",
            "S1000RR",
            "X4",
            "Z3",
            "C400X",
            "645",
            "118",
            "X4 - XDRIVE28I",
            "140",
            "735",
            "6 SERIES",
            "XM G09 -HYB",
            "730",
            "525",
            "R18 BAGGER",
            "RNINET",
            "M8",
            "5 SERIES",
            "M1000RR",
            "F900 GS",
            "230I",
            "318 ci",
            "X3",
            "K1600GT",
            "I5",
            "316",
            "K1600B",
            "650",
            "745",
            "530",
            "X4 - XDRIVE35I",
            "520",
            "K1600GTL",
            "X5 - M X5",
            "F750GS",
            "X2",
            "528",
            "M440I",
            "R18 CLASSIC",
            "218",
            "I3",
            "R1800",
            "I7",
            "120",
            "8-SERIES - M 850I XDRIVE",
            "6 SERIES - 640I GRAN COUPE",
            "R1250GS",
            "I8",
            "S1000R",
            "F900R",
            "R1250R",
            "M240I",
            "335",
            "6 SERIES - 640",
            "320",
            "I4",
            "X1",
            "X1 - XDRIVE25I",
            "R18 TRANSCONTINENTAL",
        },
        "BORGWARD": {"BX6", "BX5", "BX7"},
        "Brilliance": {"V5", "H530", "FSV", "FRV"},
        "BUGATTI": {"Veyron", "CHIRON"},
        "BYD": {
            "F3",
            "F7",
            "F5",
            "SONG",
            "DESTROYER",
            "DOLPHIN",
            "ATTO3",
            "QIN",
            "HAN",
            "SEAL",
            "F6",
        },
        "CADILLAC": {
            "SRX",
            "EXT",
            "STS",
            "Lyriq",
            "CTS",
            "CT6 - 3.0TC",
            "CT5",
            "XLR",
            "ELDORADO",
            "CT4",
            "XT6",
            "SEVILLE",
            "XT4",
            "DEVILLE",
            "BLS",
            "XTR",
            "XT5",
            "ATS",
            "DTS",
            "FLEETWOOD",
            "XTS",
            "ESCALADE",
            "ESV",
        },
        "CATERHAM CARS": {
            "CATERHAM ROAD SPORTS",
            "SEVEN - 420",
            "CATERHAM SUPERLIGHTS",
            "CATERHAM CLASSIC",
            "SEVEN - 360",
            "CATERHAM 21",
            "CATERHAM SEVEN",
            "SEVEN - 270",
        },
        "CHANGAN": {
            "EADO",
            "UNI K HYBD",
            "CHANGAN",
            "EV 460",
            "UNI T",
            "CS95",
            "CS75",
            "CS35",
            "CS85",
            "ALSVIN",
            "UNI V",
        },
        "Chery": {
            "CHERY TIGGO 3",
            "CHERY ARRIZO 5",
            "TIGGO 8 PROMAX",
            "E5",
            "ICAR EQ3",
            "TIGGO - T11",
            "CHERY ARRIZO 7",
            "CHERY TIGGO 5",
            "TIGGO 4 PRO",
            "V5 - CROSSOVER",
            "S11 - QQ",
            "A11 - WINDCLOUD",
            "ARRIZO 6 PRO",
            "CHERY ARRIZO 3",
            "B11 - ORIENTAL SON",
            "TIGGO 7 - 1.5T",
            "E8",
            "ARRIZO 8",
        },
        "CHEVROLET": {
            "Equinox",
            "Blazer",
            "TRAX",
            "GROOVE",
            "TRAVERSE",
            "Aveo",
            "TRAIL BLAZER",
            "T-SERIES",
            "AVALANCHE",
            "OPTRA",
            "SONIC",
            "CAVALIER",
            "COLORADO - 2.4L",
            "UPLANDER",
            "CAMARRO",
            "SILVERADO",
            "SUBURBAN",
            "SPARK",
            "MALIBU",
            "BOLT",
            "CAPRICE",
            "TAHOE",
            "SSR",
            "CORVETTE",
            "CRUSE",
            "ASTRO",
            "Z06",
            "EPICA",
            "IMPALA",
            "Captiva",
        },
        "CHRYSLER": {
            "CHRYSLER-200",
            "200/200C EV",
            "CROSS FIRE",
            "PROWLER",
            "PACIFICA",
            "SEBRING",
            "NEW YORKER",
            "CONCORDE",
            "STRATUS",
            "300",
            "NEON",
            "PT CRUISER",
            "VOYAGER",
        },
        "CITROEN": {
            "C3/Pluriel",
            "DS5",
            "DS5 - SPORT CHIC",
            "SPACE TOURER",
            "C5",
            "DS3",
            "C2",
            "C4",
            "C-ELYSEE",
            "XARA - PICASSO",
            "SAXO",
            "C4X SHINE",
            "C8",
            "XARA",
            "C1",
            "DS4",
            "C6",
        },
        "DFSK": {
            "FENGON 500",
            "C31",
            "FENGON 580",
            "C35",
            "K01H",
            "FENGON 600",
            "FENGON IX5",
            "FENGON IX7",
            "C32",
        },
        "DODGE": {
            "Nitro",
            "DART",
            "VIPER",
            "Caliber",
            "CHALLENGER",
            "DAKOTA",
            "CARAVAN",
            "AVENGER",
            "MAGNUM",
            "LARAMIE",
            "DURANGO",
            "JOURNEY",
            "NEON",
            "RAM",
            "CHARGER",
        },
        "Dongfeng": {"M HERO 917", "S30", "H30 CROSS", "CAPTAIN C-SERIES"},
        "DORCEN": {"G70S"},
        "DUCATI": {
            "PANIGALE V2",
            "DESERTX",
            "STREETFIGHTER V4S",
            "PANIGALE V4",
            "MULSTRADA V4",
            "SCRAMBLER 800",
            "MONSTER",
        },
        "EXEED": {"VX", "LX", "RX", "TXL"},
        "FERRARI": {
            "296 GTB",
            "512",
            "CALIFORNIA",
            "488 GTB",
            "PORTOFINO",
            "F 12 - BERLINETTA",
            "GTC4 LUSSO",
            "F12",
            "599 GTB Fiorano",
            "F 430",
            "ENZO",
            "F8",
            "456",
            "458",
            "296 GTS",
            "F430",
            "FF",
            "355",
            "812 SUPERFAST",
            "LAFERRARI",
            "SF90 SPIDER",
            "612",
            "612 - SCAGLIETTI",
            "812 GTS",
            "F 50",
            "SCAGLIETTI",
            "360 MODENA",
            "ROMA",
        },
        "FIAT": {
            "500 - 1.4 LOUNGE",
            "DUCATO",
            "STILLO",
            "ALBEA",
            "CROMA",
            "FIORINO",
            "LINEA",
            "PUNTO",
            "ABARTH 595 COMPETIZO",
            "SIENA",
            "BARCHETA",
            "FIAT 500",
            "TEMPRA",
            "MAREA",
            "FULLBACK",
            "UNO",
            "BRAVA",
            "PALIO",
        },
        "FORD": {
            "Fiesta",
            "ESCORT",
            "F250",
            "FOCUS",
            "E450",
            "EXPLORER HYBRID",
            "MUSTANG",
            "MAVERICK",
            "FUSION",
            "FLEX",
            "EXPEDITION",
            "FIESTA - AMBIENTE",
            "MACH E",
            "TOURNEO - 300L LWB LOW ROOF",
            "ESCAPE",
            "AEROSTAR",
            "ROUSH",
            "ESCAPE HYBRID",
            "EXCURSION",
            "Edge",
            "FIGO",
            "TAURUS",
            "RANGER",
            "TERRITORY",
            "EXPLORER",
            "FREESTAR",
            "MONDEO",
            "ECOSPORT",
            "FIVE HUNDRED",
            "SHELBY",
            "CMAX",
            "F 150(PICKUP)",
            "CROWN VICTORIA",
            "TRANSIT - 150XL LOW ROOF",
            "BRONCO",
            "EVEREST",
        },
        "FORTHING": {"FRIDAY", "U-TOUR", "T5"},
        "GAC": {
            "GS3",
            "EMPOW",
            "GA5 - 2.0L",
            "GA4",
            "GS 5",
            "GS4",
            "GA3",
            "EMKOO 1.5T",
            "EMKOO",
            "GS5 - 2.0L",
            "M8",
            "GA8",
            "GS 3",
            "GA 8",
            "GS 7",
            "JN8 GP",
            "GS 8",
            "GN6",
            "GA 6",
            "GS7",
            "GM 8",
            "GN8 GP",
            "GS 4",
            "GS5 - 1.8L",
            "GS8 - 4WD",
        },
        "GEELY": {
            "OKAVANGO",
            "EMGRAND GK",
            "EMGRAND - 8 (2.0)",
            "EMGRAND - 7",
            "EMGRAND - X7",
            "GC6",
            "MONJARO",
            "GC2",
            "COOLRAY",
            "TUGELLA",
            "STARRAY",
            "EMGRAND - GS",
            "GC7",
            "GEELY",
            "GX2",
            "PREFACE",
            "GEOMETRY C",
            "CK",
            "EMGRAND - GT (V6)",
        },
        "Genesis": {
            "GV80",
            "GV70 EV",
            "G80 - BASE",
            "G90 - ROYAL",
            "GV60 EV",
            "G70 - PREMIUM",
            "GV80 EV",
            "G80 PRESTIGE",
            "GV70",
            "G70",
            "EQ900",
        },
        "GMC": {
            "Acadia",
            "SIERRA (PICK UP)",
            "DEXER",
            "ENVOY XL",
            "ENVOY",
            "TERRAIN - DENALI",
            "SAVANA",
            "STAR CRAFT",
            "YUKON",
            "SIERRA (PICK UP) - CREW CAB",
            "Hummer EV",
        },
        "GREAT WALL HAVAL": {
            "H2 - CROSSOVER",
            "H8",
            "WINGLE",
            "POER",
            "HAVAL",
            "Boer",
            "FLORID",
            "TANK 300 HYBRID",
            "H6",
            "H9",
        },
        "HARLEY DAVIDSON": {
            "FAT BOB 114",
            "CVO TRI GLIDE ULTRA",
            "FAT BOY 120",
            "LOW RIDER S",
            "STREET GLIDE FLHX",
            "ROAD KING",
            "NIGHSTER",
            "ROAD GLIDE LIMITED BLACK",
            "ROAD GLIDE LIMITED CHROME",
            "TRI GLIDE ULTRA",
            "FREEWHEELER",
            "HERITAGE CLASSIC 114 CHROME",
            "STREET BOB 114",
            "SOFTAIL STANDARD",
            "HERITAGE CLASSIC 114 BLACK",
            "STREET GLIDE SPECIAL BLACK",
            "TOURING STREET GLIDE SPECIAL FLHXS",
            "PAN AMERICA 1250 SPECIAL",
            "STREET GLIDE ST",
            "ULTRA LIMITED BLACK",
            "ROAD KING SPECIAL",
            "LOW RIDER ST",
            "BREAKOUT 114",
            "ROAD GLIDE SPECIAL CHROME",
            "SPORTSTER S",
            "ROAD GLIDE ST",
            "CVO ROAD GLIDE LIMITED",
            "ULTRA LIMITED CHROME",
            "PAN AMERICA 1250",
            "CVO STREET GLIDE",
            "SPORT GLIDE",
            "STREET GLIDE SPECIAL CHROME",
            "LOW RIDER S 117",
            "ROAD GLIDE SPECIAL BLACK",
        },
        "HAVAL": {"HAVAL-H6", "JOLION", "HAVAL-H2", "HAVAL-H9", "H6 HEV", "DARGO"},
        "HONDA": {
            "PILOT",
            "ACCORD HYBRID",
            "CRV",
            "STREAM",
            "CRX",
            "VIGOR",
            "ENS1",
            "ZRV",
            "GOLDWING",
            "LEGEND",
            "X-ADV 750",
            "ESN1  (EV)",
            "CB 1000 NEO CAFE PLUS",
            "ENP1",
            "INSIGHT (HYBIRD)",
            "HRV",
            "ODYSSEY",
            "ACCORD",
            "AFRICA TWIN",
            "MRV",
            "CBR 600 RR",
            "FORZA\xa0 NSS 750",
            "CIVIC",
            "CITY",
            "CROSSTOUR",
            "HRV - ELECTRIC",
            "FIT",
            "JAZZ",
            "Honda E",
            "CB 1100 RS",
            "CMX 1100 REBEL",
            "PASSPORT",
        },
        "HONGQI": {
            "E-M5",
            "HONGQI H5 FLAGSHIP",
            "H9 2.0T DELUXE",
            "HS5 COMFORTABLE 4*4",
            "HS3",
            "HS7",
            "OUSADO",
            "HS5",
            "OUSADO 2.0T AT LUXURY",
            "H5 1.8T LUXURY",
            "EHS9 FLAGSHIP",
            "H9",
            "E-QM5",
        },
        "HUMMER": {"HX", "HUMMER EV"},
        "HYUNDAI": {
            "KONA - 1.6L TURBO BASIC",
            "GALLOPER",
            "STARIA",
            "VELOSTER",
            "STARGAZER",
            "VERNA",
            "CRETA",
            "AZERA",
            "VERACRUZ - 5-SEATER",
            "GRAND CRETA PREMIUM",
            "Coupe",
            "Tuscon Hybrid",
            "Santa Fe",
            "ENTOURAGE",
            "TRAJET",
            "TIBURON",
            "LAFESTA",
            "i20",
            "VERACUZ",
            "COUNTY",
            "IONIQ",
            "VENUE",
            "GRAND SANTA FE - 2WD BASE",
            "EXCEL",
            "TERRACAN",
            "ACCENT",
            "SANTAFE HYBRID",
            "GETZ",
            "Palisade",
            "I10",
            "SONATA",
            "TUCSON",
            "Hyundai-Kona",
            "CENTINNIAL",
            "GRAND I10",
            "AVANTI",
            "GENESIS",
            "BONGO",
            "GRAND STAREX",
            "ELANTRA hybrid",
            "I30",
            "GRANDEUR",
            "ELANTRA",
            "I40",
            "MATRIX",
            "CONTINENTAL",
        },
        "INDIAN": {
            "SCOUT BOBBER ICON",
            "CHALLENGER LIMITED",
            "FTR1200 Z BLACK",
            "FTR",
            "ROADMASTER LIMITED",
            "CHALLENGER ELITE",
            "FTR1200Z R CARBON",
            "PURSUIT DARK HORSE W/PREM PACKAGE",
            "SCOUT",
            "CHIEFTAIN DARK HORSE ICON",
            "SCOUT ROGUE",
            "SUPER CHIEF LIMITED ABS",
            "CHIEFTAIN ELITE",
            "PURSUIT DARK HORSE",
            "FTR1200 RALLY TITINIUM METALLIC",
            "CHALLENGER DARK HORSE ICON",
            "SCOUT BOBBER TWENTY",
            "FTR1200 S WHITE SMOKE",
            "FTR1200 S MARROON METALLIC",
            "ROADMASTER",
            "CHIEF BOBBER DARK HORSE",
            "SCOUT BOBBER",
            "CHALLENGER DARK HORSE",
            "CHIEFTAIN LIMITED",
            "SCOUT ICON",
            "PURSUIT DARK HORSE ICON",
            "PURSUIT LIMITED ICON W/PREM PACKAGE",
            "CHALLENGER",
            "CHIEF DARK HORSE",
            "PURSUIT LIMITED",
            "ROADMASTER DARK HORSE",
            "SCOUT ROGUE ",
            "CHIEFTAIN DARK HORSE",
            "SPRINGFIELD DARK HORSE",
            "PURSUIT LIMITED W/PREM PACKAGE",
        },
        "INEOS": {"GRENADIER"},
        "INFINITY": {
            "Q60",
            "QX 50",
            "QX55",
            "I35/I30",
            "QX30",
            "FX 35",
            "QX70",
            "Q70",
            "EX",
            "Q30",
            "40Q",
            "M 45",
            "QX4",
            "EX 35",
            "QX60",
            "J30",
            "M-SERIES",
            "FX 50",
            "QX80",
            "QX 56",
            "Q50",
            "G 37",
            "G-SERIES",
            "FX37",
            "FX 45",
            "Q 45",
            "G 35",
            "JX-SERIES",
        },
        "JAC": {
            "S7",
            "TRACTOR",
            "JS4",
            "J5",
            "JAC S4",
            "T8",
            "JAC S7",
            "JS6",
            "EMPOW 1.5T GL",
            "M5",
            "SUNRAY",
            "J6",
            "MIXER",
            "J4",
            "JAC",
            "S6",
            "M4",
            "MDT",
            "J7",
            "M1",
            "S3",
        },
        "JAGUAR": {
            "F PACE",
            "XK",
            "XE",
            "XK8",
            "I-Pace",
            "XJ-SERIES",
            "XKR",
            "X-TYPE",
            "S-TYPE",
            "E PACE",
            "F-TYPE",
            "XF",
        },
        "JEEP": {
            "WAGONEER",
            "CHEROKEE",
            "LIBERTY",
            "WRANGLER-4XE  (ELECTRIC )",
            "WRANGLER",
            "GLADIATOR",
            "RENEGADE",
            "GRAND CHEROKEE",
            "Compas",
            "Patriot",
        },
        "JETOUR": {"X70", "X90", "X95", "DASHING", "T-2"},
        "JMC": {"JX1044"},
        "KAIYI": {"X7", "X3 PRO", "E5"},
        "KAWASAKI": {
            "NINJA H2 CARBON",
            "Z H2",
            "NINJA ZX-6R",
            "VERSYS 1000 SE",
            "Z1000",
            "Z900",
            "Z900RS CAFE",
            "NINJA VERSYS",
            "Z H2 SE",
            "W800",
            "NINJA ZX 10R",
            "NINJA H2 SX SE",
            "Z900RS SE",
            "NINJA H2 SX",
            "VERSYS 1000",
            "NINJA 1000 SX",
        },
        "KIA": {
            "K900",
            "EV6",
            "SOUL",
            "SHUMA",
            "NIRO",
            "K 4000G",
            "K5",
            "SPORTAGE",
            "K8",
            "K7",
            "SONET",
            "MOHAVE",
            "CADENZA",
            "PICANTO",
            "SEDONA",
            "QUORIS",
            "CARNIVAL",
            "REGAS",
            "SELTOS",
            "SEPHIA",
            "MORNING",
            "KOUP",
            "Pegas",
            "SOUL - 1.6L",
            "STINGER",
            "OPTIMA",
            "SORENTO",
            "K3",
            "CARENS",
            "SPECTRA",
            "CERATO",
            "KONA",
            "FORTE",
            "BONGO",
            "TELLURIDE",
            "RIO",
        },
        "KOENIGSEGG": {"AGERA", "CCX"},
        "KTM": {"1290 SUPER ADVENTURE", "RC 200"},
        "LAMBORGHINI": {
            "HURACAN",
            "HURACAN - SPYDER",
            "GALLARDO",
            "MARCIELAGO",
            "AVENTADOR",
            "URUS",
        },
        "LANDROVER": {
            "VELAR - 2.0T HSE",
            "NEW DISCOVERY SPORT",
            "SUPERCHARGED",
            "LR2",
            "VOGUE",
            "RANGE ROVER",
            "LR3",
            "DISCOVERY - FIRST EDITION",
            "AUTOBIOGRAPHY",
            "FREELANDER",
            "EVOQUE",
            "LR4",
            "DEFENDER",
            "HSE",
        },
        "LEXUS": {
            "UX H",
            "GS SERIES",
            "LEXUS GX 460",
            "LS SERIES",
            "IS C",
            "NX 300",
            "RX",
            "RC SERIES",
            "LFA",
            "IS F",
            "SC",
            "LEXUS NX 200",
            "IS 300",
            "GX SERIES",
            "LEXUS IS 350",
            "LEXUS RX 450",
            "INVADER EDITION",
            "CT SERIES",
            "IS SERIES",
            "ES SERIES",
            "LC SERIES",
            "LX SERIES",
            "LEXUS 250",
            "CT200",
            "LEXUS IS 200",
        },
        "LINCOLN": {
            "NAVIGATOR",
            "MKX",
            "Corsair",
            "TOWN CAR",
            "LINCOLN LS",
            "AVIATOR",
            "MKC",
            "MKS",
            "MKZ",
            "ZEPHYR",
            "MKT",
            "NAUTILUS",
            "CONTINENTAL",
        },
        "LOTUS": {
            "EXIGE",
            "ESPRIT",
            "EVORA - 410SC SPORT",
            "EMIRA V6",
            "ELISE",
            "LOTUS",
            "EVORA",
            "ELAN",
            "EVORA - 400SC",
            "ELETRE S",
        },
        "Luxgen": {"7 SUV", "7 MPV", "U6", "U7"},
        "MAHINDRA": {"Scorpio"},
        "MASERATI": {
            "GRAN CABRIO",
            "GHIBLI",
            "LEVANTE",
            "MC 20",
            "GRAN TURISMO",
            "COUPE",
            "QUATTRAPORTE",
            "Spider",
            "GRECALE GT HYBRID",
            "LEVANTE GT HYBRID",
        },
        "MAYBACH": {"S680", "57S"},
        "MAZDA": {
            "CX5",
            "MAZDA 2",
            "CX3",
            "COUPE",
            "CX9",
            "PORTEGE",
            "2",
            "CX 7",
            "CX30",
            "B-SERIES",
            "929",
            "CX90",
            "TRIBUTE",
            "CX 60",
            "626",
            "323",
            "MAZDA 6",
            "MX5",
            "RX8",
            "NAVAJO",
            "MAZDA 3 EVOLVE",
            "MIATA",
            "MPV",
            "CX 9",
            "MAZDA 3",
        },
        "MCLAREN": {
            "600LT",
            "570S",
            "675LT",
            "650S",
            "MP4",
            "675LT - SPIDER",
            "540C - COUPE",
            "720S",
            "SENNA",
            "570GT - COUPE",
            "P1",
            "ARTURA",
        },
        "MERCEDES BENZ": {
            "B 160",
            "CLS-CLASS",
            "AMG GT - L",
            "CL 500",
            "EQB",
            "GLE 350",
            "GLB",
            "GLA 35",
            "ML 350",
            "EQE",
            "GLK CLASS",
            "CLK-CLASS",
            "GL CLASS",
            "CLC-CLASS",
            "CL-CLASS",
            "CL55",
            "A CLASS",
            "S-CLASS",
            "SL-CLASS",
            "CLE 200 COUPE",
            "SLK-CLASS",
            "EQA",
            "GL63",
            "CL 63",
            "GLS 450",
            "SLC-CLASS - SLC 200",
            "C-CLASS",
            "EQS",
            "R-CLASS",
            "M CLASS",
            "GT 4-DOOR COUPE",
            "EQC",
            "G-CLASS",
            "CL 600",
            "CLA",
            "E-CLASS",
            "MERCEDES C43 AMG",
        },
        "MG": {"ZS EV", "RX5", "MG ZS", "HS PHEV", "7", "T60", "GT", "MG 5"},
        "MINI COOPER": {
            "PACEMAN - S",
            "COUNTRYMAN - S",
            "MINI E",
            "HATCH COOPER",
            "COOPER CABRIO",
            "CLUBMAN",
            "COOPER S CABRIO",
            "CLUBMAN - S",
            "COUNTRYMAN",
            "COOPER S",
            "Countryman E",
            "COOPER - S",
            "ROADSTER",
            "COOPER",
            "JOHN COOPER WORK",
            "PACEMAN",
        },
        "MITSUBISHI": {
            "LANCER",
            "DIAMONTE",
            "MIRAGE",
            "NATIVA",
            "Xpander",
            "RVR",
            "ASX",
            "AIRTREK PIONEER",
            "MONTERO",
            "PAJERO",
            "ECLIPSE",
            "OUTLANDER",
            "ATTRAGE",
            "COLT",
        },
        "MORRIS GARAGES": {
            "HS",
            "MG - 3",
            "MG-MG ZS",
            "MG 550",
            "MG ONE",
            "MG 750",
            "MG 350",
            "MG - 360",
            "MG HS",
            "MG-RX8",
            "WHALE",
            "MG-RX5",
            "MG 5",
            "MG - G7",
            "MG 6",
            "MG - GS (COMFORTABLE 4WD)",
        },
        "NISSAN": {
            "PATROL",
            "QUEST",
            "Qashqai",
            "ALTIMA",
            "SUNNY",
            "ARMADA",
            "TITAN",
            "370Z",
            "Z",
            "Xtera",
            "SENTRA",
            "S130",
            "LEAF",
            "Ariya  EV",
            "MAXIMA",
            "JUKE",
            "GTR",
            "TERRA",
            "350Z",
            "MICRA",
            "X-TRAIL",
            "TIIDA",
            "TERRANO",
            "KICKS",
            "300ZX",
            "MURANO",
            "PATHFINDER",
        },
        "OPEL": {
            "SIGNUM",
            "VECTRA",
            "ANTARA",
            "MOKKA",
            "VITA",
            "ASTRA",
            "CROSSLAND",
            "ADAM",
            "CORSA",
            "CASCADA",
            "GRANDLAND",
            "OMEGA",
            "INSIGNIA",
            "ZAFIRA",
            "MERIVA",
            "KADETT",
        },
        "Pagani": {"HUAYRA"},
        "PEUGEOT": {
            "206",
            "308",
            "5008",
            "207 - CC",
            "2008 - ACTIVE",
            "5008 - GT LINE",
            "407 - COUPE",
            "508",
            "5008 - ALLURE",
            "407",
            "308 - ACTIVE",
            "5008 - ACTIVE",
            "408 - SEDAN",
            "301",
            "408",
            "RIFTER",
            "307",
            "3008 - ACTIVE",
            "3008",
            "208",
            "Landtrek",
            "EXPERT",
            "607",
            "206 GT",
            "504/5",
        },
        "POLARIS": {
            "SLINGSHOT R AUTOMATIC",
            "SLINGSHOT R LE MANUAL",
            "SLINGSHOT",
            "RZR PRO -ULTIMATE",
        },
        "POLESTAR": {"POLESTAR", "Polestar 2"},
        "PORSCHE": {
            "E TRON RS",
            "968",
            "CAYENNE/S/TURBO",
            "918 - SPYDER",
            "BOXTER",
            "GEMBALLA-EDITION",
            "TARGA 4 GTS",
            "MACAN",
            "TAYCAN",
            "911",
            "CARRERA",
            "PANAMERA - 4",
            "SPYDER 718",
            "Cayman",
            "944",
        },
        "RABDAN": {"RABDAN ONE"},
        "RAM": {"1500 - CREW", "1200"},
        "RANGE ROVER": {
            "DISCOVERY SPORT",
            "SPORT",
            "VELAR",
            "RANGE ROVER SPORT",
            "EVOQUE",
            "LR4",
            "HSE",
            "AUTO BIOGRAPHY",
        },
        "RENAULT": {
            "VEL SATIS",
            "ZOE",
            "K440 P8X4",
            "SYMBOL",
            "FLUENCE",
            "LOGAN",
            "DUSTER",
            "CLIO",
            "TWINGO",
            "ESCAPE",
            "TWIZY",
            "MASTER L1 H1",
            "SANDERO",
            "C380 P 6X4",
            "RENUALT  TALISMAN",
            "SCENIC",
            "TRAFIC",
            "KOLEOS",
            "EXPRESS EX1",
            "CAPTUR",
            "TALISMAN - 1.6T",
            "SAFRANE",
            "LAGUNA",
            "MEGAN",
        },
        "RIVIAN": {"R1S"},
        "ROLLS-ROYCE": {
            "CULLINAN",
            "PHANTOM",
            "GHOST",
            "Phantom Drop-Head",
            "SPECTRE",
            "DAWN",
            "SILVER-SPUR",
            "SPECTURE",
            "PHANTOM - DROPHEAD COUPE",
            "PHANTOM - EWB",
            "WRAITH",
        },
        "ROX": {"ROX 1"},
        "SAAB": {
            "9-3 S.SEDAN",
            "9-5 SEDAN",
            "41885",
            "9-3 S.WAGON",
            "9-3 S.CONVERT",
            "9-7 X",
            "900",
            "9000",
            "9-2X",
            "41887",
        },
        "SEAT": {"Altea", "IBIZA", "EXEO", "CORDOBA", "TOLEDO", "Leon Turbo"},
        "SERES": {"SERES 7", "SERES 5"},
        "SKODA": {
            "YETI - 1.8L AMBITION",
            "Superb",
            "SUPERB - 3.6 SEDAN",
            "KAMIQ",
            "KODIAQ - 2.0T",
            "SUPERB - 2.0T",
            "FABIA - 1.4L RS",
            "FABIA - 1.6L",
            "SCALA",
            "ROOMSTER",
            "Octavia",
            "KUSHAQ",
            "OCTAVIA - AMBITION 1.4 TSI",
            "YETI - 1.4L ACTIVE",
            "OCTAVIA - ELEGANCE 1.4 TSI",
            "KODIAQ",
            "YETI - 1.4L CITY",
            "Karoq",
            "KODIAQ - 1.4T",
            "Fabia",
        },
        "SKYWELL": {"ET5"},
        "SMART": {"SMART", "SMART CABRIOLET", "ROADSTAR"},
        "SOUEAST": {"DX5", "DX3", "DX7"},
        "SUBARU": {
            "B9 TRIBECA",
            "FORESTER",
            "LEGACY",
            "ASCENT",
            "BRZ - MANUAL",
            "OUTBACK",
            "CROSSTREK",
            "XV",
            "BRZ - AUTO",
            "OUTBACK - 2.5L",
            "WRX",
            "OUTBACK - 3.6L",
            "BRZ",
            "IMPREZA - WRX",
            "IMPREZA WRX",
        },
        "SUZUKI": {
            "GSX1300R",
            "SPRESSO",
            "SX4",
            "DZIRE",
            "LIANA",
            "FRONX",
            "JIMNY",
            "Vitara",
            "Jimmy",
            "SUZUKI JIMNY",
            "KIZASHI",
            "SWIFT",
            "EECO",
            "CIAZ",
            "GRAND VITARA",
            "CELERIO",
            "ALTO",
            "ERTIGA",
            "XL 7",
            "BALENO",
            "HAYABUSA GSX",
            "Ignis",
        },
        "TESLA": {
            "TESLA S",
            "Model S",
            "Model 3",
            "TESLA S90D",
            "Tesla 3",
            "Model Y",
            "Model X",
        },
        "TOYOTA": {
            "INNOVA",
            "Prado",
            "PRIUS",
            "CORONA",
            "YARIS",
            "BZ4X",
            "PREVIA",
            "RAIZE",
            "CHR",
            "SIENNA",
            "HIGHLANDER",
            "86",
            "YARIS - 1.3 SE",
            "AVANZA",
            "GRANVIA",
            "URBAN CRUISER",
            "AURION",
            "SUPRA",
            "TERCEL",
            "AVALON",
            "ALPHARD",
            "RAV4 Hybrid",
            "CROWN",
            "CAMRY",
            "RUSH",
            "4 Runner",
            "FORTUNER",
            "MIRAI",
            "AVENSIS",
            "RAV4",
            "LAND CRUISER PICKUP",
            "FJ CRUISER",
            "HIGHLANDER-HYBRID",
            "Camry Hybrid",
            "COROLLA",
            "SEQUOIA",
            "TOYOTA RUSH",
            "CROSS -HYB",
            "VELOZ",
            "IQ",
        },
        "VOLKSWAGEN": {
            "ARTEON - 2.0 TSI ELEGANCE",
            "CROZZ",
            "SHARAN",
            "PASSAT",
            "BEETLE - BEETLE",
            "TOUAREG",
            "BEETLE",
            "GOLF",
            "POLO",
            "Eos",
            "GTI",
            "TIGUAN",
            "ATLAS",
            "TERAMONT",
            "CC",
            "Jetta",
            "BORA",
            "TROC",
            "AMAROK",
            "TOURAN",
        },
        "VOLVO": {
            "XC60 HYBRID",
            "C30",
            "XC90 HYBRID",
            "XC 40 - T5",
            "S MODEL",
            "XC-60",
            "C40",
            "V-CLASS",
            "C 70",
        },
        "YAMAHA": {
            "MT09",
            "YZF R7",
            "MT03",
            "TRACER 900",
            "MT-10",
            "R1M",
            "MT07",
            "R7",
            "TMAX",
            "R1",
        },
        "ZEEKR": {
            "001 ME 100KW AWD",
            "X YOU 66KW",
            "001 YOU 100KW AWD",
            "X ME 66KW",
            "R001",
            "001 WE 100KW RWD",
        },
        "ZOYTE": {
            "ZOYTE- X7",
            "ZOYTE- T 700",
            "ZOYTE- Z700",
            "ZOYTE- T 500",
            "ZOYTE- A16",
            "ZOYTE- X5",
            "ZOYTE- SR9",
            "ZOYTE- T 600",
            "ZOYTE- T 800",
            "ZOYTE- E100",
            "ZOYTE- SR7",
            "ZOYTE- T 300",
            "ZOYTE- B21",
            "ZOYTE- E200",
        },
    }

    return VEHICLES_MASTER


def fetch_vehicle_db():
    engine = get_engine()
    session = sessionmaker(bind=engine)()

    table_name = get_env_or_default(
        "3X1_VEHICLE_MAKE_MODEL_TABLE", "vehicle_make_and_models"
    )

    metadata = MetaData()
    vehicle_make_model_table = Table(table_name, metadata, autoload_with=engine)

    try:
        query = select(
            vehicle_make_model_table.c.vehicle_make,
            vehicle_make_model_table.c.vehicle_model,
        )
        results = session.execute(query).fetchall()
        vehicle_make_models = defaultdict(set)
        for row in results:
            vehicle_make, vehicle_model = row
            vehicle_make_models[vehicle_make].add(vehicle_model)
        logger.info("Fetched vehicle info from database.....")
        return dict(vehicle_make_models)
    finally:
        session.close()
        engine.dispose()


def log_application_update_call_3x1(
    channel_id, stage, stage_input, stage_remarks, request_id
):
    from core.utils.tracker import TrackerStore
    tenant = os.getenv("TENANT", "dib")
    table_name = get_env_or_default(
        "3X1_UPDATE_APPLICATION_LOG_TABLE", "update_application_log"
    )

    engine = get_engine()
    session = sessionmaker(bind=engine)()
    metadata = MetaData()
    update_application_log_table = Table(table_name, metadata, autoload_with=engine)

    row_data = {
        "stage": stage,
        "stage_input": stage_input,
        "stage_remarks": stage_remarks,
        "timestamp": datetime.now(),
        "rmn": channel_id,
        "request_id": request_id,
        "transaction_id": TrackerStore.get_slot(TENANT,channel_id,"slot_transaction_id"),
        "user_session_id": cache.get(f"session_{tenant}_whatsapprcm_{channel_id}"),
    }
    try:

        query = insert(update_application_log_table).values(**row_data)
        session.execute(query)
        session.commit()

        logger.info(f"Wrote to table {table_name} with data {row_data}")
    except Exception as e:
        logger.error(f"Failed to write log to table {e}")
    finally:
        session.close()
        engine.dispose()
    pass


def set_3x1_vehicles_in_slots():
    vehicle_make = []
    VEHICLES_MASTER = fetch_vehicle_db()
    i = 0
    for vehicle, data in VEHICLES_MASTER.items():
        i += 1
        vehicle_make.append({"id": str(i), "title": vehicle})

    return vehicle_make, VEHICLES_MASTER


countires_dict = {
    "United Arab Emirates": {
        "code": "AE",
        "country_id": "1",
        "emirate_id": "",
        "area_id": "",
    },
    "India": {"code": "IN", "country_id": "31", "emirate_id": "128", "area_id": "115"},
    "Egypt": {"code": "EG", "country_id": "10", "emirate_id": "107", "area_id": "94"},
    "Philippines": {
        "code": "PH",
        "country_id": "81",
        "emirate_id": "178",
        "area_id": "165",
    },
    "Pakistan": {
        "code": "PK",
        "country_id": "32",
        "emirate_id": "129",
        "area_id": "116",
    },
    "Afghanistan": {
        "code": "AF",
        "country_id": "85",
        "emirate_id": "182",
        "area_id": "169",
    },
    "Albania": {
        "code": "AL",
        "country_id": "98",
        "emirate_id": "194",
        "area_id": "194",
    },
    "Algeria": {
        "code": "DZ",
        "country_id": "18",
        "emirate_id": "115",
        "area_id": "102",
    },
    "Andorra": {
        "code": "AD",
        "country_id": "100",
        "emirate_id": "196",
        "area_id": "196",
    },
    "Angola": {"code": "AO", "country_id": "25", "emirate_id": "122", "area_id": "109"},
    "Antigua and Barbuda": {
        "code": "AG",
        "country_id": "103",
        "emirate_id": "199",
        "area_id": "199",
    },
    "Argentina": {
        "code": "AR",
        "country_id": "104",
        "emirate_id": "200",
        "area_id": "200",
    },
    "Armenia": {
        "code": "AM",
        "country_id": "105",
        "emirate_id": "201",
        "area_id": "201",
    },
    "Australia": {
        "code": "AU",
        "country_id": "82",
        "emirate_id": "179",
        "area_id": "166",
    },
    "Austria": {
        "code": "AT",
        "country_id": "61",
        "emirate_id": "158",
        "area_id": "145",
    },
    "Azerbaijan": {
        "code": "AZ",
        "country_id": "92",
        "emirate_id": "189",
        "area_id": "176",
    },
    "Bahamas": {
        "code": "BS",
        "country_id": "107",
        "emirate_id": "203",
        "area_id": "203",
    },
    "Bahrain": {"code": "BH", "country_id": "5", "emirate_id": "102", "area_id": "89"},
    "Bangladesh": {
        "code": "BD",
        "country_id": "34",
        "emirate_id": "131",
        "area_id": "118",
    },
    "Barbados": {
        "code": "BB",
        "country_id": "108",
        "emirate_id": "204",
        "area_id": "204",
    },
    "Belarus": {
        "code": "BY",
        "country_id": "109",
        "emirate_id": "205",
        "area_id": "205",
    },
    "Belgium": {
        "code": "BE",
        "country_id": "44",
        "emirate_id": "141",
        "area_id": "128",
    },
    "Belize": {
        "code": "BZ",
        "country_id": "110",
        "emirate_id": "206",
        "area_id": "206",
    },
    "Benin": {"code": "BJ", "country_id": "111", "emirate_id": "207", "area_id": "207"},
    "Bhutan": {
        "code": "BT",
        "country_id": "113",
        "emirate_id": "209",
        "area_id": "209",
    },
    "Bolivia": {
        "code": "BO",
        "country_id": "114",
        "emirate_id": "210",
        "area_id": "210",
    },
    "Bosnia and Herzegovina": {
        "code": "BA",
        "country_id": "115",
        "emirate_id": "211",
        "area_id": "211",
    },
    "Botswana": {
        "code": "BW",
        "country_id": "116",
        "emirate_id": "212",
        "area_id": "212",
    },
    "Brazil": {"code": "BR", "country_id": "72", "emirate_id": "169", "area_id": "156"},
    "Brunei": {"code": "BN", "country_id": "38", "emirate_id": "135", "area_id": "122"},
    "Bulgaria": {
        "code": "BG",
        "country_id": "64",
        "emirate_id": "161",
        "area_id": "148",
    },
    "Burkina Faso": {
        "code": "BF",
        "country_id": "119",
        "emirate_id": "215",
        "area_id": "215",
    },
    "Burundi": {
        "code": "BI",
        "country_id": "120",
        "emirate_id": "216",
        "area_id": "216",
    },
    "Cambodia": {
        "code": "KH",
        "country_id": "121",
        "emirate_id": "217",
        "area_id": "217",
    },
    "Cameroon": {
        "code": "CM",
        "country_id": "122",
        "emirate_id": "218",
        "area_id": "218",
    },
    "Canada": {"code": "CA", "country_id": "67", "emirate_id": "164", "area_id": "151"},
    "CAPE VERDE": {
        "code": "CV",
        "country_id": "123",
        "emirate_id": "219",
        "area_id": "219",
    },
    "Central African Republic": {
        "code": "CF",
        "country_id": "125",
        "emirate_id": "221",
        "area_id": "221",
    },
    "Chad": {"code": "TD", "country_id": "126", "emirate_id": "222", "area_id": "222"},
    "Chile": {"code": "CL", "country_id": "73", "emirate_id": "170", "area_id": "157"},
    "China": {"code": "CN", "country_id": "79", "emirate_id": "176", "area_id": "163"},
    "Colombia": {
        "code": "CO",
        "country_id": "70",
        "emirate_id": "167",
        "area_id": "154",
    },
    "Comoros": {
        "code": "KM",
        "country_id": "130",
        "emirate_id": "226",
        "area_id": "226",
    },
    "Congo": {"code": "CG", "country_id": "131", "emirate_id": "227", "area_id": "227"},
    "Costa Rica": {
        "code": "CR",
        "country_id": "133",
        "emirate_id": "229",
        "area_id": "229",
    },
    "COTE D IVOIRE": {
        "code": "CI",
        "country_id": "134",
        "emirate_id": "230",
        "area_id": "230",
    },
    "Croatia": {
        "code": "HR",
        "country_id": "58",
        "emirate_id": "155",
        "area_id": "142",
    },
    "Cuba": {"code": "CU", "country_id": "135", "emirate_id": "231", "area_id": "231"},
    "Cyprus": {
        "code": "CY",
        "country_id": "136",
        "emirate_id": "232",
        "area_id": "232",
    },
    "CZECH REPUBLIC": {
        "code": "CZ",
        "country_id": "60",
        "emirate_id": "157",
        "area_id": "144",
    },
    "Denmark": {
        "code": "DK",
        "country_id": "53",
        "emirate_id": "150",
        "area_id": "137",
    },
    "Djibouti": {
        "code": "DJ",
        "country_id": "96",
        "emirate_id": "193",
        "area_id": "180",
    },
    "Dominica": {
        "code": "DM",
        "country_id": "137",
        "emirate_id": "233",
        "area_id": "233",
    },
    "Dominican Republic": {
        "code": "DO",
        "country_id": "138",
        "emirate_id": "234",
        "area_id": "234",
    },
    "EAST TIMOR": {
        "code": "TP",
        "country_id": "139",
        "emirate_id": "235",
        "area_id": "235",
    },
    "Ecuador": {
        "code": "EC",
        "country_id": "140",
        "emirate_id": "236",
        "area_id": "236",
    },
    "El Salvador": {
        "code": "SV",
        "country_id": "141",
        "emirate_id": "237",
        "area_id": "237",
    },
    "Equatorial Guinea": {
        "code": "GQ",
        "country_id": "142",
        "emirate_id": "238",
        "area_id": "238",
    },
    "Eritrea": {"code": "ER", "country_id": "12", "emirate_id": "109", "area_id": "96"},
    "Estonia": {
        "code": "EE",
        "country_id": "143",
        "emirate_id": "239",
        "area_id": "239",
    },
    "Ethiopia": {
        "code": "ET",
        "country_id": "20",
        "emirate_id": "117",
        "area_id": "104",
    },
    "FIJI ISLAND": {
        "code": "FJ",
        "country_id": "84",
        "emirate_id": "181",
        "area_id": "168",
    },
    "Finland": {
        "code": "FI",
        "country_id": "56",
        "emirate_id": "153",
        "area_id": "140",
    },
    "France": {"code": "FR", "country_id": "45", "emirate_id": "142", "area_id": "129"},
    "Gabon": {"code": "GA", "country_id": "149", "emirate_id": "245", "area_id": "245"},
    "Gambia": {
        "code": "GM",
        "country_id": "150",
        "emirate_id": "246",
        "area_id": "246",
    },
    "Georgia": {
        "code": "GE",
        "country_id": "151",
        "emirate_id": "247",
        "area_id": "247",
    },
    "Germany": {
        "code": "DE",
        "country_id": "57",
        "emirate_id": "154",
        "area_id": "141",
    },
    "Ghana": {"code": "GH", "country_id": "152", "emirate_id": "248", "area_id": "248"},
    "Greece": {"code": "GR", "country_id": "51", "emirate_id": "148", "area_id": "135"},
    "Grenada": {
        "code": "GD",
        "country_id": "155",
        "emirate_id": "251",
        "area_id": "251",
    },
    "Guatemala": {
        "code": "GT",
        "country_id": "158",
        "emirate_id": "254",
        "area_id": "254",
    },
    "Guinea": {
        "code": "GN",
        "country_id": "160",
        "emirate_id": "256",
        "area_id": "256",
    },
    "Guinea-Bissau": {
        "code": "GW",
        "country_id": "161",
        "emirate_id": "257",
        "area_id": "257",
    },
    "Guyana": {
        "code": "GY",
        "country_id": "162",
        "emirate_id": "258",
        "area_id": "258",
    },
    "Haiti": {"code": "HT", "country_id": "163", "emirate_id": "259", "area_id": "259"},
    "Honduras": {
        "code": "HN",
        "country_id": "166",
        "emirate_id": "262",
        "area_id": "262",
    },
    "HONG KONG": {
        "code": "HK",
        "country_id": "78",
        "emirate_id": "175",
        "area_id": "162",
    },
    "Hungary": {
        "code": "HU",
        "country_id": "62",
        "emirate_id": "159",
        "area_id": "146",
    },
    "Iceland": {
        "code": "IS",
        "country_id": "167",
        "emirate_id": "263",
        "area_id": "263",
    },
    "Indonesia": {
        "code": "ID",
        "country_id": "39",
        "emirate_id": "136",
        "area_id": "123",
    },
    "Iran": {"code": "IR", "country_id": "7", "emirate_id": "104", "area_id": "91"},
    "Iraq": {"code": "IQ", "country_id": "8", "emirate_id": "105", "area_id": "92"},
    "Ireland": {
        "code": "IE",
        "country_id": "42",
        "emirate_id": "139",
        "area_id": "126",
    },
    "Israel": {
        "code": "IL",
        "country_id": "169",
        "emirate_id": "265",
        "area_id": "265",
    },
    "Italy": {"code": "IT", "country_id": "49", "emirate_id": "146", "area_id": "133"},
    "Jamaica": {
        "code": "JM",
        "country_id": "69",
        "emirate_id": "166",
        "area_id": "153",
    },
    "Japan": {"code": "JP", "country_id": "75", "emirate_id": "172", "area_id": "159"},
    "Jordan": {"code": "JO", "country_id": "13", "emirate_id": "110", "area_id": "97"},
    "KAZAKHISTAN": {
        "code": "KZ",
        "country_id": "89",
        "emirate_id": "186",
        "area_id": "173",
    },
    "Kenya": {"code": "KE", "country_id": "23", "emirate_id": "120", "area_id": "107"},
    "Kiribati": {
        "code": "KI",
        "country_id": "171",
        "emirate_id": "267",
        "area_id": "267",
    },
    "Korea": {"code": "KR", "country_id": "76", "emirate_id": "173", "area_id": "160"},
    "Kuwait": {"code": "KW", "country_id": "3", "emirate_id": "100", "area_id": "87"},
    "Kyrgyzstan": {
        "code": "KG",
        "country_id": "93",
        "emirate_id": "190",
        "area_id": "177",
    },
    "LAO PEOPLES DEM.REPUBLIC": {
        "code": "LA",
        "country_id": "172",
        "emirate_id": "268",
        "area_id": "268",
    },
    "Latvia": {
        "code": "LV",
        "country_id": "173",
        "emirate_id": "269",
        "area_id": "269",
    },
    "Lebanon": {
        "code": "LB",
        "country_id": "30",
        "emirate_id": "127",
        "area_id": "114",
    },
    "Lesotho": {
        "code": "LS",
        "country_id": "174",
        "emirate_id": "270",
        "area_id": "270",
    },
    "Liberia": {
        "code": "LR",
        "country_id": "175",
        "emirate_id": "271",
        "area_id": "271",
    },
    "Libya": {"code": "LY", "country_id": "15", "emirate_id": "112", "area_id": "99"},
    "Liechtenstein": {
        "code": "LI",
        "country_id": "176",
        "emirate_id": "272",
        "area_id": "272",
    },
    "Lithuania": {
        "code": "LT",
        "country_id": "177",
        "emirate_id": "273",
        "area_id": "273",
    },
    "Luxembourg": {
        "code": "LU",
        "country_id": "178",
        "emirate_id": "274",
        "area_id": "274",
    },
    "MACEDONIA": {
        "code": "MK",
        "country_id": "246",
        "emirate_id": "340",
        "area_id": "340",
    },
    "Madagascar": {
        "code": "MG",
        "country_id": "180",
        "emirate_id": "276",
        "area_id": "276",
    },
    "Malawi": {
        "code": "MW",
        "country_id": "181",
        "emirate_id": "277",
        "area_id": "277",
    },
    "Malaysia": {
        "code": "MY",
        "country_id": "37",
        "emirate_id": "134",
        "area_id": "121",
    },
    "Maldives": {
        "code": "MV",
        "country_id": "182",
        "emirate_id": "278",
        "area_id": "278",
    },
    "Mali": {"code": "ML", "country_id": "28", "emirate_id": "125", "area_id": "112"},
    "Malta": {"code": "MT", "country_id": "183", "emirate_id": "279", "area_id": "279"},
    "Marshall Islands": {
        "code": "MH",
        "country_id": "184",
        "emirate_id": "280",
        "area_id": "280",
    },
    "Mauritania": {
        "code": "MR",
        "country_id": "86",
        "emirate_id": "183",
        "area_id": "170",
    },
    "Mauritius": {
        "code": "MU",
        "country_id": "186",
        "emirate_id": "282",
        "area_id": "282",
    },
    "Micronesia (Federated States)": {
        "code": "FM",
        "country_id": "188",
        "emirate_id": "284",
        "area_id": "284",
    },
    "Mexico": {"code": "MX", "country_id": "68", "emirate_id": "165", "area_id": "152"},
    "MOLDOVA-REPUBLIC OF": {
        "code": "MD",
        "country_id": "189",
        "emirate_id": "285",
        "area_id": "285",
    },
    "Monaco": {
        "code": "MC",
        "country_id": "190",
        "emirate_id": "286",
        "area_id": "286",
    },
    "Mongolia": {
        "code": "MN",
        "country_id": "80",
        "emirate_id": "177",
        "area_id": "164",
    },
    "Montenegro": {
        "code": "ME",
        "country_id": "253",
        "emirate_id": "342",
        "area_id": "349",
    },
    "Morocco": {
        "code": "MA",
        "country_id": "17",
        "emirate_id": "114",
        "area_id": "101",
    },
    "Mozambique": {
        "code": "MZ",
        "country_id": "192",
        "emirate_id": "288",
        "area_id": "288",
    },
    "Myanmar": {
        "code": "MM",
        "country_id": "35",
        "emirate_id": "132",
        "area_id": "119",
    },
    "Namibia": {
        "code": "NA",
        "country_id": "193",
        "emirate_id": "289",
        "area_id": "289",
    },
    "Nauru": {"code": "NR", "country_id": "194", "emirate_id": "290", "area_id": "290"},
    "Nepal": {"code": "NP", "country_id": "195", "emirate_id": "291", "area_id": "291"},
    "Netherlands": {
        "code": "NL",
        "country_id": "43",
        "emirate_id": "140",
        "area_id": "127",
    },
    "New Zealand": {
        "code": "NZ",
        "country_id": "83",
        "emirate_id": "180",
        "area_id": "167",
    },
    "Nicaragua": {
        "code": "NI",
        "country_id": "198",
        "emirate_id": "294",
        "area_id": "294",
    },
    "Niger": {"code": "NE", "country_id": "199", "emirate_id": "295", "area_id": "295"},
    "Nigeria": {
        "code": "NG",
        "country_id": "19",
        "emirate_id": "116",
        "area_id": "103",
    },
    "Norway": {"code": "NO", "country_id": "54", "emirate_id": "151", "area_id": "138"},
    "Oman": {"code": "OM", "country_id": "4", "emirate_id": "101", "area_id": "88"},
    "Palau": {"code": "PW", "country_id": "204", "emirate_id": "299", "area_id": "299"},
    "PALESTENIAN": {
        "code": "PS",
        "country_id": "29",
        "emirate_id": "126",
        "area_id": "113",
    },
    "Panama": {
        "code": "PA",
        "country_id": "205",
        "emirate_id": "300",
        "area_id": "300",
    },
    "PAPUA NEW GUINEA": {
        "code": "PG",
        "country_id": "207",
        "emirate_id": "302",
        "area_id": "302",
    },
    "Paraguay": {
        "code": "PY",
        "country_id": "208",
        "emirate_id": "303",
        "area_id": "303",
    },
    "Peru": {"code": "PE", "country_id": "71", "emirate_id": "168", "area_id": "155"},
    "Poland": {"code": "PL", "country_id": "59", "emirate_id": "156", "area_id": "143"},
    "Portugal": {
        "code": "PT",
        "country_id": "47",
        "emirate_id": "144",
        "area_id": "131",
    },
    "Qatar": {"code": "QA", "country_id": "2", "emirate_id": "14", "area_id": "181"},
    "REPUBLIC OF SERBIA": {
        "code": "RS",
        "country_id": "250",
        "emirate_id": "341",
        "area_id": "348",
    },
    "Romania": {
        "code": "RO",
        "country_id": "63",
        "emirate_id": "160",
        "area_id": "147",
    },
    "Russia": {"code": "RU", "country_id": "65", "emirate_id": "162", "area_id": "149"},
    "Rwanda": {
        "code": "RW",
        "country_id": "213",
        "emirate_id": "307",
        "area_id": "307",
    },
    "Saint Kitts and Nevis": {
        "code": "KN",
        "country_id": "215",
        "emirate_id": "309",
        "area_id": "309",
    },
    "Saint Lucia": {
        "code": "LC",
        "country_id": "216",
        "emirate_id": "310",
        "area_id": "310",
    },
    "SAINT VINCENT AND GRENADINES": {
        "code": "VC",
        "country_id": "217",
        "emirate_id": "311",
        "area_id": "311",
    },
    "Samoa": {"code": "WS", "country_id": "218", "emirate_id": "312", "area_id": "312"},
    "San Marino": {
        "code": "SM",
        "country_id": "219",
        "emirate_id": "313",
        "area_id": "313",
    },
    "SAO TOME AND PRINCIPE": {
        "code": "ST",
        "country_id": "220",
        "emirate_id": "314",
        "area_id": "314",
    },
    "Saudi Arabia": {
        "code": "SA",
        "country_id": "6",
        "emirate_id": "103",
        "area_id": "90",
    },
    "Senegal": {
        "code": "SN",
        "country_id": "221",
        "emirate_id": "315",
        "area_id": "315",
    },
    "Seychelles": {
        "code": "SC",
        "country_id": "222",
        "emirate_id": "316",
        "area_id": "316",
    },
    "Sierra Leone": {
        "code": "SL",
        "country_id": "223",
        "emirate_id": "317",
        "area_id": "317",
    },
    "Singapore": {
        "code": "SG",
        "country_id": "36",
        "emirate_id": "133",
        "area_id": "120",
    },
    "Slovakia": {
        "code": "SK",
        "country_id": "224",
        "emirate_id": "318",
        "area_id": "318",
    },
    "Slovenia": {
        "code": "SI",
        "country_id": "225",
        "emirate_id": "319",
        "area_id": "319",
    },
    "Solomon Islands": {
        "code": "SB",
        "country_id": "226",
        "emirate_id": "320",
        "area_id": "320",
    },
    "Somalia": {
        "code": "SO",
        "country_id": "21",
        "emirate_id": "118",
        "area_id": "105",
    },
    "South Africa": {
        "code": "ZA",
        "country_id": "227",
        "emirate_id": "321",
        "area_id": "321",
    },
    "Sudan": {"code": "SS", "country_id": "14", "emirate_id": "111", "area_id": "98"},
    "Spain": {"code": "ES", "country_id": "48", "emirate_id": "145", "area_id": "132"},
    "Srilanka": {
        "code": "LK",
        "country_id": "33",
        "emirate_id": "130",
        "area_id": "117",
    },
    "Suriname": {
        "code": "SR",
        "country_id": "229",
        "emirate_id": "323",
        "area_id": "323",
    },
    "Sweden": {"code": "SE", "country_id": "55", "emirate_id": "152", "area_id": "139"},
    "Switzerland": {
        "code": "CH",
        "country_id": "46",
        "emirate_id": "143",
        "area_id": "130",
    },
    "Syria": {"code": "SY", "country_id": "9", "emirate_id": "106", "area_id": "93"},
    "TAIWAN": {"code": "TW", "country_id": "77", "emirate_id": "174", "area_id": "161"},
    "Tajikistan": {
        "code": "TJ",
        "country_id": "88",
        "emirate_id": "185",
        "area_id": "172",
    },
    "Tanzania": {
        "code": "TZ",
        "country_id": "24",
        "emirate_id": "121",
        "area_id": "108",
    },
    "Thailand": {
        "code": "TH",
        "country_id": "40",
        "emirate_id": "137",
        "area_id": "124",
    },
    "Togo": {"code": "TG", "country_id": "232", "emirate_id": "326", "area_id": "326"},
    "Tonga": {"code": "TO", "country_id": "234", "emirate_id": "328", "area_id": "328"},
    "Trinidad and Tobago": {
        "code": "TT",
        "country_id": "235",
        "emirate_id": "329",
        "area_id": "329",
    },
    "Tunisia": {
        "code": "TN",
        "country_id": "16",
        "emirate_id": "113",
        "area_id": "100",
    },
    "TURKEY": {"code": "TR", "country_id": "52", "emirate_id": "149", "area_id": "136"},
    "Turkmenistan": {
        "code": "TM",
        "country_id": "91",
        "emirate_id": "188",
        "area_id": "175",
    },
    "Tuvalu": {
        "code": "TV",
        "country_id": "237",
        "emirate_id": "331",
        "area_id": "331",
    },
    "Uganda": {"code": "UG", "country_id": "22", "emirate_id": "119", "area_id": "106"},
    "UK": {"code": "GB", "country_id": "41", "emirate_id": "138", "area_id": "125"},
    "Ukraine": {
        "code": "UA",
        "country_id": "238",
        "emirate_id": "332",
        "area_id": "332",
    },
    "Uruguay": {
        "code": "UY",
        "country_id": "74",
        "emirate_id": "171",
        "area_id": "158",
    },
    "USA": {"code": "US", "country_id": "66", "emirate_id": "163", "area_id": "150"},
    "Uzbekistan": {
        "code": "UZ",
        "country_id": "87",
        "emirate_id": "184",
        "area_id": "171",
    },
    "Vanuatu": {
        "code": "VU",
        "country_id": "239",
        "emirate_id": "333",
        "area_id": "333",
    },
    "Venezuela": {
        "code": "VE",
        "country_id": "95",
        "emirate_id": "192",
        "area_id": "179",
    },
    "Vietnam": {
        "code": "VN",
        "country_id": "240",
        "emirate_id": "334",
        "area_id": "334",
    },
    "Yemen": {"code": "YE", "country_id": "11", "emirate_id": "108", "area_id": "95"},
    "Zambia": {"code": "ZM", "country_id": "26", "emirate_id": "123", "area_id": "110"},
    "Zimbabwe": {
        "code": "ZW",
        "country_id": "27",
        "emirate_id": "124",
        "area_id": "111",
    },
    "OTHERS": {"code": "ZZ", "country_id": "90", "emirate_id": "187", "area_id": "174"},
}


def validate_alphabets_space(text_msg):
    return bool(re.match("[a-zA-Z\s]+$", text_msg))


def validate_form_address_field(text_msg):
    if len(text_msg) < 3 or len(text_msg) > 50:
        return False

    return bool(re.match("[a-zA-Z\s0-9,.\-/:]+$", text_msg))


# Get tommorow's UAE datetime object
def get_tomorrow_uae_date():
    from zoneinfo import ZoneInfo
    uae_tz = ZoneInfo("Asia/Dubai")
    now_uae = datetime.now(uae_tz)
    tomorrow_uae = now_uae + timedelta(days=0)
    tomorrow_start = datetime(
        tomorrow_uae.year, tomorrow_uae.month, tomorrow_uae.day, 0, 0, 0, tzinfo=uae_tz
    )
    return tomorrow_start.strftime("%Y-%m-%d")


# Get current UAE timestamp & date
def get_current_uae_date():
    from zoneinfo import ZoneInfo
    uae_tz = ZoneInfo("Asia/Dubai")
    current_date = datetime.now(uae_tz)
    return str(int(current_date.timestamp() * 1000)), current_date


def add_years(d, years):
    """Return a date that's `years` years after the date (or datetime)
    object `d`. Return the same calendar date (month and day) in the
    destination year, if it exists, otherwise use the following day
    (thus changing February 29 to February 28).

    """
    try:
        return d.replace(year=d.year + years)
    except ValueError:
        return d + (date(d.year + years, 3, 1) - date(d.year, 3, 1))


def validate_email(email):
    mail_regex = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b"
    return True if (re.fullmatch(mail_regex, email)) else False


def calculate_emi(principal, annual_rate, tenure_months):
    # Convert annual interest rate to monthly and percentage
    monthly_rate = annual_rate / (12 * 100)
    # EMI calculation formula
    emi = (principal * monthly_rate * (1 + monthly_rate) ** tenure_months) / (
        (1 + monthly_rate) ** tenure_months - 1
    )
    return str(int(emi))


def get_country_details_from_dict(to_search, search_value, to_return):
    required_country = {}
    for country, data in countires_dict.items():
        if to_search == "id":
            if data["country_id"] == search_value:
                required_country["title"] = country
                required_country.update(data)
                break

        elif to_search == "title":
            if country.lower() == search_value.lower():
                required_country["title"] = country
                required_country.update(data)
                break

        elif to_search == "code":
            if data["code"].lower() == search_value.lower():
                required_country["title"] = country
                required_country.update(data)
                break

    return required_country[to_return]


def get_3x1_scheme_type(
    customer_type, vehicle_type="NEW", etb_type="stl", segment="NonStaff"
):
    slot_customer_scheme = ""

    if customer_type == "etb":
        if etb_type == "stl":
            slot_customer_scheme = "942" if vehicle_type == "NEW" else "929"
        else:
            slot_customer_scheme = "930" if vehicle_type == "NEW" else "931"

        if segment in ["STAFF", "STAFFEX"]:
            slot_customer_scheme = "210" if vehicle_type == "NEW" else "211"
    else:
        slot_customer_scheme = "930" if vehicle_type == "NEW" else "931"

    return slot_customer_scheme


EFR_CORE_CIDS_DICT = {
    "JOR": "JO",  # Jordan
    "STP": "ST",  # SAO TOME AND PRINCIPE
    "SEN": "SN",  # Senegal
    "SYC": "SC",  # Seychelles
    "SLE": "SL",  # Sierra Leone
    "SGP": "SG",  # Singapore
    "SVK": "SK",  # Slovakia
    "SVN": "SI",  # Slovenia
    "SOM": "SO",  # Somalia
    "SDN": "SD",  # Sudan
    "LKA": "LK",  # Srilanka
    "SWE": "SE",  # Sweden
    "CHE": "CH",  # Switzerland
    "SUR": "SR",  # Suriname
    "TJ ": "TJ",  # Tajikistan
    "TCD": "TD",  # Chad
    "BEL": "BE",  # Belgium
    "BLZ": "BZ",  # Belize
    "BEN": "BJ",  # Benin
    "BTN": "BT",  # Bhutan
    "BOL": "BO",  # Bolivia
    "BAM": "BA",  # Bosnia and Herzegovina
    "BWA": "BW",  # Botswana
    "BRA": "BR",  # Brazil
    "BRN": "BN",  # Brunei
    "BGR": "BG",  # Bulgaria
    "BFA": "BF",  # Burkina Faso
    "BDI": "BI",  # Burundi
    "KHM": "KH",  # Cambodia
    "CMR": "CM",  # Cameroon
    "CAN": "CA",  # Canada
    "CPV": "CV",  # CAPE VERDE
    "CHL": "CL",  # Chile
    "CHN": "CN",  # China
    "CYP": "CY",  # Cyprus
    "COL": "CO",  # Colombia
    "COM": "KM",  # Comoros
    "COG": "CG",  # Congo
    "CRI": "CR",  # Costa Rica
    "HRV": "HR",  # Croatia
    "FSM": "FM",  # Micronesia (Federated States)
    "MDA": "MD",  # MOLDOVA-REPUBLIC OF
    "MCO": "MC",  # Monaco
    "MNG": "MN",  # Mongolia
    "MNE": "ME",  # Montenegro
    "MOZ": "MZ",  # Mozambique
    "MMR": "MM",  # Myanmar
    "NAM": "NA",  # Namibia
    "NRU": "NR",  # Nauru
    "NPL": "NP",  # Nepal
    "NIC": "NI",  # Nicaragua
    "NER": "NE",  # Niger
    "NGA": "NG",  # Nigeria
    "NOR": "NO",  # Norway
    "NZL": "NZ",  # New Zealand
    "OMN": "OM",  # Oman
    "UGA": "UG",  # Uganda
    "UZB": "UZ",  # Uzbekistan
    "PAK": "PK",  # Pakistan
    "PLW": "PW",  # Palau
    "PSE": "PS",  # PALESTENIAN
    "PAN": "PA",  # Panama
    "PNG": "PG",  # PAPUA NEW GUINEA
    "PRY": "PY",  # Paraguay
    "NLD": "NL",  # Netherlands
    "PER": "PE",  # Peru
    "PHL": "PH",  # Philippines
    "POL": "PL",  # Poland
    "PRT": "PT",  # Portugal
    "TWN": "TW",  # TAIWAN
    "QAT": "QA",  # Qatar
    "KOR": "KR",  # Korea
    "TTO": "TT",  # Trinidad and Tobago
    "TUN": "TN",  # Tunisia
    "CUB": "CU",  # Cuba
    "DNK": "DK",  # Denmark
    "DJI": "DJ",  # Djibouti
    "DMA": "DM",  # Dominica
    "EGY": "EG",  # Egypt
    "SLV": "SV",  # El Salvador
    "ARE": "AE",  # United Arab Emirates
    "ECU": "EC",  # Ecuador
    "ESP": "ES",  # Spain
    "EST": "EE",  # Estonia
    "USA": "US",  # USA
    "ETH": "ET",  # Ethiopia
    "RUS": "RU",  # Russia
    "FJI": "FJ",  # FIJI ISLAND
    "FIN": "FI",  # Finland
    "FRA": "FR",  # France
    "GAB": "GA",  # Gabon
    "GMB": "GM",  # Gambia
    "GEO": "GE",  # Georgia
    "THA": "TH",  # Thailand
    "TLS": "TP",  # EAST TIMOR
    "TGO": "TG",  # Togo
    "ZAF": "ZA",  # South Africa
    "CIV": "CI",  # COTE D IVOIRE
    "LAO": "LA",  # LAO PEOPLES DEM.REPUBLIC
    "IRN": "IR",  # Iran
    "TON": "TO",  # Tonga
    "TKM": "TM",  # Turkmenistan
    "TUR": "TR",  # TURKEY
    "TUV": "TV",  # Tuvalu
    "UKR": "UA",  # Ukraine
    "URY": "UY",  # Uruguay
    "VUT": "VU",  # Vanuatu
    "VEN": "VE",  # Venezuela
    "VNM": "VN",  # Vietnam
    "YEM": "YE",  # Yemen
    "ZMB": "ZM",  # Zambia
    "ZWE": "ZW",  # Zimbabwe
    "ALB": "AL",  # Albania
    "DZA": "DZ",  # Algeria
    "DEU": "DE",  # Germany
    "AND": "AD",  # Andorra
    "AGO": "AO",  # Angola
    "ATG": "AG",  # Antigua and Barbuda
    "SAU": "SA",  # Saudi Arabia
    "ARG": "AR",  # Argentina
    "ARM": "AM",  # Armenia
    "AUS": "AU",  # Australia
    "AUT": "AT",  # Austria
    "AZE": "AZ",  # Azerbaijan
    "BHS": "BS",  # Bahamas
    "BHR": "BH",  # Bahrain
    "BGD": "BD",  # Bangladesh
    "BRB": "BB",  # Barbados
    "BLR": "BY",  # Belarus
    "KAZ": "KZ",  # KAZAKHISTAN
    "KEN": "KE",  # Kenya
    "KGZ": "KG",  # Kyrgyzstan
    "KIR": "KI",  # Kiribati
    "KWT": "KW",  # Kuwait
    "LSO": "LS",  # Lesotho
    "LVA": "LV",  # Latvia
    "LBN": "LB",  # Lebanon
    "LBR": "LR",  # Liberia
    "LIE": "LI",  # Liechtenstein
    "LTU": "LT",  # Lithuania
    "LUX": "LU",  # Luxembourg
    "MKD": "MK",  # MACEDONIA
    "MDG": "MG",  # Madagascar
    "MYS": "MY",  # Malaysia
    "MWI": "MW",  # Malawi
    "MDV": "MV",  # Maldives
    "MLI": "ML",  # Mali
    "MLT": "MT",  # Malta
    "MAR": "MA",  # Morocco
    "MUS": "MU",  # Mauritius
    "MRT": "MR",  # Mauritania
    "GHA": "GH",  # Ghana
    "GRC": "GR",  # Greece
    "GRD": "GD",  # Grenada
    "GTM": "GT",  # Guatemala
    "GIN": "GN",  # Guinea
    "GNQ": "GQ",  # Equatorial Guinea
    "GNB": "GW",  # Guinea-Bissau
    "GUY": "GY",  # Guyana
    "HTI": "HT",  # Haiti
    "HND": "HN",  # Honduras
    "HKG": "HK",  # HONG KONG
    "HUN": "HU",  # Hungary
    "MHL": "MH",  # Marshall Islands
    "SLB": "SB",  # Solomon Islands
    "IND": "IN",  # India
    "IDN": "ID",  # Indonesia
    "IRQ": "IQ",  # Iraq
    "IRL": "IE",  # Ireland
    "ISK": "IS",  # Iceland
    "ISR": "IL",  # Israel
    "ITA": "IT",  # Italy
    "LBY": "LY",  # Libya
    "JAM": "JM",  # Jamaica
    "JPN": "JP",  # Japan
    "OTH": "ZZ",  # OTHERS
    "WSM": "WS",  # Samoa
    "ER ": "ER",  # Eritrea
    "MEX": "MX",  # Mexico
    "DOM": "DO",  # Dominican Republic
    "CZE": "CZ",  # CZECH REPUBLIC
    "TZA": "TZ",  # Tanzania
    "ROM": "RO",  # Romania
    "GBR": "GB",  # UK
    "RWA": "RW",  # Rwanda
    "LCA": "LC",  # Saint Lucia
    "SMR": "SM",  # San Marino
    "VCT": "VC",  # SAINT VINCENT AND GRENADINES
    "AFG": "AF",  # Afghanistan
    "KNA": "KN",  # Saint Kitts and Nevis
    "RSD": "RS",  # REPUBLIC OF SERBIA
    "SYR": "SY",  # Syria
    "CAF": "CF",  # Central African Republic
}


def get_core_country_code(moi_code):
    if moi_code in EFR_CORE_CIDS_DICT:
        return EFR_CORE_CIDS_DICT[moi_code]
    else:
        return EFR_CORE_CIDS_DICT[
            "OTH"
        ]  # returning others when moi code is not found in dict


import builtins
def custom_print(*args, **kwargs):
    builtins.print("Custom print ",*args,**kwargs)
print = custom_print

def send_message_on_user_behalf(channel_id,message):
    from core.utils.worker import submit_for_execution
    from channels_interface.controllers.utils import get_channel_object
    CHANNEL_CODE = "whatsapprcm"
    channel_obj = get_channel_object(CHANNEL_CODE, channel_id, TENANT)
    submit_for_execution(
        tenant=TENANT,
        channel_code=CHANNEL_CODE,
        channel_id=channel_id,
        text=message,
        channel_obj=channel_obj
    )
    
    

def finances_icons_base64(fin_type):
    if fin_type == "Personal Finance":
        return "iVBORw0KGgoAAAANSUhEUgAAADAAAAAwCAYAAABXAvmHAAAACXBIWXMAABYlAAAWJQFJUiTwAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAARMSURBVHgB7Vm9UhsxEF7bAQwF2J0LIJcniN2ly7lLh+mSCvMEmDJV7CcAynTOE8SUqXxUSYfzBjI/M5SGocjAAPnW1jnyjaXT/YRMZu6b0Zx0Wuv2T6tdmShDhgwZ/iVylBIc4PHxcQvdKpqLVpKNMUITT09PIpfL9e7u7k6urq4EpYDEAmxsbDTw2ANjbpTfgd6DQN2zs7MvlACxBVhfX3fz+fwBTTSeBOLh4WH78vJyQDGQpxjY3Nw8APN9mmWe3aQLre5iroZWhnZz3LgP96rzHLtQYDmnUCicYs1PFAORLFACVldX5zF+BCYPhRAjm3Xkfhm7Hg+VqcHNzU19BJAlrAWoVCrO4uJiP/BBZrxty3gQUpA2ujvKawEharZCWAsAE5+Sonl2h/Pz8y6lAKzdwuNgyhQ2+HA4rNv8tmBDJP3zvT+2YZ7dDVar8DNMm9fX1z/gmkMw3pCvHIxLsMQ3CkGoBWDlKsx8qrzax8Y81NHLfdKmiVtMzwEI3bu/v++Y4n/QErzxLy4uPDIg1AJg5rvCCMftjzpa3icrKytM/w6tqEwVod0qok1jeXn5+Pb2dq5F2BJra2tldN/wGPvLwTvjOWEMozikmvRn0wos2DHRz9nkQYwDAVtJR8BBgSaRjV3V5fPGsF7oOaBGB442QkcYENYE9u+WblJGtCN/DKsZzwetAOwOanoAzZyQAaDdI0uA9q1pns8UUqzA4VZLq5tYWFhwleGxSfsS1ikFM2WaZyuAZppayENvLkwutKX0v9IzA1Y6VoavdXR5wwKO34cGhhSOWKexDkjwPGXo6uhMFnD8DsJeaKaomjwMfNKG0cCFhTLURy3SY/ojy7zEOq/nOiCMJpBfxRIgEji1AGOeBekgaRGjwiTAVAOmMKYCMXsbD5MrDRAit8kC+GRpHi9BWAlABhOqYLNDuzVO9mhWEO53wHzdIhyPgbzJUZfW0b0gPfjgcriDKOSSWbMzkJlqlxIAwqrnijYKmiwwZRhRY4ueH+o3PR2RVgBooOf34RJVUwKWNmQa05jHSxBaF2JfRYLmyXyIc/wWomlbRy9vKRoQ9iWnzjR7LzReEu/5bugnXLJnyvPVNIbPDNO+MRY0kqm+HI5QIb1SzwRZvHAS1yLLja6AhfGCRc6c2rtpCrvGggYMCzDoyrSiiIWLfpmH6mlvaWmJTRssXmxRkkVOC0UMFzPjbLdcLh8qWbAA87umRUJLyoAVGPvQ3Gt8pEkpAmsy4wLdabmKfKgWduFldSsBbfOi1vl+SuhA++0wIutrFWzoftT7zwTgdKNmQ2idC8k0QdDfB9feVndCDGsBOE3gO0+KcCJHBUcl/kaUmz6riy0fiKC/EC0+I2qw67mULo6Qgnzgb0T5UezrdXnhxaWmQwnAWkfrhF1g6ZDGHxxNPHaibvCkjPtI/S8mFgSMOTSxjPoXEzePJjWBzS1HhgwZMvwH+A3wuOUvk6XW4QAAAABJRU5ErkJggg=="
    elif fin_type == "Auto Finance":
        return "iVBORw0KGgoAAAANSUhEUgAAADAAAAAwCAYAAABXAvmHAAAACXBIWXMAABYlAAAWJQFJUiTwAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAMiSURBVHgB7ZhJchoxFIYfQ0E2EBcrqhginyDkBDQnsG8QssyK5ATBJ0h8AuMTBO+SlbmBnROkGRbs0rBKKIb8gm5KaaRuqUxjHPdX1dWapSfp6T2JKCYmJibmOZMgQ05APp9vrVarWiKRqIlZ7qeL7f4dtOOgve5sNrsZj8e2QRtmAlSr1RZ+bTIbqCntwWBwoVtYWwAM/hNtBq/CJjOCVuwjhPhCGmgJUCwWWSaT+SkkXSaTSd6BY9u2Qw+EMVZbLpdNBFtukjOdTk8dEFY3RRoUCoUP+FlutIPZee9s+E17AO2MJ5PJN+iWBX1gSHqRzWb/IK0XVjdJerz1Apipa4oIKPKFrM8gQrdQqVSqpVKpOzdqY/ZPKUKga7/I1Q1MVmM0GvWCyoeuAAbfFKI9ip7tCkPPrLDCOluo7gWi3D5CH10hehZWPlAAnA58KbfGKmw590E6nb7Hzzt9atxwBpYPylwsFvxU2MaxP9u02Z8vedw9MdZAARnps7a+XgSz7sUnCBMJ9iGXy9VxSt2oGgpU4kqlcouGLXpE0H+v3+83VPlKO8AtLyo36fFhsA8nMGzfZZnSFcDMn2PwX+mIUB2pUiXG4D/TkYEj9Uqm0DsCYPab+DE6PvhWavoTZSugMuHcZ+/xj6Lj3m1f5cRZ/oSdY1Q8GgVsLOEbz/Msl8sW4rdiAd4x6tqkh0W+VRb3OOwPQ5zrYM1X77W/oR0lxumz8qfJFAjluDvtub/GPhLq3wkD5B7uOzFfNkkclPtnzFreKKyjLUkWl7lH5vwQwn3S63MHLQHm8znzp2HLbJdTse3CqAv16/5M7gWQBlpbCNi4cDe8C7fiesnztJw9CF+XWPjtXdjdPlckOQ39W0hXAHGQpq8PJjjux1QF/AIEOnMSGEWL8eToXimPlicvgMkWuvassO/UeeUvqLobKAxdX6i3zocCnyF8ThqYCGAPh8MOHQAcJAw/LQH+Sx1QOVIPfoEzQLsvmQCXkjTuzHXpQKCvDsnfWncefaU3Mm4JRUXF21B3H2+gJnCPFO4Ed/bWdoEr+CFeRWJiYmJinhZ/AestLnkoEta5AAAAAElFTkSuQmCC"
    elif fin_type == "Home Finance":
        return "iVBORw0KGgoAAAANSUhEUgAAADAAAAAwCAYAAABXAvmHAAAACXBIWXMAABYlAAAWJQFJUiTwAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAALFSURBVHgB7ZlLctpAEIabZ7HgIe+o4hHlBMY3wDfAJ0hxAtsnsHwCzAlCTmDvsrSzy87cIAqPKnbhsaMoyN/U2BmEhCQYWZWq+TYajXqG7pnumZ6BSKPRaOIkQRFRr9fv8Ljh8maz6S0Wi/spIMUoN6BcLpvZbPYRxYbjU3+5XF5NJhObFKLUAKH8M4qmh4gNIy5VGqHMgGq12kwmkzzyhqiy1+t1O51O81M2agqXag+Hwye3PhKJxFYObfrj8bhPPigxAP5+jceDVGXDmEsb8IsJHEYw1mAwuH97gYgBmT/S9ym+n5EPSToRKN8hSXmM4BOUv3hTnuEy1/E3qalVq9U60rvh6Nr57srRM2CAQqHwCKWaUnUXo3ZzqB0MtvC4k6q2wZ3L5dhtfsmy6MtXv6NmgIO1WCy+OpS/9VNeKGWxrFTV4MBfrVYmHUHoGXAJ1ilG7mo0Gr1QCODzDbTjfkwvGeUzwMEK5TkY31ca9u2wym8b2nafA52LdAKBDXAGK5bCF2ewhsUjuEPhO0UiWL/iR1pSdTeIv4fBJbhpPp+f+aUfBw3w2Fk5WB8oAmAED4q8tPru3CmvD5VKpZHJZL7TrvJdsYpEwmw2+1kqlT7TvzzKSKVSrXw+/wPJ4MStjWsMYCS+oKFbTqM8mwyACV1exezssWeASIN7JK00FB9yLtQRuu3gNgOWVO6KpS4W4K4XrINUZTll3AzgBMumgDtr1AgdWKe+eO6QdmlgkYulcXJIp5Oz0bhJk0LEbu3ndkr3EdUz0Aogc00K+e9dSBsQN9qAuNEGxI02IG5CGYCD/DlFDH7jUxj5ILnQ+ymMD/a4DuQD/m8P2SDXgYY4wO+Bfs9hQNP5u4cIdLEFpZ8dt3AfQQ9JX9tPKJAL4UzKHX2jD0JcEN8GkqUQ8BU47jAbFBH4L4Hdhu+74rg80Gg0miP4CzrEDVWmEznAAAAAAElFTkSuQmCC"
    return ""

def is_eligible_for_emi_deferment(loan_details:dict):
        # Parse dates
    due_date = datetime.strptime(loan_details["date"], "%d-%b-%Y")      # e.g., 01-JUN-2022
    start_date = datetime.strptime(loan_details["start_date"], "%Y%m%d") # e.g., 20201130
    today = datetime.today()
    
    # ---- Calculate paid installments ----
    # Find how many full months between start and next due date
    diff = relativedelta(due_date, start_date)
    months_between = diff.years * 12 + diff.months
    
    # Next due installment = (months_between + 1)-th installment
    paid_installments = max(0, months_between)  # all before the due one are paid
    print(paid_installments)
    # ---- Rule checks ----
    # Rule 1: Must apply at least 5 days before due date
    if (due_date - today).days < 5:
        return False
    
    # Rule 2: Must have already paid at least 3 installments
    if paid_installments < 3:
        return False
    
    # Rule 3: Max 2 deferments per year
    if loan_details.get("deferments_this_year", 0) >= 2:
        return False
    
    return True