from sqlalchemy import select
from sqlalchemy.engine import Engine
from typing import Optional
from .risk_models import RiskCategories


def get_category_by_code(engine: Engine, risk_category_code: str) -> Optional[dict]:
    """
    Fetch a RiskCategories record by its risk_category code using engine only.
    Returns a dict instead of ORM object (read-only).
    """
    stmt = select(RiskCategories).where(RiskCategories.risk_category == risk_category_code)

    with engine.connect() as conn:
        row = conn.execute(stmt).mappings().first()
        return dict(row) if row else None
