"""
Basic usage example for Trading ORM.

This example demonstrates:
- Creating database connection
- Creating users, orders, and balances
- Querying data using repositories
"""

import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from trading_orm.models.base import Base
from trading_orm.models.user import User
from trading_orm.models.order import Order, OrderType
from trading_orm.models.balance import Balance
from trading_orm.repositories.user_repository import UserRepository
from trading_orm.repositories.order_repository import OrderRepository
from trading_orm.repositories.balance_repository import BalanceRepository


async def main():
    # Create async engine (replace with your database URL)
    engine = create_async_engine(
        "postgresql+asyncpg://user:password@localhost/trading_db",
        echo=True
    )
    
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Create session
    async_session = async_sessionmaker(engine, class_=AsyncSession)
    
    async with async_session() as session:
        # Initialize repositories
        user_repo = UserRepository(session)
        order_repo = OrderRepository(session)
        balance_repo = BalanceRepository(session)
        
        # Create a user
        user = await user_repo.create(
            name="John Doe",
            email="john.doe@example.com"
        )
        print(f"Created user: {user}")
        
        # Create initial balance
        balance = await balance_repo.create(
            user_id=user.id,
            currency="USD",
            total=10000.0,
            available=10000.0,
            locked=0.0
        )
        print(f"Created balance: {balance}")
        
        # Create an order
        order = await order_repo.create(
            user_id=user.id,
            symbol="BTCUSD",
            order_type=OrderType.BUY,
            amount=0.5,
            price=50000.0
        )
        print(f"Created order: {order}")
        
        # Query user with orders
        user_with_orders = await user_repo.get_with_orders(user.id)
        print(f"User with orders: {user_with_orders}")
        print(f"Orders: {user_with_orders.orders}")
        
        # Get all pending orders
        pending_orders = await order_repo.get_pending_orders(user.id)
        print(f"Pending orders: {pending_orders}")
        
        # Lock funds for the order
        order_value = order.amount * order.price
        success = await balance_repo.lock_funds(user.id, "USD", order_value)
        print(f"Funds locked: {success}")
        
        # Get updated balance
        updated_balance = await balance_repo.get_by_user_and_currency(user.id, "USD")
        print(f"Updated balance: {updated_balance}")


if __name__ == "__main__":
    asyncio.run(main())