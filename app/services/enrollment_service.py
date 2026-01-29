from sqlalchemy import select
from fastapi import HTTPException, status
from app.db.models.enrollment import Enrollment
from app.db.models.course import Course

async def enroll_student(course_id: int, student_id: int, db):
    # course must exist and be published
    result = await db.execute(
        select(Course).where(
            Course.id == course_id,
            Course.is_published == True
        )
    )
    course = result.scalar_one_or_none()

    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found or not published"
        )

    # check if already enrolled
    result = await db.execute(
        select(Enrollment).where(
            Enrollment.course_id == course_id,
            Enrollment.student_id == student_id
        )
    )
    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Already enrolled"
        )

    enrollment = Enrollment(
        course_id=course_id,
        student_id=student_id
    )

    db.add(enrollment)
    await db.commit()
    await db.refresh(enrollment)

    return enrollment

async def is_student_enrolled(course_id: int, student_id: int, db):
    result = await db.execute(
        select(Enrollment).where(
            Enrollment.course_id == course_id,
            Enrollment.student_id == student_id
        )
    )
    return result.scalar_one_or_none() is not None
