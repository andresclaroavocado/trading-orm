# Trading ORM

A Python ORM library for trading systems using SQLAlchemy and Alembic.

## Overview

Trading ORM provides a clean, type-safe interface for managing trading system data including users, orders, and account balances. Built on SQLAlchemy 2.0 with async support and Alembic migrations.

## Features

- **Modern SQLAlchemy 2.0**: Leverages the latest SQLAlchemy features
- **Async Support**: Built for high-performance async applications
- **Type Safety**: Full typing support with mypy
- **Migration Management**: Alembic integration for schema changes
- **Repository Pattern**: Clean separation between models and data access

## Sample Database Schema

The library includes a sample trading system with:

- **Users**: User accounts with IDs and names
- **Orders**: Trading orders with user IDs and amounts  
- **Balances**: Account balances with user IDs and totals

## Installation

```bash
pip install trading-orm
```

## Quick Start

```python
from trading_orm.models import User, Order, Balance
from trading_orm.repositories import UserRepository, OrderRepository

# Create database session
# ... (example coming soon)
```

## Development

This project uses Poetry for dependency management:

```bash
# Install dependencies
poetry install

# Run tests
poetry run pytest

# Format code
poetry run black .
poetry run isort .

# Type checking
poetry run mypy src/
```

## License

MIT License