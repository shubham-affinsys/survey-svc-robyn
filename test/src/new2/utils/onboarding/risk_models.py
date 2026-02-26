from typing import Optional, List
from sqlalchemy import String, Float, ForeignKey, UniqueConstraint, BigInteger
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class RiskCategories(Base):
    __tablename__ = "risk_categories"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    tenant: Mapped[str] = mapped_column(String(255), nullable=False)
    risk_category: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    risk_category_name: Mapped[str] = mapped_column(String(255), nullable=False)
    weightage: Mapped[Optional[float]] = mapped_column(Float, default=0.0)


class RiskParameters(Base):
    __tablename__ = "risk_parameters"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    tenant: Mapped[str] = mapped_column(String(255), nullable=False)
    category_id: Mapped[str] = mapped_column(
        String(255), ForeignKey("risk_categories.risk_category", ondelete="NO ACTION")
    )
    parameter_identity: Mapped[str] = mapped_column(String(255), nullable=False)
    major_key: Mapped[str] = mapped_column(String(255), nullable=False)
    minor_key: Mapped[Optional[str]] = mapped_column(String(255))
    display_value: Mapped[str] = mapped_column(String(255), nullable=False)
    data_type: Mapped[str] = mapped_column(String(50), nullable=False, default="string")
    lower_limit: Mapped[Optional[float]] = mapped_column(Float, default=0.0)
    upper_limit: Mapped[Optional[float]] = mapped_column(Float, default=0.0)
    api_value: Mapped[str] = mapped_column(String(255), nullable=False)
    risk_score: Mapped[Optional[float]] = mapped_column(Float, default=0.0)
    weightage: Mapped[Optional[float]] = mapped_column(Float, default=0.0)
