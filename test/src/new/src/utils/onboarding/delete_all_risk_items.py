from sqlalchemy import delete, text
from .risk_connection import engine
from .risk_models import RiskParameters, RiskCategories


def delete_risk(tenant: str) -> bool:
    """
    Fetch a RiskParameters record by its parameter_identity using engine only.
    Returns a dict instead of ORM object (read-only).
    """
    stmt1 = delete(RiskParameters).where(RiskParameters.tenant == tenant)
    stmt2 = delete(RiskCategories).where(RiskCategories.tenant == tenant)
    schema = f"risk_engine_{tenant}"
    with engine.begin() as conn:
        conn.execute(text(f"SET SEARCH_PATH TO {schema}"))
        conn.execute(stmt1)
        conn.execute(stmt2)
    print(f"================================= : Risk items deleted for {tenant}")
    return True