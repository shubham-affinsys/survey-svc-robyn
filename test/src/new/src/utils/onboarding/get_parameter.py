from sqlalchemy import select
from sqlalchemy.engine import Engine
from typing import Optional
from .risk_connection import engine
from .risk_models import RiskParameters


def get_risk_parameter_by_identity(parameter_identity: str) -> Optional[dict]:
    """
    Fetch a RiskParameters record by its parameter_identity using engine only.
    Returns a dict instead of ORM object (read-only).
    """
    stmt = select(RiskParameters).where(RiskParameters.parameter_identity == parameter_identity)
    with engine.connect() as conn:
        row = conn.execute(stmt).mappings().first()
        return dict(row) if row else None
