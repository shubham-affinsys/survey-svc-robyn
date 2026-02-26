import ast
import os
from metadata.client import get_journey_conf
ENABLE_LOGGER_DEBUG = False
ENABLE_API_LOGGING = True
AUTH_TOKEN = ''
TIME_STAMP = 'UTC'

TENANT ='bbmaster'

BYPASS_LLM_API = ast.literal_eval(get_journey_conf(TENANT, "BYPASS_LLM_API"))
LLM_API_ENDPOINT = get_journey_conf(TENANT, "LLM_API_ENDPOINT")
LLM_API_TIMEOUT = int(get_journey_conf(TENANT, "LLM_API_TIMEOUT"))
