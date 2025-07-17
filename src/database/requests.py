from database.models import async_session
from database.models import User, Products, SoldProducts
from sqlalchemy import select

# -------- Users ---------

async def set_user(user_id):
    async with async_session() as session:
        user=await session.scalar(select(User).where(User.user_id == user_id))

        if not user:
            session.add(User(user_id=user_id))
            await session.commit()
            return True
        return user

async def isUserExists(user_id: int):
   
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.user_id == user_id))
        return user if user else False
    
    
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
    
# ------- This part for account ------------

async def update_process(user_id: int, sum:int, operation: str):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.user_id==user_id))

        if user:
            if operation == "add":
                user.process_money += sum
            elif operation == "withdraw":
                if user.process_money >= sum:
                    user.process_money -= sum
            await session.commit()
            return user
        return None

async def update_cashback_sum(user_id: int, sum: int = 0, operation: str = "add"):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.user_id == user_id))

        if user:
            if operation == "add":
                user.cashback_sum += sum
            elif operation == "withdraw":
                user.cashback_sum = 0
            elif operation == "process_money":
                user.process_money += user.cashback_sum
                user.cashback_sum = 0
            elif operation == "withdraw_process":
                user.process_money -= sum
            elif operation == "return_money":
                user.cashback_sum += user.process_money
                user.process_money = 0
            else:
                raise ValueError("Invalid operation. Use 'add' or 'withdraw'.")
            
            await session.commit()
            return user
        return None

async def update_user_language(user_id: int, lang_code: str):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.user_id == user_id))
        if user:
            user.language = lang_code
            await session.commit()
            return True
        return False

async def update_user_name(user_id: int, name: str):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.user_id == user_id))
        if user:
            user.name = name
            await session.commit()
            return True
        return False

async def update_user_phone(user_id: int, phone_number: str):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.user_id == user_id))
        if user:
            user.phone_number = phone_number
            await session.commit()
            return True
        return False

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
    
# -------- This part for sold products ---------
async def getAll_soldProducts():
    async with async_session() as session:
        result = await session.execute(select(SoldProducts))
        products = result.scalars().all()
        return products

async def addSoldProduct(user_id: int, user_name: str, phone: str, market: str, product_name: str = "null"):
   
    async with async_session() as session:
        sold_product = SoldProducts(
            user_id=user_id,
            user_name=user_name,
            phone=phone,
            product_name=product_name,
            market=market
        )
        session.add(sold_product)
        await session.commit()
        await session.refresh(sold_product)  # Refresh the instance to get the updated data
        return sold_product

async def update_sold_product_name(sold_product_id: int, product_name: str):
    async with async_session() as session:
        sold_product = await session.scalar(select(SoldProducts).where(SoldProducts.id == sold_product_id))
        if sold_product:
            sold_product.product_name = product_name
            await session.commit()
            return True
        return False