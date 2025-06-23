from .users.commands import commands_router
from .users.cashback import cashback_router
from .users.account import account_router
from .admins.adminCommands import admin_router
from .admins.productsHandler import products_router
from .admins.pay import pay_router
from .admins.checkReview import review_router

routers_list=[
    admin_router,
    pay_router,
    review_router,
    products_router,
    commands_router,
    cashback_router,
    account_router
]

__all__=[
    "routers_list"
]
