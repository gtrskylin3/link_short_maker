from app.utils import generate_short_link
from app.database.crud import create, read, get_long_link as get_long_link_from_db

async def create_short_link(long_link):
    short_link = generate_short_link()
    exist_link = await read(long_link)
    if exist_link:
        return exist_link
    new_short = await create(long_link=long_link, short_link=short_link)
    return new_short

async def get_long_link(short_link: str) -> str | None:
    return await get_long_link_from_db(short_link)
