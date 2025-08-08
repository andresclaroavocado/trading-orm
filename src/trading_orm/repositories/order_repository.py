from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload
from ..models.order import Order, OrderStatus, OrderType
from .base import BaseRepository


class OrderRepository(BaseRepository[Order]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Order)
    
    async def get_by_user(self, user_id: int) -> List[Order]:
        result = await self.session.execute(
            select(Order)
            .where(Order.user_id == user_id)
            .order_by(Order.created_at.desc())
        )
        return list(result.scalars().all())
    
    async def get_by_status(self, status: OrderStatus) -> List[Order]:
        result = await self.session.execute(
            select(Order).where(Order.status == status)
        )
        return list(result.scalars().all())
    
    async def get_by_symbol(self, symbol: str) -> List[Order]:
        result = await self.session.execute(
            select(Order)
            .where(Order.symbol == symbol)
            .order_by(Order.created_at.desc())
        )
        return list(result.scalars().all())
    
    async def get_pending_orders(self, user_id: int) -> List[Order]:
        result = await self.session.execute(
            select(Order).where(
                and_(
                    Order.user_id == user_id,
                    Order.status == OrderStatus.PENDING
                )
            )
        )
        return list(result.scalars().all())
    
    async def fill_order(self, order_id: int) -> Optional[Order]:
        from datetime import datetime
        return await self.update(
            order_id,
            status=OrderStatus.FILLED,
            filled_at=datetime.utcnow()
        )