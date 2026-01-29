from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.core.dependencies import require_role
from app.services.progress_service import complete_module, course_progress
from app.db.models.user import User

router = APIRouter(prefix="/progress", tags=["Progress"])

@router.post("/modules/{module_id}/complete")
async def complete(
    module_id: int,
    db: AsyncSession = Depends(get_db),
    student: User = Depends(require_role("STUDENT")),
):
    return await complete_module(module_id, student.id, db)

@router.get("/courses/{course_id}")
async def course_progress_view(
    course_id: int,
    db: AsyncSession = Depends(get_db),
    student: User = Depends(require_role("STUDENT")),
):
    percent = await course_progress(course_id, student.id, db)
    return {"course_id": course_id, "progress": percent}
