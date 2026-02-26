from functools import lru_cache
import os
from metadata.client import get_journey_conf
from sqlalchemy import create_engine


TENANT = os.getenv("TENANT", "dib")


@lru_cache
def get_engine(_project=None):  # TODO: implement connection pooling and fly-weight
    """
    The get_engine function is used to create a connection to the database.
    It uses the get_credentials function to retrieve credentials from a .env file,
    and then creates an engine using those credentials. The engine is returned by
    the function and can be used in other functions that require access to the
    database.
    """
    # engine, host, name, passwd, port, schema, user = get_credentials(_project)
    engine = get_journey_conf(TENANT, "DB_ENGINE")
    host = get_journey_conf(TENANT, "DB_HOST")
    name = get_journey_conf(TENANT, "DB_NAME")
    passwd = get_journey_conf(TENANT, "DB_PASSWORD")
    port = get_journey_conf(TENANT, "DB_PORT")
    schema = get_journey_conf(TENANT, "DB_SCHEMA")
    user = get_journey_conf(TENANT, "DB_USER")
    if engine == "oracle":
        connection_str = f"oracle+oracledb://{user}:{passwd}@{host}:{port}/{name}"
    else:
        connection_str = f"postgresql://{user}:{passwd}@{host}:{port}/{name}?options=-c search_path={schema}"
    eng = create_engine(connection_str, pool_size=2, max_overflow=0)
    return eng
