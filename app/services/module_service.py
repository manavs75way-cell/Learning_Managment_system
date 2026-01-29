from app.db.models.module import Module
from sqlalchemy import select
from fastapi import HTTPException, status

async def create_module(course_id, data, instructor_id, db):
    from app.db.models.course import Course

    result = await db.execute(
        select(Course).where(
            Course.id == course_id,
            Course.instructor_id == instructor_id
        )
    )
    course = result.scalar_one_or_none()

    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    module = Module(
        course_id=course_id,
        title=data.title,
        content_type=data.content_type,
        content=data.content,
        order=data.order
    )

    db.add(module)
    await db.commit()
    await db.refresh(module)
    return module
