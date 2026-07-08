from app.db.db import engine
from fastapi import FastAPI, status
from app.api import books, categories
from sqlalchemy import text
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print("Database connected")
    except Exception as e:
        print(f"Database not connected: {e}")
        raise RuntimeError("Could not connect to database") from e
    yield  
    engine.dispose()
    print("Connections closed")


app = FastAPI(docs_url="/docs", redoc_url="/redoc", lifespan=lifespan)

app.include_router(categories.router)
app.include_router(books.router)

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    return {
        "status": "ok",
        "message": "Service is running"
    }

@app.get("/", include_in_schema=False)
async def root():
    return {"message": "Welcome to Book API! Go to /docs for documentation"}