import os
from sqlalchemy import create_engine
from urllib.parse import quote_plus
# from ....external_api.config.internal_journey_config import KYC_SCHEMA_1, KYC_SCHEMA_2
from ...external_api.config.journey_config import KYC_SCHEMA_1

# Define the components of the URL
database_type = 'postgresql'

HOST = os.environ.get(f"POSTGRES_DB_HOST_default")
PORT = os.environ.get(f"POSTGRES_DB_PORT_default")
NAME = os.environ.get(f"POSTGRES_DB_NAME_default")
USER = os.environ.get(f"POSTGRES_DB_USER_default")
PASSWORD = os.environ.get(f"POSTGRES_DB_PASSWORD_default")

SCHEMA1 = f'-csearch_path={KYC_SCHEMA_1}'
print(SCHEMA1)

# Encode the components
encoded_username = quote_plus(USER)
encoded_password = quote_plus(PASSWORD)
encoded_host = quote_plus(HOST)
encoded_database_name = quote_plus(NAME)

encoded_options1 = quote_plus(SCHEMA1)

# Construct the URL
url_kyc_schema1 = f'{database_type}://{encoded_username}:{encoded_password}@{encoded_host}:{PORT}/{encoded_database_name}?options={encoded_options1}'

# Connect to your database
engine1 = create_engine(url_kyc_schema1)
