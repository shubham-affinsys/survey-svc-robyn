import logging
from onboarding.helpers.v1.subapplication_utils import construct_subapplication_query_with_advanced_filters
from onboarding.helpers.v1.subapplication_utils import filter_subapplication_data_by_statement

logger = logging.getLogger(__name__)

def retrieve_respective_subapps(parent_ref: str,
                                tenant: str,
                                selectables: dict,
                                additional_filters: dict | None = None,
                                additional_filter_paths: dict | None = None) -> list:
    """
    Retrieves subapplications related to a parent reference and tenant,
    applying base and additional filters.

    Args:
        parent_ref (str): Parent entity reference ID.
        tenant (str): Tenant identifier.
        selectables (dict): Fields or query selections to include.
        additional_filters (dict, optional): Additional filter values.
        additional_filter_paths (dict, optional): Paths for each additional filter.

    Returns:
        list[dict]: Filtered subapplication data.
    """

    filters = {
        "parent_reference": parent_ref,
        "tenant": tenant
    }
    
    filter_paths = {
        "parent_reference": "parent_reference",
        "tenant": "tenant"
    }

    if (
        isinstance(additional_filters, dict) and
        isinstance(additional_filter_paths, dict) and
        set(additional_filters.keys()) == set(additional_filter_paths.keys())
    ):
        filters.update(additional_filters)
        filter_paths.update(additional_filter_paths)

    logger.info(f"FILTERS ========> {filters}")
    logger.info(f"FILTER PATHS ===> {filter_paths}")

    a = construct_subapplication_query_with_advanced_filters(selectables=selectables,
                                                             filters=filters,
                                                             filter_paths=filter_paths,
                                                            )
    subapps = filter_subapplication_data_by_statement(a, tenant)

    return subapps

