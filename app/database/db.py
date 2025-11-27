from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

engine = create_async_engine(url='sqlite+aiosqlite:///link_db.db')

new_session = async_sessionmaker(engine, expire_on_commit=False)



