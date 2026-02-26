import importlib
from typing import List, Optional
from sqlalchemy import (BigInteger,
                        CHAR,
                        CheckConstraint,
                        DateTime,
                        ForeignKeyConstraint,
                        Index,
                        Integer,
                        PrimaryKeyConstraint,
                        String,
                        Text,
                        UniqueConstraint,
                        text)
from sqlalchemy.orm import Mapped, mapped_column
import datetime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class ApplicationAuditComments(Base):
    __tablename__ = 'application_audit_comments'
    __table_args__ = (
        PrimaryKeyConstraint('id', name='application_audit_comments_pkey'),
        Index('idx_application_audit_comments_reference', 'tenant', 'internal_reference', 'version_no')
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    tenant: Mapped[str] = mapped_column(String(255))
    internal_reference: Mapped[str] = mapped_column(String(255))
    version_no: Mapped[int] = mapped_column(Integer)
    comments: Mapped[Optional[str]] = mapped_column(Text)
    created_by: Mapped[Optional[str]] = mapped_column(String(255))
    created_by_uuid: Mapped[Optional[str]] = mapped_column(String(255))
    created_by_provider: Mapped[Optional[str]] = mapped_column(String(255))
    create_timestamp: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True))
    queue_code: Mapped[Optional[str]] = mapped_column(String(255))
    action_code: Mapped[Optional[str]] = mapped_column(String(100))
