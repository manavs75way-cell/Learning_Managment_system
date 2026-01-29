from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.core.dependencies import require_role
from app.db.models.user import User
from app.services.enrollment_service import enroll_student

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("/{course_id}")
async def enroll(
    course_id: int,
    db: AsyncSession = Depends(get_db),
    student: User = Depends(require_role("STUDENT")),
):
    return await enroll_student(course_id, student.id, db)
