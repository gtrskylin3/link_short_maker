from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class LinkShort(Base):
    __tablename__ = 'shortlinks'
    long_link: Mapped[str] = mapped_column(primary_key=True)
    short_link: Mapped[str]