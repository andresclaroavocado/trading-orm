from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.types import Integer
from datetime import datetime


class Base(DeclarativeBase):
    metadata = MetaData()
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    
    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(id={self.id})>"