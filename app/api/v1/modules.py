from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.core.dependencies import require_role
from app.services.module_service import create_module
from app.db.models.user import User
from app.schemas.module import ModuleCreate, ModuleOut

router = APIRouter(prefix="/courses/{course_id}/modules", tags=["Modules"])

@router.post("")
async def add_module(
    course_id: int,
    data: ModuleCreate,
    db: AsyncSession = Depends(get_db),
    instructor: User = Depends(require_role("INSTRUCTOR")),
):
    return await create_module(course_id, data, instructor.id, db)
