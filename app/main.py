from fastapi import FastAPI, Body, HTTPException, status
from fastapi.responses import RedirectResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn
from contextlib import asynccontextmanager
from app.database.models import Base
from app.service import create_short_link, get_long_link
from app.database.db import engine
from app.utils import url_checker

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins = ['*'],
    allow_methods  = ['*'],
    allow_headers  = ['*']
)


@app.get("/")
async def read_index():
    return FileResponse('app/index.html')


@app.post('/short-link')
async def make_short_link(
    long_link: str = Body(embed=True, max_length=1000, description='Long link')
):
    if not url_checker(long_link):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='it is not url please sand valid link')
    links = await create_short_link(long_link)
    return links

@app.get("/{short_link}")
async def redirect_to_long_link(short_link: str):
    long_link = await get_long_link(short_link)
    if not long_link:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Link not found")
    return RedirectResponse(url=long_link)
    
if __name__ == "__main__":
    uvicorn.run('app.main:app')