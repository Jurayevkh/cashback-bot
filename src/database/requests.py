from database.models import async_session
from database.models import User, Products
from sqlalchemy import select

# -------- Users ---------

async def set_user(user_id) -> bool:
    async with async_session() as session:
        user=await session.scalar(select(User).where(User.user_id == user_id))

        if not user:
            session.add(User(user_id=user_id))
            await session.commit()
            return True
        return False
    
async def getUser_byId(user_id: int):
    async with async_session() as session:
        user=await session.scalar(select(User).where(User.user_id==user_id))

        if user:
            return user
        return False
        
async def getAll_users():
    async with async_session() as session:
        result = await session.execute(select(User))
        users = result.scalars().all()
        return users

# ------- This part for products ------------

async def getProduct_byId(id: int):
    async with async_session() as session:
        product = await session.scalar(select(Products).where(Products.id==id))

        if product:
            return product
        return False

async def getAll_products():
    async with async_session() as session:
        result = await session.execute(select(Products))
        products = result.scalars().all()
        return products

async def addProduct(product_name: str):
    async with async_session() as session:
        product = await session.scalar(select(Products).where(Products.product_name == product_name))

        if not product:
            session.add(Products(product_name = product_name))
            await session.commit()

async def deleteProduct(product_id: int) -> bool:
    async with async_session() as session:
        product=await session.scalar(select(Products).where(Products.id==product_id))

        if product:
            await session.delete(product)
            await session.commit()
            return True
        return False