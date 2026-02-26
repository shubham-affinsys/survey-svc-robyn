# from ....models.kyc_sql_alchemy_models import KycMaster
from .models.model_class import Application, Subapplication
from .db_conn import engine1
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select
import logging
import json

logger = logging.getLogger(__name__)


# def extract_additional_data(tenant, internal_reference):
#     stmt = select(SingleCifRetailData).where(
#         (SingleCifRetailData.tenant == tenant) &
#         (SingleCifRetailData.internal_reference == internal_reference)
#
#     )
#     output1 = []
#
#     with engine1.connect() as connection:
#         result = connection.execute(stmt)
#         rows = result.fetchall()
#
#         if rows:
#             if len(rows) == 1:
#                 row_dict = dict(zip(result.keys(), rows[0]))
#                 output1 = [row_dict]
#             else:
#                 row_dicts = [dict(zip(result.keys(), row)) for row in rows]
#                 output1 = row_dicts
#                 logger.info(f"query to DB (ang) : {stmt}")
#                 output1 = []
#                 logger.info(f"Multiple records found: {len(rows)}")
#         else:
#             logger.info("No record found in DB")
#             output1 = []
#
#     return output1


def extract_additional_data_new(tenant, internal_reference):
    stmt = select(Application).where(
        (Application.tenant == tenant) &
        (Application.internal_reference == internal_reference)

    )
    output1 = []

    with engine1.connect() as connection:
        result = connection.execute(stmt)
        rows = result.fetchall()

        if rows:
            if len(rows) == 1:
                row_dict = dict(zip(result.keys(), rows[0]))
                output1 = [row_dict]
            else:
                row_dicts = [dict(zip(result.keys(), row)) for row in rows]
                output1 = row_dicts
                logger.info(f"query to DB (ang) : {stmt}")
                output1 = []
                logger.info(f"Multiple records found: {len(rows)}")
        else:
            logger.info("No record found in DB")
            output1 = []

    return output1

def extract_additional_data_subapplication(tenant, internal_reference):
    stmt = select(Subapplication).where(
        (Subapplication.tenant == tenant) &
        (Subapplication.internal_reference == internal_reference)

    )
    output1 = []

    with engine1.connect() as connection:
        result = connection.execute(stmt)
        rows = result.fetchall()

        if rows:
            if len(rows) == 1:
                row_dict = dict(zip(result.keys(), rows[0]))
                output1 = [row_dict]
            else:
                row_dicts = [dict(zip(result.keys(), row)) for row in rows]
                output1 = row_dicts
                logger.info(f"query to DB (ang) : {stmt}")
                output1 = []
                logger.info(f"Multiple records found: {len(rows)}")
        else:
            logger.info("No record found in DB")
            output1 = []

    return output1
