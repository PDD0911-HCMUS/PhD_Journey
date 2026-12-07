from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import db
from Controller.IRESGController import router as rev_v2_router
from Controller.PageController import router as page_router
from Controller.RelTRController import router as sgg_router
from Controller.RoleController import router as role_router
from Controller.UserController import router as user_router
from Controller.UtilitiesController.ConnectDBController import router as util_router


@asynccontextmanager
async def lifespan(_app: FastAPI):
    yield
    db.remove()


def create_app():
    app = FastAPI(
        title="PhD Journey API",
        version="2.0.0",
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def remove_database_session(request, call_next):
        try:
            return await call_next(request)
        finally:
            db.remove()

    app.include_router(sgg_router, prefix="/sgg")
    app.include_router(rev_v2_router, prefix="/rev_v2")
    app.include_router(page_router, prefix="/page")
    app.include_router(util_router, prefix="/util")
    app.include_router(user_router, prefix="/user")
    app.include_router(role_router, prefix="/role")

    @app.get("/health", tags=["system"])
    def health():
        return {"status": "ok"}

    return app
