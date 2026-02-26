#wrapper
from core.utils import wrappers
from ..utils.transaction_mappings import AUTH_TXN_STG_LOG
from ..utils.profile_db import store_attributes

import logging, json
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class Wrapper(wrappers.BaseWrapper):
    
    # Function to simulate the count check (you can replace this with actual logic)
    def get_stg_log_count(self,transaction_stage, stage_result, remarks):
        
        self.slots["slot_get_txn_log_req"] = {
            "channel_id": self.slots.get("channel_id"),
            "tenant": self.slots.get("tenant"),
            "channel": self.slots.get("channel_code"),
            "stage": transaction_stage,
            "stage_result": stage_result,
            # "remarks": remarks
        }
        
        logger.debug("calling get txn logs api................")
        txn_stg_response = self.call_api(api_name="API_INT_Get_Txn_Logs")
        if txn_stg_response.status_code in [200,201]:
            logger.debug("called analytics api ................")
            txn_stg_response = json.loads(txn_stg_response.text)
            count = int(txn_stg_response.get("count","0"))
            return count

    # Main function to process input and return appropriate values
    def get_subscription_stage(self,customer_status_old, customer_status_new, is_subscribed_old, is_subscribed_new):
        logger.debug("get subscription stage function................")
        for row in AUTH_TXN_STG_LOG:
            if (row[0] == customer_status_old and row[1] == customer_status_new and 
                str(row[2]) == str(is_subscribed_old) and str(row[3]) == str(is_subscribed_new)):
                
                transaction_stage = row[4]
                stage_result = row[5]
                remarks = row[6]
                analytics_check_required = row[7]
                analytics_remarks = row[8]
                
                # Check if analytics check is required
                if analytics_check_required == 'Yes':
                    count = self.get_stg_log_count(transaction_stage, stage_result, remarks)
                    if count == 0:
                        remarks = analytics_remarks
                
                return transaction_stage, stage_result, remarks
        
        # If no matching row is found, return None
        return None, None, None
    
    async def __call__(self, *args, **kwargs):
        slot_user_data_old = self.slots.get("slot_internal_auth_api_response_old")
        slot_user_data = self.slots.get("slot_user_data")

        if isinstance(slot_user_data, str):
            slot_user_data_new = json.loads(slot_user_data)  # parse JSON string
        else:
            slot_user_data_new = slot_user_data  # it's already a dict
        
        customer_status_old = slot_user_data_old.get("customer_type","NA")
        customer_status_new = slot_user_data_new.get("customer_type","NA")
        is_subscribed_old = slot_user_data_old.get("is_subscribed","NA")
        is_subscribed_new = slot_user_data_new.get("is_subscribed","NA")
        logger.debug(f"customer_status_old ------- {customer_status_old}")
        logger.debug(f"customer_status_new ------- {customer_status_new}")
        logger.debug(f"is_subscribed_old ------- {is_subscribed_old}")
        logger.debug(f"is_subscribed_new ------- {is_subscribed_new}")
        
        tenant = self.slots.get("tenant")
        channel_code = self.slots.get("channel_code")
        channel_id =  self.slots.get("channel_id")
        
        request = {
            "tenant": tenant,
            "channel_name": channel_code,
            "channel_id": channel_id,
            "attributes": slot_user_data_new
        }
        
        logger.debug(f"request data ------- {request}")
        self.slots["slot_generic_data_store_request"] = request
        # try:
        #     logger.debug("calling generic data store api................")
        #     response = self.call_api(api_name="Generic Data Store")
        #     if response.status_code in [200,201]:
        #         logger.debug("called api ................")
        #         self.slots["api_status_code"] = 200
        #         response = json.loads(response.text)
        #         self.slots["user_save_response"]= response.get("attr_value")
        #         transaction_stage,stage_result,remarks = self.get_subscription_stage(customer_status_old, customer_status_new, is_subscribed_old, is_subscribed_new)
        #         self.slots["slot_txn_log_to_producer"] =  self.log_stage(transaction_stage,stage_result,remarks)
        #     else:
        #         logger.exception("Status code other than 200 or 201...........")
        #         self.slots["user_save_response"]= response
        # except Exception as e:
        #     logger.exception("Exception : %s", str(e))
        #     await self.dispatcher.utter_template("Utter failed to fetch")
        try:
            status= store_attributes(tenant,channel_id,channel_code,slot_user_data_new)
            if status == "Success":
                self.slots["api_status_code"] = 200
                self.slots["user_save_response"]= slot_user_data_new
                transaction_stage,stage_result,remarks = self.get_subscription_stage(customer_status_old, customer_status_new, is_subscribed_old, is_subscribed_new)
                self.slots["slot_txn_log_to_producer"] =  self.log_stage(transaction_stage,stage_result,remarks)
            else:
                logger.exception("Status code other than 200 or 201...........")
                self.slots["api_status_code"] = 400
        except Exception as e:
            logger.exception("Exception : %s", str(e))
            await self.dispatcher.utter_template("Utter failed to fetch")
                
            



