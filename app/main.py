from fastapi import FastAPI
from app.db.session import engine
from app.db.base import Base
from app.api.v1.auth import router as auth_router
from app.api.v1.users import router as users_router
from app.api.v1.courses import router as course_router
from app.api.v1.enrollments import router as enrollments
from app.api.v1.progress import router as progress 
from app.api.v1.modules import router as modules

app = FastAPI(title="LMS Backend")

app.include_router(users_router)
app.include_router(auth_router)
app.include_router(course_router)
app.include_router(enrollments)
app.include_router(progress)
app.include_router(modules)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/health")
def health():
    return {"status": "ok"}
