from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Base, engine
from routers import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Camp Scout API",
    description="Trip planning for campers.",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(router)


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "message": "Camp Scout API is running"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
