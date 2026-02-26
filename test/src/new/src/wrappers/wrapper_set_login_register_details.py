#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):

        slot_get_link_res = self.slots["slot_get_link_res"]
        tenant = self.slots["tenant"]

        slot_user_rmn = self.slots["slot_user_rmn"]

        if slot_get_link_res.get("authorize_url"):
            slot_link_type = "login"
            slot_link = slot_get_link_res["authorize_url"]
            query_string = slot_link.split('?')[1] if '?' in slot_link else ''
            # need to add moblie chatbanking screen link

            parameters = query_string.split('&')
            slot_query_params = {}
            for param in parameters:
                key, value = param.split('=')
                slot_query_params[key] = value
            slot_mobile_number = slot_query_params.get('mobile_number')
            slot_ts = slot_query_params.get('ts')
            slot_nonce1 = slot_query_params.get('nonce1')
            slot_nonce2 = slot_query_params.get('nonce2')
            slot_token = slot_query_params.get('token')

        elif slot_get_link_res.get("sign_up_url"):
            slot_link_type = "register"
            slot_link = slot_get_link_res["sign_up_url"]
            query_string = slot_link.split('?')[1] if '?' in slot_link else ''
            parameters = query_string.split('&')
            slot_query_params = {}
            for param in parameters:
                key, value = param.split('=')
                slot_query_params[key] = value
            slot_mobile_number = slot_query_params.get('mobile_number')
            slot_ts = slot_query_params.get('ts')
            slot_nonce1 = slot_query_params.get('nonce1')
            slot_nonce2 = slot_query_params.get('nonce2')
            slot_token = slot_query_params.get('token')  

        slot_link = f'{slot_link}&tenant={tenant}'


        if slot_user_rmn:
            if not slot_user_rmn.startswith('+'):
                slot_user_rmn = "+" + slot_user_rmn


        from cache import cache

        # print('key', f'auth_{tenant}_{slot_user_rmn}')
        cache.set(f'auth_{tenant}_{slot_user_rmn}', {
            "channel_id": self.slots["channel_id"],
            "channel_code": self.slots["channel_code"]
        },timeout=None)


        self.slots["slot_link"] = slot_link
        self.slots["slot_user_rmn"] = slot_user_rmn
        self.slots["slot_link_type"] = slot_link_type