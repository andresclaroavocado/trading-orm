import pytest
from trading_orm.models.user import User
from trading_orm.models.order import Order, OrderType, OrderStatus
from trading_orm.models.balance import Balance


def test_user_creation():
    user = User(name="Test User", email="test@example.com")
    assert user.name == "Test User"
    assert user.email == "test@example.com"


def test_order_creation():
    order = Order(
        user_id=1,
        symbol="BTCUSD",
        order_type=OrderType.BUY,
        amount=1.0,
        price=50000.0
    )
    assert order.user_id == 1
    assert order.symbol == "BTCUSD"
    assert order.order_type == OrderType.BUY
    assert order.amount == 1.0
    assert order.price == 50000.0
    assert order.status == OrderStatus.PENDING


def test_balance_creation():
    balance = Balance(
        user_id=1,
        currency="USD",
        total=10000.0,
        available=8000.0,
        locked=2000.0
    )
    assert balance.user_id == 1
    assert balance.currency == "USD"
    assert balance.total == 10000.0
    assert balance.available == 8000.0
    assert balance.locked == 2000.0