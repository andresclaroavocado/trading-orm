#!/usr/bin/env python3
"""
Script to create sample trading data.

This script demonstrates how to populate the database with sample users,
orders, and balances for testing and development purposes.
"""

import asyncio
from decimal import Decimal
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from trading_orm.models.base import Base
from trading_orm.models.order import OrderType
from trading_orm.repositories.user_repository import UserRepository
from trading_orm.repositories.order_repository import OrderRepository
from trading_orm.repositories.balance_repository import BalanceRepository


async def create_sample_data():
    """Create sample trading data."""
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
        
        # Sample users
        users_data = [
            {"name": "Alice Johnson", "email": "alice@example.com"},
            {"name": "Bob Smith", "email": "bob@example.com"},
            {"name": "Carol Davis", "email": "carol@example.com"},
        ]
        
        users = []
        for user_data in users_data:
            user = await user_repo.create(**user_data)
            users.append(user)
            print(f"Created user: {user}")
        
        # Sample balances for each user
        currencies = ["USD", "BTC", "ETH"]
        initial_balances = {
            "USD": 50000.0,
            "BTC": 2.0,
            "ETH": 20.0
        }
        
        for user in users:
            for currency in currencies:
                balance = await balance_repo.create(
                    user_id=user.id,
                    currency=currency,
                    total=initial_balances[currency],
                    available=initial_balances[currency],
                    locked=0.0
                )
                print(f"Created balance: {balance}")
        
        # Sample orders
        sample_orders = [
            # Alice's orders
            {"user_id": users[0].id, "symbol": "BTCUSD", "order_type": OrderType.BUY, "amount": 0.1, "price": 45000.0},
            {"user_id": users[0].id, "symbol": "ETHUSD", "order_type": OrderType.BUY, "amount": 2.0, "price": 3000.0},
            
            # Bob's orders
            {"user_id": users[1].id, "symbol": "BTCUSD", "order_type": OrderType.SELL, "amount": 0.5, "price": 48000.0},
            {"user_id": users[1].id, "symbol": "ETHUSD", "order_type": OrderType.BUY, "amount": 1.0, "price": 2900.0},
            
            # Carol's orders
            {"user_id": users[2].id, "symbol": "BTCUSD", "order_type": OrderType.BUY, "amount": 0.25, "price": 46000.0},
            {"user_id": users[2].id, "symbol": "ETHUSD", "order_type": OrderType.SELL, "amount": 3.0, "price": 3100.0},
        ]
        
        for order_data in sample_orders:
            order = await order_repo.create(**order_data)
            print(f"Created order: {order}")
        
        print("\nSample data creation completed!")
        print(f"Created {len(users)} users")
        print(f"Created {len(users) * len(currencies)} balances")
        print(f"Created {len(sample_orders)} orders")


if __name__ == "__main__":
    asyncio.run(create_sample_data())