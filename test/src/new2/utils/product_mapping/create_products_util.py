from onboarding.helpers.v1.product_utils import bulk_import_products, delete_all_products
from .retail_mappings import RETAIL_PRODUCTS_MAPPINGS
import logging

logger = logging.getLogger(__name__)


def delete_insert_products_mappings(tenant: str) -> bool:
    try:
        logger.info(f"DELETING ALL PRODUCTS FOR {tenant}")
        delete_all_products(tenant)
        logger.info(f"CREATING PRODUCTS MAPPING FOR {tenant}")
        bulk_import_products(RETAIL_PRODUCTS_MAPPINGS, tenant)
        # bulk_import_products(SELF_PRODUCTS_MAPPINGS, tenant)
        # bulk_import_products(JOINT_PRODUCT_MAPPING, tenant)
        return True
    except Exception as e:
        logger.error(f"Error creating products mapping for {tenant} due to {e}")
        return False
