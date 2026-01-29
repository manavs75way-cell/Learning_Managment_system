from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.db.session import get_db
from app.db.models.user import User
from app.schemas.course import CourseCreate, CourseUpdate, CourseOut
from app.services import course_service
from app.core.dependencies import require_role
from app.core.security import get_current_user
from app.services.course_service import get_published_courses

from app.services.course_service import publish_course
from app.core.dependencies import require_role
from app.db.models.user import User

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=CourseOut, status_code=status.HTTP_201_CREATED)
async def create_new_course(
    course: CourseCreate,
    current_user: User = Depends(require_role("INSTRUCTOR")),
    db: AsyncSession = Depends(get_db)
):
    return await course_service.create_course(
        db=db,
        instructor=current_user,
        title=course.title,
        description=course.description
    )

@router.get("/my-courses", response_model=List[CourseOut])
async def read_my_courses(
    current_user: User = Depends(require_role("INSTRUCTOR")),
    db: AsyncSession = Depends(get_db)
):
    return await course_service.get_instructor_courses(db=db, instructor=current_user)

@router.get("/{course_id}", response_model=CourseOut)
async def read_course(
    course_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    course = await course_service.get_course_by_id(db=db, course_id=course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.patch("/{course_id}", response_model=CourseOut)
async def update_existing_course(
    course_id: int,
    course_update: CourseUpdate,
    current_user: User = Depends(require_role("INSTRUCTOR")),
    db: AsyncSession = Depends(get_db)
):
    course = await course_service.get_course_by_id(db=db, course_id=course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    if course.instructor_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this course")

    return await course_service.update_course(
        db=db, 
        course=course, 
        data=course_update.model_dump(exclude_unset=True)
    )

@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_course(
    course_id: int,
    current_user: User = Depends(require_role("INSTRUCTOR")),
    db: AsyncSession = Depends(get_db)
):
    course = await course_service.get_course_by_id(db=db, course_id=course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
        
    if course.instructor_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this course")

    await course_service.delete_course(db=db, course=course)

@router.get("/", response_model=list[CourseOut])
async def list_published_courses(
    db: AsyncSession = Depends(get_db),
    student: User = Depends(require_role("STUDENT")),
):
    return await get_published_courses(db)

@router.post("/{course_id}/publish", response_model=CourseOut)
async def publish_course_endpoint(
    course_id: int,
    db: AsyncSession = Depends(get_db),
    instructor: User = Depends(require_role("INSTRUCTOR")),
):
    return await publish_course(course_id, instructor.id, db)
