import database.requests as request

async def get_user_language(user_id: int) -> str:
    user = await request.getUser_byId(user_id)
    return user.language if user else "uzb"
