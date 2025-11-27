from sqlalchemy import select 
from app.database.db import new_session
from app.database.models import LinkShort

async def create(long_link, short_link):
    async with new_session() as session:
        new = LinkShort(long_link=long_link, short_link=short_link)
        session.add(new)
        await session.commit()
        await session.refresh(new)
        return new

async def read(long_link) -> LinkShort | None:
    async with new_session() as session:
        stmt = select(LinkShort).where(LinkShort.long_link == long_link)
        result = (await session.execute(stmt)).scalar_one_or_none()
        return result

async def get_long_link(short_link: str) -> str | None:
    async with new_session() as session:
        stmt = select(LinkShort).where(LinkShort.short_link == short_link)
        result = (await session.execute(stmt)).scalar_one_or_none()
        if result:
            return result.long_link
        return None
    

