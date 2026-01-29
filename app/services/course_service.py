from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models.course import Course
from app.db.models.user import User
from fastapi import HTTPException, status


async def create_course(
    db: AsyncSession,
    instructor: User,
    title: str,
    description: str
):
    course = Course(
        title=title,
        description=description,
        instructor_id=instructor.id
    )
    db.add(course)
    await db.commit()
    await db.refresh(course)
    return course

async def get_instructor_courses(
    db: AsyncSession,
    instructor: User
):
    result = await db.execute(
        select(Course).where(Course.instructor_id == instructor.id)
    )
    return result.scalars().all()

async def get_course_by_id(
    db: AsyncSession,
    course_id: int
):
    result = await db.execute(
        select(Course).where(Course.id == course_id)
    )
    return result.scalar_one_or_none()

async def update_course(
    db: AsyncSession,
    course: Course,
    data: dict
):
    for key, value in data.items():
        setattr(course, key, value)

    await db.commit()
    await db.refresh(course)
    return course

async def delete_course(
    db: AsyncSession,
    course: Course
):
    await db.delete(course)
    await db.commit()

async def get_published_courses(db):
    result = await db.execute(
        select(Course).where(Course.is_published == True)
    )
    return result.scalars().all()

async def publish_course(course_id: int, instructor_id: int, db):
    result = await db.execute(
        select(Course).where(
            Course.id == course_id,
            Course.instructor_id == instructor_id
        )
    )
    course = result.scalar_one_or_none()

    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )

    course.is_published = True
    await db.commit()
    await db.refresh(course)

    return course
