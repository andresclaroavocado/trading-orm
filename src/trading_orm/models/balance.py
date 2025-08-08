from sqlalchemy import String, Numeric, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import TYPE_CHECKING
from .base import Base

if TYPE_CHECKING:
    from .user import User


class Balance(Base):
    __tablename__ = "balances"
    
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    currency: Mapped[str] = mapped_column(String(10), nullable=False)
    total: Mapped[float] = mapped_column(Numeric(precision=18, scale=8), nullable=False, default=0.0)
    available: Mapped[float] = mapped_column(Numeric(precision=18, scale=8), nullable=False, default=0.0)
    locked: Mapped[float] = mapped_column(Numeric(precision=18, scale=8), nullable=False, default=0.0)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user: Mapped["User"] = relationship("User", back_populates="balances")
    
    def __repr__(self) -> str:
        return f"<Balance(id={self.id}, user_id={self.user_id}, currency='{self.currency}', total={self.total})>"