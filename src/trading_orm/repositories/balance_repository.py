from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from ..models.balance import Balance
from .base import BaseRepository


class BalanceRepository(BaseRepository[Balance]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Balance)
    
    async def get_by_user(self, user_id: int) -> List[Balance]:
        result = await self.session.execute(
            select(Balance).where(Balance.user_id == user_id)
        )
        return list(result.scalars().all())
    
    async def get_by_user_and_currency(self, user_id: int, currency: str) -> Optional[Balance]:
        result = await self.session.execute(
            select(Balance).where(
                and_(
                    Balance.user_id == user_id,
                    Balance.currency == currency
                )
            )
        )
        return result.scalar_one_or_none()
    
    async def update_balance(self, user_id: int, currency: str, total: float, available: float, locked: float) -> Optional[Balance]:
        balance = await self.get_by_user_and_currency(user_id, currency)
        if balance:
            return await self.update(
                balance.id,
                total=total,
                available=available,
                locked=locked
            )
        return None
    
    async def lock_funds(self, user_id: int, currency: str, amount: float) -> bool:
        balance = await self.get_by_user_and_currency(user_id, currency)
        if balance and balance.available >= amount:
            await self.update(
                balance.id,
                available=balance.available - amount,
                locked=balance.locked + amount
            )
            return True
        return False
    
    async def unlock_funds(self, user_id: int, currency: str, amount: float) -> bool:
        balance = await self.get_by_user_and_currency(user_id, currency)
        if balance and balance.locked >= amount:
            await self.update(
                balance.id,
                available=balance.available + amount,
                locked=balance.locked - amount
            )
            return True
        return False