from sqlalchemy import select
from sqlalchemy import func
from app.db.models.progress import Progress
from app.db.models.module import Module
from fastapi import HTTPException

async def complete_module(module_id, student_id, db):
    result = await db.execute(
        select(Module).where(Module.id == module_id)
    )
    module = result.scalar_one_or_none()

    if not module:
        raise HTTPException(status_code=404, detail="Module not found")

    result = await db.execute(
        select(Progress).where(
            Progress.module_id == module_id,
            Progress.student_id == student_id
        )
    )
    progress = result.scalar_one_or_none()

    if not progress:
        progress = Progress(
            module_id=module_id,
            student_id=student_id,
            completed=True
        )
        db.add(progress)
    else:
        progress.completed = True

    await db.commit()
    return {"message": "Module completed"}

async def course_progress(course_id, student_id, db):
    from app.db.models.module import Module
    from app.db.models.progress import Progress

    total = await db.scalar(
        select(func.count(Module.id)).where(Module.course_id == course_id)
    )

    completed = await db.scalar(
        select(func.count(Progress.id)).join(Module).where(
            Module.course_id == course_id,
            Progress.student_id == student_id,
            Progress.completed == True
        )
    )

    if total == 0:
        return 0

    return int((completed / total) * 100)

