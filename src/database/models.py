from sqlalchemy import Column,BigInteger,String,Integer, CheckConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

engine = create_async_engine(url='sqlite+aiosqlite:///db.sqlite3')

async_session = async_sessionmaker(engine)

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int]=mapped_column(primary_key=True)
    user_id = mapped_column(BigInteger)
    name = Column(String, nullable=True) 
    phone_number = Column(String, nullable=True) 
    language = Column(String, default="uzb")
    cashback_sum = Column(Integer, default=0)
    process_money = Column(Integer, default=0)

    __table_args__ = (
        CheckConstraint('cashback_sum >= 0', name='check_cashback_non_negative'),
    )
    
class Products(Base):
    __tablename__= "products"

    id: Mapped[int]=mapped_column(primary_key=True)
    product_name: Mapped[str] = mapped_column(String)


class SoldProducts(Base):
    __tablename__ = "sold_products"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger)  # User ID
    user_name: Mapped[str] = mapped_column(String)  # User name
    phone: Mapped[str] = mapped_column(String)  # User phone number
    product_name = Column(String, nullable=True)
    market: Mapped[str] = mapped_column(String)  # Market name

    __table_args__ = (
        CheckConstraint('user_id > 0', name='check_user_id_positive'),
    )

async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)