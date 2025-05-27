from .users.commands import commands_router
from .admins.adminCommands import admin_router

routers_list=[
    admin_router,
    commands_router
]

__all__=[
    "routers_list"
]